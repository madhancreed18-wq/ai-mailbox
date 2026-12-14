# EP29 – clips received (2026-12-13)

All 1920×1080, 30 fps. Audio track present but is system sound only → muted in edit.

| Slot | Upload file | Len | Content | Edit notes |
|---|---|---|---|---|
| clip01_download | eb713218-2026-12-12_13-10-54 | 42 s | Chrome Guest → deltaww → Products menu → PLC → Downloads → search "ISPSoft V3.25" → EULA, Cloudflare verify, tick → Download → Save dialog | Guest mode, no history/overlay ✓. Fast-forward menu browsing, cut Cloudflare wait. Blur Save dialog folder list. |
| clip01b_commgr | 54d60e66-2026-12-12_22-50-39 | 28 s | Download Center → search "COMMGR V2.11" → EULA → Download → Save | Blur Save dialog folder list. |
| clip02a_extract_ispsoft | 1c314e33-2026-12-13_11-22-56 | 19 s | WinRAR → Extract to → progress | Blur Explorer sidebar (OneDrive org name). WinRAR "days left" title – crop. |
| clip02b_extract_commgr | 30a4c4d3-2026-12-13_11-23-21 | 12 s | WinRAR extract COMMGR | same blur |
| clip02c_run_setup | 0fc508a7-2026-12-13_11-26-27 | 20 s | Explorer, select ISPSoft3.25 setup, wait (UAC) | mostly idle – use 2–3 s only |
| clip02d_install_ispsoft | 0171cbd6-2026-12-13_11-27-28 | 155 s | ISPSoft setup → Customer info → install → HWCONFIG 4.15 setup → complete | **Blur user name in Customer Information.** Speed ramp 8–15×. |
| clip02e_install_commgr | 9775d58c-2026-12-13_11-30-07 | 163 s | COMMGR 2.11 setup (prep, VC runtimes) → destination → Finish | Speed ramp 10–20×. |
| clip03_new_project | 10bb5f63-2026-12-13_11-40-08 | 45 s | Start menu → ISPSoft → File New → name, Controller DVP, PLC type SS2 → project tree | **Blur Start-menu Recent list.** |
| clip03b_tree_tour | 1458d62d-2026-12-13_11-42-25 | 29 s | Clicks through project tree: Device Comment, CARD Utility, SS2 (Resource range, Device allocation), Tasks, Global Symbols → Main Table opens | good for "edhu edhukku" explanation |
| clip04_symbols_a | 0e92d3ee-2026-12-13_11-43-18 | 87 s | Main Table → Add Symbol: Start_PB X0 BOOL "Motor Start", Stop_PB X1 "Motor Stop", Motor_Run Y0 | |
| clip04_symbols_b | 744773f8-2026-12-13_11-45-00 | 63 s | OL_Trip X2 "Motor Trip", Motor_Status Y1 "Motor Lamp" | |
| clip05-08_ladder | 74067c35-2026-12-13_11-53-08 | 310 s | Programs → create POU (Ladder) → rung: Start_PB NO, **Stop_PB NC**, OL_Trip NO → Motor_Run coil, Motor_Status parallel coil, Motor_Run seal-in → compile 0 errors | Stop_PB is NC here = the "wrong way" |
| clip09_simulator | 3b992b9d-2026-12-13_23-33-42 | 186 s | COMMGR add driver (Type Simulator, DVP SS2) → ISPSoft Communication Setting → download → RUN → monitor (NC version: contact passes with nothing pressed = wrong) → edit Stop_PB to NO → download → Set On X1, X2 → Set On/Off Start → seal-in holds → Stop Set Off → motor off → Stop back On → stays off | Contains the full **wrong way → right way** moment ✓ |

| clip10_overload | e2d730e6-2026-12-14_10-22-12 | 31 s | Running → OL_Trip Set Off → motor off → hover tooltips (X2 OL_Trip Motor Trip, Y0 Motor_Run) → OL_Trip Set On → stays off → Start pulse → runs | ✓ |

clip11_real_plc: owner has no PLC → skipped; real-PLC paragraph uses the 3D panel.

Note (owner, 2026-12-14): X inputs could be Set On/Off only after enabling the toolbar button **"Set MPU X On/Off"** (in clip09_simulator). Zoom + highlight that click in the edit. Do NOT explain Force in the video.
