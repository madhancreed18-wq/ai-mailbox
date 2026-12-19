# Video production – lessons & rules (Factory Decode Tamil)

The owner's goal is **3 videos a week**, and every rule here serves that goal. Read this file before every episode, and add to it after every episode.

## What went wrong on EP30–EP31 (Dec 2026)
- **Too many full re-renders.** EP31 was rendered 3 times at 2+ hours each, because problems were found only after rendering:
  - stickman quality;
  - cable/port accuracy;
  - labels cut in zoomed shots.
- **QA was a handful of stills.** Labels cut in more than 5,000 frames went unnoticed until the owner saw them.
- **Too much time on a side project** (the 3D stickman in Blender) in the middle of an episode.
- **Visuals were monotonous.** One control panel for 15 minutes is boring.
- **ChatGPT was under-used or given vague briefs.** He delivered, but not the variety we needed.
- **Improvements the owner asked for were not written down,** so he had to repeat them.

## Rules from now on
1. **Storyboard first, render once.** Before any render, write a shot list with at least **4 different locations/sets per video**, and a new visual every 15–25 s. Examples:
   - plant floor wide shot;
   - machine with motor + VFD;
   - MCC / panel interior;
   - SCADA/HMI PC screen;
   - cable macro;
   - oscilloscope view of the signal;
   - field device in the process (pipe, tank, conveyor).

   The owner approves the shot list (text), not test renders.
2. **Automated QA before every full render.** Run `episodes/31-modbus-rtu/src/audit.mjs` (labels on screen, no overlap) plus the checks below. The full render starts only when everything passes.
   - Labels/tags fully inside the frame, no overlap, text not truncated.
   - When the narration names a device feature, port or terminal, the 3D model shows it **at that moment**.
   - Communication cables appear only when communication is introduced. They go to the **correct port/terminals** (D+/D-/SG, A/B), with cores into the terminals, routed through ducts.
   - Brand address formats match the brand.
3. **Stickman stays out of 3D videos** until he is reworked separately (not during an episode).
4. **ChatGPT gets big, precise jobs via the mailbox, early (day 1 of each episode):**
   - narration timing;
   - scene/environment models (plant floor, machine, PC desk, MCC room, field devices);
   - reference images;
   - thumbnail device images.

   Briefs need exact specs and pass/fail checks.
5. **Token budget.** No partial drafts and no "test full renders". Render each segment once, poll rarely, and fix only the chunks that change.
6. **Length.** Our own analytics: 4–5 min videos keep 44–67 % retention, 8–10 min videos keep 18–28 %. For a 3/week cadence, aim for **6–8 min** unless the topic really needs more.

## Weekly cadence (3 videos)
- **Day 1:** script for video A, and the ChatGPT asset brief for A.
- **Day 2:** the owner records A. ChatGPT sends timing + assets. Claude writes the storyboard + scene code, runs the audit, renders once.
- In parallel, the scripts for B and C follow the same pipeline, offset by one day.
- Reuse the scene library (panels, plant floor, PC desk) across episodes, so each new video only adds what is new.
