# Production team – Factory Decode Tamil

| Role | Who | Owns |
|---|---|---|
| Owner | Madhan | Final say. Two approvals (gates 1 and 3) and the narration recording |
| Director | Claude (main chat) | Runs the gates, settles disagreements, writes scene code, renders, writes the mailbox |
| Channel analyst | agent `channel-analyst` | What to make next; what the numbers say after upload |
| Script writer | agent `script-writer` | Storyline and narration |
| Technical checker | agent `tech-checker` | Every fact, number, address and terminal |
| Viewer critic | agent `viewer-critic` | Where a real viewer would get bored or lost |
| Visual director | agent `visual-director` | Shot list and ChatGPT asset brief |
| QA inspector | agent `qa-inspector` | Pass/fail before and after the render |
| Asset studio | ChatGPT (mailbox) | 3D models, narration timing, thumbnail device images, second opinion on story |

The writer never approves the script and the director never approves the render: a different member checks each piece.

## Gates
| # | Work | Output in `episodes/NN-name/` | Passes when |
|---|---|---|---|
| 1 | Analyst proposes topic; writer proposes the story | `story.md` (max 1 page: hook problem, cause, reveal, quiz scenario, comment question) | **Owner approves** |
| 2 | Writer drafts; tech-checker and viewer-critic review in parallel; writer fixes | `tts-script.txt`, `review-script.md` | No open BLOCKER; critic scores ≥ 8/10 on hook, flow and clarity |
| 3 | Visual director plans | `storyboard.md` + asset brief in `mailbox/` | **Owner approves the shot list (text)** |
| 4 | Owner records; ChatGPT delivers timing + assets | `recording-epNN/`, `assets-chatgpt/` | Director reviews the whole delivery at once; one fix list |
| 5 | Director builds scenes; QA inspects stills + `audit.mjs` | `qa.md` | All checks PASS. Only then the single full render |
| 6 | QA checks the finished file; thumbnail and upload kit | `upload-kit.md` | PASS |
| 7 | 3–7 days after upload, analyst reads retention | new lines in `docs/video-lessons.md` | Each lesson names a timestamp and a rule |

Recording happens only after gate 2, because the owner's TTS quota is about 10 generations a day.

## Rules that keep this cheap
- An agent gets file paths, not pasted content, and replies in under 400 words.
- At most **two** review rounds per gate. Anything still open goes to the owner as one clear choice.
- Findings are `BLOCKER` (wrong or will lose viewers), `FIX` (worth doing) or `IDEA` (optional). No praise lists.
- Every finding quotes the line or timestamp and gives the replacement, not just the complaint.
- ChatGPT runs on **6.2 Sol High**. Don't use Astra: it burns too many tokens.
- ChatGPT chats live in the "Factory decode" project: "Create Community Images" for community posts, "Approval clarification" for episode assets. Reuse them; don't open new ones.
