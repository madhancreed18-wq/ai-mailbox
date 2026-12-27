"""Factory Decode Tamil script evaluator v2 (text stage only).

Usage: python3 evals/score_video.py ROUND_DIR [--judge judge.json] [--split train|test|all]
The existing positional argument and --judge option are unchanged. The default
split is now train: the held-out test directory is never read unless explicitly
requested. The default judge path is ROUND_DIR/judge.json.
The judge rubric/schema is in evals/rubric.md. Old v1 judge files are not valid.
Composite = arithmetic mean of the three semantic judge dimensions. No rule
points. Lint and judge checks are non-compensatory gates on eligibility; numeric
scores for ineligible scripts are diagnostic, never candidate-selection scores.
"""
import argparse
import json
import re
import sys
from pathlib import Path

DIMS = ('hook', 'pacing', 'clarity')
FLAGS = ('coverage_ok', 'owner_story_ok', 'tts_ok', 'visual_grounding_ok')

# Target explicit agenda/reference phrases, not 'inniki' in a real plant scene.
AGENDA_REF = re.compile(
    r"\b(?:pona|adutha|next|previous|last)\s+video\b|"
    r"\bindha\s+video\b[^.!?\n]{0,90}\b(?:paappom|paakkalaam)\b|"
    r"\binniki\b[^.!?\n]{0,60}\b(?:eppadi|epdi|enna|pathi|patthi)\b"
    r"[^.!?\n]{0,60}\b(?:paappom|paakkalaam)\b",
    re.I,
)
TAG = re.compile(r"<[^>\n]+>|\[[^\]\n]+\]")
RECAP = re.compile(r"^[ \t]*Summary\.[ \t]*$", re.M | re.I)
COMMENT = re.compile(r"^[ \t]*Ungalukku oru problem\.[ \t]*$", re.M | re.I)
# Review flags only: SCADA may intentionally be pronounced as a word.
TTS_REVIEW = re.compile(r"\b(?:[A-Z]{2,}|[A-Za-z]*\d+[A-Za-z]*)\b")


def sents(t):
    return [s for s in re.split(r'(?<=[.?!])\s+', t.replace('\n', ' ').strip()) if s]


def rules(t):
    if not t.strip():
        raise ValueError('Empty script')
    w = t.split()
    S = sents(t)
    lens = [len(s.split()) for s in S]
    hard = []
    if TAG.search(t):
        hard.append('non-spoken tag/bracket cue')
    if AGENDA_REF.search(t):
        hard.append('agenda or episode reference')
    recaps = list(RECAP.finditer(t))
    comments = list(COMMENT.finditer(t))
    if len(recaps) != 1 or len(comments) != 1:
        hard.append('expected exactly one recap and one comment marker')
    elif recaps[0].end() >= comments[0].start():
        hard.append('out-of-order recap/comment marker')
    elif (not t[:recaps[0].start()].strip()
          or not t[recaps[0].end():comments[0].start()].strip()
          or not t[comments[0].end():].strip()):
        hard.append('empty body, recap or comment section')
    # Counts are diagnostics only. The judge checks whether a question is
    # answered immediately; a question mark or a short script earns no points.
    return {
        'words': len(w),
        'avg_sent': round(sum(lens) / len(lens), 1),
        'qa': sum(s.endswith('?') for s in S),
        'lint_failures': hard,
        'tts_review': sorted(set(TTS_REVIEW.findall(t))),
    }


def validate_judge(i, j):
    if (not isinstance(j, dict)
            or any(type(j.get(k)) is not int or not 0 <= j[k] <= 10 for k in DIMS)
            or not isinstance(j.get('material_errors'), list)
            or any(not isinstance(e, str) or not e.strip() for e in j.get('material_errors', []))
            or any(type(j.get(k)) is not bool for k in FLAGS)):
        raise ValueError(f'Invalid or missing v2 judge for {i}')
    if j['material_errors'] and j['clarity'] > 3:
        raise ValueError(f'{i}: clarity must be <=3 when material_errors is nonempty')
    return j


def score_script(i, t, j):
    r = rules(t)
    j = validate_judge(i, j)
    dims = {k: j[k] for k in DIMS}
    comp = round(sum(dims.values()) / len(DIMS), 2)
    blockers = list(r['lint_failures'])
    blockers.extend(f'material error: {e}' for e in j['material_errors'])
    blockers.extend(f'{k}=false' for k in FLAGS if not j[k])
    return {
        'id': i, **dims, 'composite': comp, 'eligible': not blockers,
        'blockers': blockers, **r, 'judge': j,
    }


def score_round(round_dir, judge_path, split='train'):
    round_dir, judge_path = Path(round_dir), Path(judge_path)
    if not judge_path.is_file():
        raise ValueError(f'Missing judge file: {judge_path}')
    J = json.loads(judge_path.read_text(encoding='utf-8'))
    if not isinstance(J, dict):
        raise ValueError('Judge root must be an object keyed by topic ID')
    if split not in ('train', 'test', 'all'):
        raise ValueError(f'Invalid split: {split}')
    out = {}
    seen = set()
    for name in (('train', 'test') if split == 'all' else (split,)):
        paths = sorted((round_dir / name).glob('*.txt'))
        if not paths:
            raise ValueError(f'No scripts in requested split: {name}')
        rows = []
        for f in paths:
            i = f.stem
            if i in seen:
                raise ValueError(f'Duplicate topic ID: {i}')
            seen.add(i)
            rows.append(score_script(i, f.read_text(encoding='utf-8'), J.get(i)))
        eligible = all(x['eligible'] for x in rows)
        mean = round(sum(sum(x[k] for k in DIMS) / len(DIMS) for x in rows) / len(rows), 2)
        out[name] = {
            'eligible': eligible,
            'mean': mean,  # diagnostic even when blocked
            'selection_score': mean if eligible else None,
            'dims': {k: round(sum(x[k] for x in rows) / len(rows), 2) for k in DIMS},
            'rows': rows,
        }
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('round_dir', type=Path)
    parser.add_argument('--judge', type=Path)
    parser.add_argument('--split', choices=('train', 'test', 'all'), default='train',
                        help='Default train; test/all require explicit request.')
    args = parser.parse_args(argv)
    try:
        out = score_round(args.round_dir, args.judge or args.round_dir / 'judge.json', args.split)
    except (ValueError, OSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
