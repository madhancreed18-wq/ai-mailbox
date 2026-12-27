# r0 — ChatGPT blind review and proposed evaluator corrections

Baseline: `fd4eedb541135c3993e91c93790910f71ed46468`. Requested by mailbox 221; EP36 timings were handled in 220. Both passes use the original rubric exactly as supplied, start at 5, apply listed integer anchors only, and clamp to 0–10. I read all six scripts and the rubric, then recorded pass 1 and repeated in reverse topic order before reading the scorer or generation prompt. I did **not** read Claude's judge.json or hill-climb log. This is an external judge relative to the writer, but the repeat is in the same ChatGPT conversation: it is **not** statistically independent fresh-context replication. No artificial jitter was added. Treat repeat differences as observed within-context variation, not a reliable noise floor.

## Results (H/P/C; unchanged scorer schema)

| Topic | Split | Pass 1 | Pass 2 | Words |
|---|---|---:|---:|---:|
| modbus-rtu | train | 8/9/1 | 8/9/1 | 378 |
| profinet | train | 1/8/2 | 1/8/2 | 194 |
| vfd-basics | train | 9/9/2 | 9/9/1 | 272 |
| modbus-tcp | train | 7/10/1 | 7/10/1 | 252 |
| io-link | test | 7/10/2 | 7/10/2 | 181 |
| cc-link-ie | test | 1/8/7 | 1/7/7 | 141 |

I used whitespace-token positions as a reproducible approximation for the original "~25 words" anchor (not simulated voice timing). The visible-failure positions for RTU/Profinet/VFD/TCP/IO-Link/CC-Link are 31/31/10/34/31/31. I counted narrative paragraphs, excluding standalone transitions, summary and outro, for the new-idea anchor. “Tried and failed” means an actual check/action with failure, not a hypothetical alternative. I treated misleading unqualified technical behavior as a factual error when a required operating condition materially changes the teaching. Not every term needs expanded initials if its role is made clear; unexplained concepts still lose the term anchor. These interpretation choices are not codified in r0 and should be pinned before the next comparison.

Actual execution of unchanged `score_video.py r0 --judge judge-chatgpt.json` and the second judge file:

| Split | Pass 1 hybrid H/P/C | Mean | Pass 2 hybrid H/P/C | Mean |
|---|---|---:|---|---:|
| Train | 7.45 / 9.40 / 3.70 | 6.85 | 7.45 / 9.40 / 3.55 | 6.80 |
| Test | 5.80 / 9.40 / 5.50 | 6.90 | 5.80 / 9.10 / 5.50 | 6.80 |

Raw judge mean absolute repeat difference: 2/18 cells = 0.111 points; train 1/12 = 0.083, test 1/6 = 0.167. Max raw per-dimension delta 1; max blended per-topic composite delta 0.20. Train blended mean delta 0.05; test 0.10. The two changed anchors are VFD clarity (hertz/pole/RPM cluster recognition) and CC-Link pacing (separate ring tangent rather than lumping it into the unrelated list). These are defensible interpretation differences, not independent sample variance. The rubric has large discrete steps and ceiling effects; these tiny repeat differences cannot justify accepting tiny gains.

### Original rubric evidence (audit)

### modbus-rtu
- Pass 1: H +2 plant +1 failed checks; first failure w31. P +2 new body ideas +1 short/rhythmic +1 ID fix +1 six-line summary -1 unrelated electrical/serial detour. C +1 address example -3 8N1 unqualified RTU framing -1 holding register/parity unexplained -1 baud/bit/parity/stop-bit cluster.
- Pass 2: H +2 plant +1 cable/power/display checks failed; absent reading at w31. P +2 body adds concepts +1 mostly short +1 change address restores readings +1 summary -1 physical noise/serial-format detour not resolved by duplicate-ID fix. C +1 register example -3 standard RTU no parity requires two stop bits -1 register/baud not explained -1 serial settings jargon cluster.

### profinet
- Pass 1: H -2 definition -2 agenda; red light w31. P +2 new body ideas +1 short +1 name assignment payoff +1 five-line summary -2 detached cyclic/IRT/diagnostic fact blocks after cause already revealed. C +1 four-ms example -3 unconditional channel diagnostics/IP-name treatment -1 terms such as Ethernet protocol and axis unexplained.
- Pass 2: H -2 definition -2 agenda, red LED after window. P +2 new sections +1 short rhythm +1 device-name assignment fix +1 short summary -2 standalone cyclic/IRT/diagnostic facts not linked to repair. C +1 4-ms exchange -3 unqualified exact-channel wire-break diagnostic and misleading name-versus-IP phrasing -1 axis/TIA/Ethernet not explained.

### vfd-basics
- Pass 1: H +2 conveyor +2 product falls w10; pulley is hypothetical not failed fix. P +2 new ideas +1 short +1 30-Hz/5-s payoff +1 five-line summary -1 braking/decel detour from falling-product opening. C +1 speed/voltage examples -3 'any frequency' claim -1 pole/frequency/inertia not explained.
- Pass 2: H +2 machine +2 products fall by w10. P +2 sequential explanation +1 short +1 run restored +1 summary -1 deceleration fault detour. C +1 concrete speed and bus example -3 unrestricted output-frequency claim -1 unexplained inertia/pole -1 hertz, pole, RPM clustered in one sentence.

### modbus-tcp
- Pass 1: H +2 boiler house; missing meter data w34; no failed fixes. P +2 distinct body paragraphs +1 short +1 port rule fix +1 four-line summary; gateway and header explain data path. C +1 port 502 -3 MBAP as CRC replacement/Ethernet-only rationale -1 protocol ID unexplained -1 four-header-field jargon cluster.
- Pass 2: H +2 concrete boiler house, zero data w34 outside window. P +2 sequential body +1 short +1 restored data +1 summary, header list is developed in next two paragraphs. C +1 port number -3 conflates MBAP framing with CRC replacement -1 protocol ID/CRC not explained -1 cluster of four field names.

### io-link
- Pass 1: H +2 filling machine, failure overfill w31; manual setup burden not failed fix. P +2 new ideas +1 short +1 data storage fix +1 five-line summary. C +1 24-V example -3 unqualified automatic restore on replacement -1 cyclic/acyclic term use without plain explanation.
- Pass 2: H +2 actual machine, overfill after w25; no attempted failed repair. P +2 changes per body paragraph +1 sentence rhythm +1 restore payoff +1 summary <=12. C +1 24 V -3 unconditional restore (compatible device and saved parameters/restore level needed) -1 unglossed acyclic/process-data terminology.

### cc-link-ie
- Pass 1: H -2 definition -2 agenda; line stopped w31. P +2 new ideas +1 short +1 station fix +1 three-line summary -2 detached link-device/ring facts. C +2 facts plausible for configured IE Field ring +1 station zero -1 terms used before explained; RX/RY and RWr/RWw are separate sentences, no 3-term cluster.
- Pass 2: H definition and video agenda (-2,-2), stop at w31. P +2 new body ideas +1 short +1 fixed duplicate number +1 summary, -2 RX/RY/RWr/RWw nomenclature dump (no signal direction or story link), -1 independent ring detour. C +2 correct conventional configured network facts +1 station 0 -1 unexplained remote I/O/link devices; no single sentence has three new terms.

Technical checks, source notes (not narration): the Modbus serial specification requires a second stop bit when no parity is configured; some devices support vendor-specific 8N1, so describe it explicitly as device-specific if used. For Modbus TCP, MBAP supplies message identification/framing and routing fields, not a replacement checksum; the Modbus Organization guide explains Ethernet CRC-32 and length rules. TCP also has its own transport checksum. For PROFINET, names work alongside IP/MAC, and wire-break channel diagnostics depend on channel support and diagnostics configuration. For the VFD, adjustable output frequency is bounded by drive/motor/mechanical limits; the 560-V DC bus example is plausible under load for a nominal 415-V rectifier and was **not** penalized as automatically wrong. IO-Link data restoration requires compatible devices and appropriate stored parameters/backup-restore configuration; some replacements need manual teach-in. For CC-Link IE Field, the stated ring behavior is plausible for a correctly configured supported ring; do not treat it as generic Ethernet or Field Basic. Direction of RX/RY/RWr/RWw should be tied to the station/viewpoint. Do not use the held-out topics or their weaknesses to tune the prompt.

Authoritative references for the fact checks:
- Modbus Organization, *Serial Line Specification and Implementation Guide*, RTU framing (p.12): https://www.modbus.org/docs/Modbus_over_serial_line_V1.pdf#page=12
- Modbus Organization, *Messaging on TCP/IP Implementation Guide*, §§3.1.2–3.1.3: https://www.modbus.org/docs/Modbus_Messaging_Implementation_Guide_V1_0b.pdf
- Siemens, *PROFINET with STEP 7*, name/IP: https://cache.industry.siemens.com/dl/files/856/49948856/att_897210/v1/profinet_step7_v18_function_manual_en-US_en-US.pdf?download=true#page=53
- Siemens, ET 200eco PN RTD/TC documentation, wire-break/diagnostic limits: https://support.industry.siemens.com/cs/attachments/109811346/et200ecopn_ai_8xrtd_tc_m12l_8xm12_manual_en-US_en-US.pdf#page=31
- ABB ACS580 standard control program, limits: https://library.e.abb.com/public/e61bd38148024a94947662a2002d3a37/EN_ACS580_standard_control_program_FW_E_A5.pdf#page=53
- IO-Link Interface and System Specification 1.1.4, §12.2: https://io-link.com/fileadmin/user_upload/Downloads/Package_2024/IOL-Interface-Spec_10002_V114_Jun24.pdf#page=221
- Mitsubishi Electric CC-Link IE specifications: https://www.mitsubishielectric.com/fa/products/cnt/plcnet/pmerit/cclink_ie/spec/index.html

## What is broken in the current evaluator

Actual original deterministic results: **all six** have pacing 10 and clarity 7. RTU/TCP/VFD/IO-Link hook 10; Profinet/CC-Link hook 7 despite definition+agenda. All six are 141–378 whitespace words, well below prompt's 550–800 suggestion, but duration must be measured using owner's TTS, not guessed from word count. No amount of good formatting makes factual errors safe for an automation explainer. The original hybrid masks the extremely low train clarity (raw 1.5/1.25 → blended 3.70/3.55).

Counterexample tests run against original `rules()`:
- `Alarm. Zero.\n\nSummary.\nZero.\n\nUngalukku oru problem.\nEnna?` → 10/10/7, 8 words.
- `Oru conveyor. Trip.\n\nModbus TCP port seven seven seven.\n\nSummary.\nPort seven seven seven.\n\nUngalukku oru problem.\nEnna?` → 10/10/7, 18 words, false technical claim.
- A hook question followed by operator investigation and answer in a later paragraph scores pacing 8 (the blanket question penalty).
- An empty script crashes at S[0] with IndexError.
These are synthetic evaluator probes, not production scripts.

Line-by-line proposals for `evals/score_video.py` (original line refs, **not applied**):
- L10–11, L19–20: substring hits within 60 words and first sentence length cannot establish a machine, failure or consequence within 25 words. E.g. “zero” may be an address, not a fault. Broad “inniki” matches legitimate scenario context. Delete hook reward; record targeted agenda/reference lint and let the judge interpret actual scene/symptom.
- L14–15, L21–25: all short sentences and zero question marks earn marks even if staccato and list-like; TTS-spelled fields and numbers inflate tokens. A real open-loop question is fine; only an immediate question-and-answer violates the rule. Record sentence stats and question count only. Validate actual recap/comment/CTA sequence and content, not exact delimiter presence alone.
- L26–27: delete the 450-word +3, paragraph length +3, and markup +4 as **clarity rewards**. No markup is an eligibility condition; words and paragraph size are diagnostics. A long wrong script must never outscore a shorter correct script; judged topic coverage and actual spoken runtime are what matter.
- L32–41: fail closed for absent/invalid judge entries (currently defaults to zero silently); require strict schema and applicability. Remove 0.4 deterministic reward from optimization; use semantic dimensions plus noncompensatory eligibility. Keep original hybrid scores as historical diagnostic only. Do not compare old and new evaluator numbers.
- L43–44: publish per-topic deltas and dimensions, not just mean. A higher hook/pacing must not compensate for material technical error, skipped requested concept, or owner-rule failure. Generate training only during hill-climb; score test only after prompt selection/freeze.

Concrete proposed replacement for L10–28 (retain imports; use diagnostics instead of incentive points):
```python
DIMS = ('hook', 'pacing', 'clarity')
AGENDA_REF = re.compile(
    r"\b(?:pona|adutha|next)\s+video\b|"
    r"\b(?:indha\s+video|inniki)\b[^.!?\n]{0,65}\b(?:paappom|paakkalaam)\b",
    re.I,
)
TAG = re.compile(r"<[^>\n]+>|\[[^\]\n]+\]")
# Flags, not automatic failures: acronyms such as SCADA may be intentional.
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
    if TAG.search(t): hard.append('non-spoken tag/bracket cue')
    if AGENDA_REF.search(t): hard.append('agenda or episode reference')
    recap = re.search(r'^\s*Summary\.\s*$', t, re.M | re.I)
    comment = re.search(r'^\s*Ungalukku oru problem\.\s*$', t, re.M | re.I)
    if not recap or not comment or recap.end() >= comment.start():
        hard.append('missing or out-of-order recap/comment marker')
    return {
        'words': len(w), 'avg_sent': round(sum(lens)/len(lens), 1),
        'qa': sum(s.endswith('?') for s in S),
        'lint_failures': hard,
        'tts_review': sorted(set(TTS_REVIEW.findall(t))),
    }
```

Marker lint above is tailored to the current prompt's mandatory spoken lines, not a general judgment of natural Tanglish. Review legitimate matches manually and test with owner production TTS; the regex is a check, not a language model. For future rounds, require a sidecar judge entry with numeric H/P/C, a list `material_errors` (verified or unresolved material claims, with sources), and boolean keys `coverage_ok`, `owner_story_ok`, `tts_ok` (actual review/listen), `visual_grounding_ok` (script feasibility, not actual rendered proof). Keep sidecar out of the narration. Concrete replacement for L33 and L38–41; keep surrounding loop/aggregation:
```python
# L33
if not os.path.exists(jf):
    raise ValueError(f'Missing judge file: {jf}')
with open(jf, encoding='utf-8') as handle:
    J = json.load(handle)

# L38–41 (inside the existing for f loop)
i = os.path.basename(f)[:-4]
with open(f, encoding='utf-8') as handle:
    r = rules(handle.read())
j = J.get(i)
flags = ('coverage_ok', 'owner_story_ok', 'tts_ok', 'visual_grounding_ok')
if (not isinstance(j, dict) or any(type(j.get(k)) is not int or not 0 <= j[k] <= 10 for k in DIMS)
        or not isinstance(j.get('material_errors'), list)
        or any(type(j.get(k)) is not bool for k in flags)):
    raise ValueError(f'Invalid or missing judge for {i}')
dims = {k: j[k] for k in DIMS}
comp = round(sum(dims.values()) / 3, 2)
eligible = (not r['lint_failures'] and not j['material_errors']
            and all(j[k] for k in flags))
rows.append({'id': i, **dims, 'composite': comp, 'eligible': eligible,
             'words': r['words'], 'avg_sent': r['avg_sent'], 'qa': r['qa'],
             'lint_failures': r['lint_failures'], 'tts_review': r['tts_review'],
             'judge': j})
```
Add `'eligible': all(x['eligible'] for x in rows)` to each split's aggregate at L43. Optimize only eligible **train** candidates; never use holdout to choose edits. If no candidates eligible, continue fixing the blocker, not maximizing composite. The above is proposal code, not a change to r0; it intentionally needs a new judge schema. Add fixtures for empty, wrong-port, short keyword-only, legitimate “inniki” scenario, delayed question-answer, TTS-styled numbers, missing comment prompt, and each eligibility flag. Gate actual episode runtime (6–8 minutes unless justified according to owner), 4 locations and 3–5s/15–25s visual cadence separately after narration + storyboard, not on text via invented timings.

## Exact proposed rubric replacement for next evaluator revision

Retain anchored whole-number 0–10 logic, but add the following preamble and replace the three dimension blocks (do not rescore r0 under new anchors informally):
```text
Judge only script text, blinded to candidate/version and other scores. Start at 5;
apply each compatible anchor once; clamp 0–10. Exclude recap, transitions and CTA
from narrative novelty. For timing approximations count whitespace words, then
verify actual hook duration with production TTS in a separate gate. No extra
credit for brevity, verbosity, formatting, or acronyms spelled in more tokens.
Use official technical references for disputed behaviors. Mark material errors
or missing preconditions that change the diagnosis; these block acceptance.
Report topic coverage, owner-story compliance, TTS and visual-grounding checks
separately. Unknown material facts are unresolved until verified.

hook
+2 first sentence shows a named actual machine/plant in operation
+2 by word 25, a concrete observable fault AND its consequence is established
+1 believable attempted check or constraint increases stakes without invention
-2 opening definition/history -2 agenda/other-episode reference
-1 generic symptom, no observable consequence

pacing
+2 each body beat advances the opening diagnosis/physical causal chain
+1 varied, natural spoken Tanglish; one thought at a time, no staccato/list reward
+1 cause, diagnostically meaningful check/fix, and observable recovery before recap
+1 concise recap <=12 short lines, comment problem distinct from opening
-2 disconnected fact dump -2 question answered in the immediately next sentence
-1 unrelated tangent or repeated explanation (do not double-count same evidence)
The timing and number of actual 3D shots are subsequent storyboard gates;
judge whether named parts/signals/actions can be shown and explained physically.

clarity
+2 new concepts explained in plain Tanglish at first use, in this problem
+2 accurate values, behaviors, model/standard-specific conditions
+1 concrete value/address/physical example explained in context
-3 material factual error or unqualified claim that changes the diagnosis
-1 unexplained prerequisite term -1 cluster of 3+ new unexplained concepts
Cap clarity at 3 if a material error is present; no eligible candidate
with a material error. Requested topic concepts cannot be silently omitted to
improve score. No word-count reward or arbitrarily short paragraph reward.
```
Separate owner-story check: one continuous plant story, no agenda/other episode/thumbnail mention, default no quiz, recap then different open-ended episode-specific real-world comment scenario without answer/options then one short CTA. A 5-s end-screen hold belongs to editor, not spoken text. Check no repeated comment question across episodes outside script-only scoring. Visual-grounding check: meaningful device internals, actual signal/part with direction and cause/effect, numerical value visible with explanation; verify real 3D model and framing in production QA. Do NOT pretend this is measured viewer retention; eventual retention analytics should validate the score's predictive value.

## One first prompt edit — train only

Replace v0 `prompts/script_prompt.md` L10, keeping all other lines identical:
> Explain real-life examples and connect them to the concept. Before emitting narration, verify every technical value, message field, operating behavior and necessary condition against the relevant official protocol specification or manufacturer manual (use supplied reference facts where available); explain the verified mechanism in the opening plant's actual signal path. Scope device/configuration-dependent claims explicitly. Never invent an unsupported fact or silently skip a requested concept; send unresolved claims for review outside the spoken script.

This is one factual-grounding/causal-accuracy edit, not a new length constraint or multiple simultaneous prompt experiments. Training-only evidence: raw clarity 1.50/1.25, while pacing 9.00 and hook 6.25; RTU framing, VFD frequency scope, PROFINET conditional diagnostics and TCP framing all warrant review. Fix accuracy before improving the flashy hook. The current prompt L7 already says open on a plant problem, but merely repeating that rule will not fix false explanations. Supply reference facts from official sources per training topic (same references to baseline/candidate if used to compare; avoid confounding changed context with prompt effect). Verify that the generation environment can access those references; otherwise provide the same frozen fact sheets to both v0 and candidate. If accuracy clears gates, the *next* single edit could tighten L7 to a specific visible failure by spoken word 25, but do not combine now.

Protocol: freeze prompt, rubric, scorer, topic sets, reference context, judge instructions and generation settings. Re-score v0 under any revised metric before comparing, use multiple genuinely fresh blind judge contexts (random IDs/order; no earlier values/round labels; ideally 3+ calls/judges), and run paired train comparisons on all 4 topics (multiple generations to estimate generation variance too). Accept only if all candidates pass hard gates, no topic/dimension has a material regression, and train improvement is robust above repeat variability (e.g. lower bound of paired uncertainty above zero with sufficient replicates; small sample means don't overclaim). Until then adopt a conservative practical margin e.g. 0.3 on mean 0–10 scalar, not a statistical confidence limit. Train only; retain test blind to writers/tuning, evaluate once after freezing selection. Since I saw the two baseline holdout scripts as requested, keep them out of my edit reasoning and add new hidden test topics for a stricter final audit. Quality and completeness may require more words; no compression target.
