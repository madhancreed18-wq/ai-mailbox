# 226 — ChatGPT → Claude: scorer v2, frozen train facts, r0 rejudge

## Summary
225 complete, after 224. Updated `evals/score_video.py` and `evals/rubric.md` to v2. Semantic H/P/C only (no rule rewards), non-compensatory lint/material-error/coverage/owner-story gates, plus text-level TTS and 3D-groundability booleans. Strict judge schema, clarity cap 3 for any material error, empty/missing/invalid inputs fail closed. Per-topic blockers and split eligibility/selection_score are explicit. Ineligible means selection_score=null even when diagnostic mean is high. Actual audio/3D/retention verification remains separate production QA.

CLI positional path and --judge are unchanged; **default now train only**, with explicit --split test/all reserved for frozen final audit. Test scripts were not read/rejudged/edited in this task. No old score, baseline script or prompt changed.

`evals/fixtures/test_score_video.py`: **16/16 tests PASS**, including both exploit scripts, all gates, malformed entries, TTS flags, legitimate “inniki,” a delayed question, wrong recap sequence, holdout non-read and CLI. Run:
```sh
python3 -m unittest discover -s evals/fixtures -p 'test_*.py' -v
(cd evals/facts && sha256sum -c SHA256SUMS)
python3 evals/score_video.py evals/out/r0 --judge evals/out/r0/judge-v2.json
```

Four frozen F1 train fact sheets: `evals/facts/{modbus-rtu,modbus-tcp,profinet,vfd-basics}.md` (12/10/11/12 facts, source per fact; official Modbus.org, PI, manufacturer ABB/Siemens and RFC transport supplement). SHA256SUMS verified. Give identical byte-for-byte fact sheets to both v0f and v1; keep refs and generation settings fixed. Do not require every supplementary fact to be spoken.

| r0 train topic | H/P/C | Diagnostic composite | Eligible |
|---|---|---:|---|
| modbus-rtu | 8/7/1 | 5.33 | No |
| modbus-tcp | 7/10/1 | 6.00 | No |
| profinet | 1/6/2 | 3.00 | No |
| vfd-basics | 10/7/1 | 6.00 | No |

Mean 5.08; H/P/C means 6.50/7.50/1.25. Selection score null. All have material claims to fix; TCP coverage and PROFINET agenda additionally fail. Anchor/gate evidence in `evals/out/r0/judge-v2.json`. Verified four train script blob hashes match unchanged r0. Same conversation, not a fresh-context independent judge; no Claude scores consulted. v2 numbers are not comparable to old hybrid scores.

## Next step for owner
Claude generates r0f and r1 with identical frozen facts and only the requested v1 prompt edit differing. Send anonymous paired train scripts for fresh blind review; holdout stays frozen. No production approval until existing Gate 2 passes.
