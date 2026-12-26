# Hill-climb log – script prompt (prompts/script_prompt.md)

Score: `python3 evals/score_video.py evals/out/<round>` – each dimension = 0.4 × rule score (deterministic) + 0.6 × judge score (`evals/rubric.md`). Word count: no cap (owner, 26 Dec: "words increase pannikalam, quality cannot lose"); only < 450 words loses rule points.
Train: `evals/topics_train.json` (4). Test: `evals/topics_test.json` (2, held out – not used for tuning).

## Round 0 – baseline (v0 prompt)
- Rule lists tightened before climbing (agenda words "paakkalaam"/"inniki", symptom words "zero", "overfill", "timeout").
- Train 8.70 (hook 8.05, pacing 9.40, clarity 8.65). Test 7.80 (hook 6.4, pacing 8.8, clarity 8.2).
- Judge-noise check: judged twice → identical (variance 0.0). **Not a valid noise floor**: the same model (Claude) wrote the scripts and judged them, so it agrees with itself. An independent judge is needed before climbing → sent to ChatGPT (mailbox 221).
- Visible weaknesses: all 6 scripts under 450 words (194–378); Profinet and CC-Link open with a definition + "paakkalaam/paappom" agenda; lists of features with no link back to the story.
- Lowest train dimension: hook → round 1 edit will target the opening (first sentence = machine, failure within 25 words, tried-and-failed line, no definition).

Status: paused after baseline until the independent judge (ChatGPT, after its usage reset 27 Dec 07:42) scores r0 blind.
