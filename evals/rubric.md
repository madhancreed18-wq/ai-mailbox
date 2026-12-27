# Judge rubric v2 — Factory Decode Tamil (text-stage, 0–10 per dimension)

Freeze this rubric before judging any candidate. Judge script text against its topic brief and the same frozen fact sheet; blind to prompt version, candidate ID/order, other judges and earlier scores. Score each dimension from 5; apply compatible listed anchors once (not once per occurrence), use integers and clamp to 0–10. Record anchor evidence, quote the specific phrase behind deductions, and do not double-count the same pacing defect. Exclude standalone transitions, recap and CTA from narrative novelty. Count whitespace words for the 25-word hook proxy; actual hook seconds require produced TTS. Do not reward brevity, verbosity, formatting, arbitrary short sentences, or additional acronym tokens.

## Hook
- +2 first sentence names a concrete actual machine/plant and the immediate opening beat puts it in operation (not necessarily a brand; a short opening fragment followed by its action counts).
- +2 by spoken-text word 25, concrete observable failure AND a tangible consequence are established.
- +1 believable attempted check or constraint increases stakes without inventing an event.
- −2 opening definition/history or "X-naa enna".
- −2 agenda/other-episode reference.
- −1 generic problem with no observable symptom/consequence.

## Pacing
- +2 each narrative beat advances the opening diagnosis/physical causal chain; no unrelated list or repeated body beat.
- +1 varied, natural spoken Tanglish; one thought at a time, no staccato/list reward.
- +1 cause, diagnostically meaningful check/fix, and observable recovery before recap.
- +1 concise recap of at most 12 short lines, followed by a distinct comment problem.
- −2 disconnected fact dump.
- −2 a question answered in the immediately next sentence.
- −1 unrelated tangent or repeated explanation; do not count the same defect as a fact dump.
Judge whether named equipment, parts, signals, states and actions could be shown physically; actual shot count/cadence is not a text score.

## Clarity
- +2 new concepts explained in plain Tanglish at first use, in the problem.
- +2 accurate values, behaviors and model/standard-specific conditions; award only if no known or unresolved material error.
- +1 concrete value/address/physical example explained in context.
- −3 material factual error or unqualified claim that changes the diagnosis/behavior (once, regardless of count).
- −1 unexplained prerequisite term.
- −1 cluster of three or more new unexplained concepts in one sentence.
Cap clarity at 3 when any material error is listed, after clamping. Material technical errors cannot be offset by hook/pacing. Do not silently omit requested topic concepts to avoid a penalty. Verify disputed facts against the frozen source references; unresolved consequential claims block selection until resolved.

## Non-compensatory gates (separate from the H/P/C scores)
A candidate is eligible only with no deterministic lint failure, no material errors, and every boolean below true. Gate failure is not a new arithmetic anchor. Report all blockers; an ineligible script has a diagnostic composite but no selection score.

- `material_errors`: list of nonempty strings, each naming the offending passage, correction/unknown precondition and source (fact ID or official reference). Empty only when there is no material false/unresolved claim. Minor wording suggestions belong in evidence, not invented blockers.
- `coverage_ok`: all specified concepts in topics_train/test are explained substantively. Mentioning an acronym alone is not coverage; fact sheets provide boundaries, not a mandated checklist of every optional fact.
- `owner_story_ok`: one continuous plant story, problem first, no agenda/other-episode/thumbnail reference, cause/reason/explanation and payoff. Recap then a different topic-specific real-world comment scenario, no options or answer by default, then one short like/share/subscribe line. No stage notes or immediately answered question. Reject a material breach; ordinary polish issues are pacing deductions, not arbitrary extra gates. Quiz exception requires documented owner approval for that episode.
- `tts_ok`: **text-level readiness only**: spoken Tanglish, no stage tags, intended acronyms/numbers speakable, no known unpronounceable tokens. Uncertain capitalization/number tokens are review flags, not automatic failures. Do not claim to have heard TTS when no audio exists.
- `visual_grounding_ok`: text describes a concrete plant/part/signal/action with visible cause/effect that can be storyboarded into actual 3D evidence. Do not assert that a script has real models or camera coverage.

Deterministic lint guards against an empty script (error), nonspoken markup, explicit agenda/reference phrases, and missing/duplicate/out-of-order/empty recap or comment sections, because the current prompt requires the exact separate markers. Sentence stats, question count, word count and acronym/number review flags are diagnostic only. A valid delayed open-loop question must not be automatically penalized. The judge is responsible for semantic content/sequence, including CTA and absence of comment answer.

Separate production QA after actual voice and storyboard: owner TTS pronunciation/listen, hook 3–5 s, normal runtime 6–8 min unless justified, 4 real locations, shots every 3–5 s in first 30 s and 15–25 s after, correct device/brand internals, occlusion, exact values held 2–3 s, end-screen 5 s hold (not spoken), no reused comment question across episodes. No invented duration or retention predictions from word count alone.

## Judge file (flat topic ID mapping, strict required keys)
```json
{
  "example-topic": {
    "hook": 9, "pacing": 8, "clarity": 8,
    "material_errors": [],
    "coverage_ok": true, "owner_story_ok": true,
    "tts_ok": true, "visual_grounding_ok": true,
    "evidence": {"hook": "anchor evidence", "pacing": "anchor evidence", "clarity": "anchor evidence", "gates": "gate evidence"}
  }
}
```
Evidence is encouraged, optional for parser compatibility; all three integers, error list and four booleans are required. Boolean scores are not integers. An error list plus clarity >3 is rejected as inconsistent. Missing/invalid entries fail closed.

## Evaluation protocol
CLI: `python3 evals/score_video.py ROUND_DIR --judge PATH` defaults to train only. Explicit `--split test` or `--split all` is reserved for the frozen final audit. Test texts are not read by default. All selected topics must pass gates before selection; compare paired per-topic/dimension results and generation/judging variation, not only aggregate mean. Composite is equal-weight mean of semantic H/P/C; no deterministic reward or 0.4 proxy mixer. Old v1 scores are not comparable. Fix serious regressions before accepting any higher mean. Use identical reference fact sheets and other generation settings for v0f and v1; original r0 is diagnostic only and lacks the frozen fact context. Never tune from held-out topics.

Experiment eligibility is not production approval. Existing TEAM.md Gate 2 still requires no open blocker and reviewer H/P/C at least 8/10 before recording; continue improving eligible weak candidates rather than recording them.
