---
name: episode
description: Run a Factory Decode Tamil episode through the production team. Use when the owner says to start, continue or review an episode, e.g. "EP34 start pannu", "next video", "script review pannu".
---
1. Read `docs/TEAM.md` and `docs/OWNER-RULES.md`, then `git pull` and look at the newest mailbox messages.
2. Work out the current gate from the files in the episode folder, and tell the owner in one line which gate it is.
3. Run that gate with the agents named in TEAM.md. Run independent reviewers in parallel. If an agent type isn't registered, use a general-purpose agent told to follow `.claude/agents/<name>.md`.
4. Stop only for the owner's two approvals, the recording, or a missing ChatGPT delivery. Give scripts in full in the chat, ready to paste into TTS.
5. Commit and push each gate's output. Requests to ChatGPT go through `mailbox/` only.
