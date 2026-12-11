# EP28 – shot list (paragraph → visual → who makes it)

Owner: **G** = ChatGPT (Blender GLB / renders, mailbox 153 + 154), **C** = Claude (Inkstroke scenes, 2D diagrams, montage, mix, thumbnail).
Timing for every cue comes from ChatGPT (`recording-ep6/`). Nothing is rendered before that.

| P | Narration (short) | Visual | Asset | Owner |
|---|---|---|---|---|
| 1 | Assembly line… control panel, brain/nerve | Whiteboard line: conveyor + motor + sensor wired to a closed panel; panel glows as "brain" | 2D doodle + `panel.glb` (door closed) | C (+G model) |
| 2 | Enclosure: wall mount / floor standing / single, double door / MS powder coat / SS | Three enclosures side by side, labels pop on each word | `enclosures.glb` | G |
| 3 | IP rating, two digits, IP54 / IP65 | "IP 5 4" card: first digit = dust icon, second = water icon; IP65 spray animation | 2D card | C |
| 4 | Mounting plate, DIN rail 35 mm, click | Door opens, plate slides out, device clicks onto rail | `panel.glb` (`door`, plate), `din` anchor | G model, C anim |
| 5 | Wire duct, cover, spare space, AC/DC separate ducts, noise | Duct cover slides off, wires visible; AC duct vs DC duct highlight; noise squiggle on a sensor wire | `panel.glb` (`duct_cover_*`) + 2D noise overlay | G / C |
| 6 | Cable gland | Close-up gland, cable pushed in, seal | `gland.glb` | G |
| 7 | Main isolator, door interlock, incoming terminals live | Isolator close-up, handle ON → door locked; red "LIVE" glow on incoming terminals | `panel.glb` anchors `isolator`, `isolator_in` | G / C |
| 8 | Surge protection device | Lightning spike → SPD → earth arrow | `panel.glb` `spd` + 2D spike | G / C |
| 9 | MCB per section | MCB row, one trips (handle down), only that branch goes dark | `panel.glb` MCBs | G / C |
| 10 | SMPS 415/230 → 24 V DC, L N PE, +V −V, DC OK, pot, sizing, control transformer | SMPS close-up, terminals light in order; sizing sum card (PLC + sensors + relays + margin) | `smps.glb`, 2D sum card | G / C |
| 11 | Terminal blocks: feed-through, PE, fuse, jumper, panel top / field bottom | Terminal row close-up, each type pops; jumper bar highlight | `terminals.glb`, `tb.glb` | G |
| 12 | PLC brain, compact vs modular, LEDs | Delta DVP compact vs Delta AH modular rack side by side; I/O LEDs blink | `plc.glb`, `plc-modular.glb` | G |
| 13 | Input wiring: button +24 → X0, S/S → 0 V; sensor brown/blue/black; PNP/NPN | 2D wiring schematic with current-flow dots; PNP/NPN toggle; mismatch case: sensor LED on, PLC LED off | 2D schematic + `sensor.glb`, `pushbutton.glb` | C (+G) |
| 14 | Outputs: relay vs transistor, interface relay, SSR | Y0 → relay coil → contact → load schematic; SSR close-up | 2D + `relay.glb`, `ssr.glb` | C / G |
| 15 | Contactor A1/A2, 3-phase, overload, MPCB | Contactor close-up: coil energised → contacts close → motor spins; overload trip flag | `contactor.glb`, `mpcb.glb` | G |
| 16 | VFD speed | VFD close-up, motor speed dial 25 → 50 Hz | `vfd.glb` + 2D motor | G / C |
| 17 | Network switch, laptop online | Switch with cables to PLC, VFD, HMI; laptop plugs in | `switch.glb` (+ laptop from EP24) | G |
| 18 | Door: HMI, push button colours, lamps, temp controller, selector | Door front, items pop by colour word | `panel.glb` door | G |
| 19 | E-stop, hardwired | E-stop pressed → coil supply line cut (2D overlay), motor stops | `estop.glb` + 2D | G / C |
| 20 | Wire colour code, ferrule crimp | Colour chart card; ferrule crimp close-up | 2D card + `ferrule.glb` | C / G |
| 21 | Number sleeve, same number both ends, same potential, X0/Y0, drawing pocket | 2D mini drawing: wire 24V, X0 both ends highlight; drawing pocket on door | 2D + `panel.glb` `pocket` | C |
| 22 | Earth, earth strap, leakage | Earth wires glow green-yellow to earth bar; leakage arrow to earth | `panel.glb` | G / C |
| 23 | Cooling, fan, filter | Air-flow arrows: cool in bottom, hot out top | `panel.glb` `fan` + 2D arrows | C |
| 24 | Summary | Power-flow chain: Isolator → SPD → MCB → SMPS → TB → PLC → relay/contactor/VFD → motor | 2D flow | C |
| 25 | "real panel-ai paarunga" + montage | 11 owner photos, Ken Burns, labels (no customer names) | local photos (not in repo) | C |
| 26 | Next video + CTA | End card | existing brand end card | C |
