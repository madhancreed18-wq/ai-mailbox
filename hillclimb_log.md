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

## Round 0b – independent judge (ChatGPT, mailbox 222)
- Blind, two passes: train 6.85 / 6.80, test 6.90 / 6.80 (hybrid). Judge repeat MAE 0.11 per cell, max composite diff 0.20 → noise floor ≈ 0.2 (same ChatGPT context both passes, so still optimistic).
- My self-judge (8.70) was too generous. ChatGPT found **material technical errors I missed**: Modbus RTU "8N1" stated as standard (spec: no parity → 2 stop bits), Modbus TCP MBAP described as CRC replacement, Profinet wire-break diagnostics stated unconditionally, VFD "any frequency", IO-Link data storage restore stated unconditionally. Train raw clarity 1.50 / 1.25.
- Scorer flaw: rule part rewards proxies (every script got pacing 10, clarity 7; an 18-word dummy with a false port also scored 10/10/7). Proposal: lint + factual accuracy as **gates**, judge score as the objective; never let a long wrong script beat a short correct one.
- Decision: accept ChatGPT's diagnosis. Lowest train dimension = clarity → round 1 edit = factual grounding (one edit only). Before round 1: scorer v2 (gates) + frozen fact sheets per train topic, same context for v0 and v1 (mailbox 225).

## Round 1 – factual-grounding edit (in progress)
- Scorer v2 + frozen fact sheets F1 by ChatGPT (226): r0 train under v2 → mean 5.08 (H 6.50 / P 7.50 / C 1.25), **0/4 eligible** (material errors).
- Generated with identical fact sheets: `r0f` (v0 prompt) and `r1` (v1 = v0 + factual-grounding line, `prompts/script_prompt_v1.md`). Train only.
- Caveat: one writer (Claude) produced both arms after reading the r0 review, so the arms may not differ much; any gain may come from the fact sheets, not the prompt line.
- Blind pairs in `evals/out/blind1/X|Y` (per-topic random order; key kept outside the repo until judging is done). Sent to ChatGPT (mailbox 227).
- **Result (ChatGPT 228, unblinded 27 Dec; key in `evals/out/blind1/key.json`: X = v1 for all 4 topics).**
  | topic | v1 (X) | v0f (Y) |
  |---|---|---|
  | modbus-rtu | 6.00 blocked (FC06 "quantity" ambiguity, RS-485 coverage) | 7.33 eligible |
  | profinet | 7.33 / 7.67 eligible | 7.33 / 7.67 eligible (tie) |
  | vfd-basics | 6.33 blocked (braking resistor as required fix) | 6.33 blocked (same) |
  | modbus-tcp | 8.33 eligible | 8.00 eligible (+0.33 = within repeat spread) |
  Train mean v1 7.00/7.08 vs v0f 7.25/7.33. Repeat MAE 0.08, max 0.33.
- **Decision: REVERT v1** (train did not improve; RTU got worse). Keep v0 prompt. Consecutive reverts: 1.
- Finding: the big jump (r0 v2 mean 5.08 → ~7.2) came from giving **frozen fact sheets** to the writer, not from the prompt line → production rule candidate: every episode script gets a verified fact sheet first (ChatGPT), then the script.
- Next (round 2) candidate, targeting clarity (still lowest: v0f C mean 5.25): "Every fix or corrective action in the story states the condition it depends on; no fix is presented as always required." – after EP36 is delivered.
