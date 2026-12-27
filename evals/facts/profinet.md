# Frozen facts — PROFINET IO (train)
Revision F1, 2026-12-27. Identical input for v0f and v1. Scope ordinary PROFINET IO and supported IRT applications; distinguish device-dependent capabilities.

| ID | Verified fact | Official source |
|---|---|---|
| PN-01 | PROFINET is an industrial Ethernet communication system, supporting controllers (e.g. PLC), IO devices (e.g. remote I/O/drives) and engineering/supervisor access; it is not restricted to one PLC brand. | [P] §§1, 2.1 |
| PN-02 | Every commissioned IO device has a unique configured station/device name within the IO system. Engineering associates this name with the configured device; MAC and IP are resolved during startup. | [P] §2.5 |
| PN-03 | DCP discovery/configuration can assign a station name to a device's MAC address and set its IP according to the project. Other supported IP-assignment methods exist, including DHCP or manufacturer mechanisms. Name and IP are both meaningful; do not say PROFINET has no IP. | [P] §2.5 |
| PN-04 | Replacement may be commissioned by assigning the configured station name to the compatible replacement; in supported topology-based setups the controller can assign it automatically. Correct configured device/module compatibility still matters. Wrong/missing/duplicate names are a plausible cause of startup failure, not the only cause. | [P] §§2.5–2.6 |
| PN-05 | GSDML describes the device identity, structure, supported communication, process data, parameters and diagnostics; the engineering project sets expected slots/subslots. | [P] §2.6; [G] description |
| PN-06 | IO controller and IO device independently produce cyclic data for their consumer: typically outputs/control from controller to device; inputs/status back. The cyclic RT data travels at Ethernet layer 2 without TCP/IP overhead, while other IP traffic can coexist. | [P] §§2.1, 3.1 |
| PN-07 | Update time is configurable per connection/device and application. Four milliseconds is an example, not a default or the same as PLC scan time. The device and controller must support the selected update interval. | [P] §3.1 and Fig. 11 |
| PN-08 | Watchdog/monitoring derives from multiples of the configured update time; data status helps receiver detect invalid communication. Do not infer a specific safe output or zero on all failures. | [P] §3.1 |
| PN-09 | IRT (Isochronous Real-Time) is hardware-supported time synchronization plus planned reserved bandwidth for deterministic cyclic packets; supported devices and configured network are required. Ordinary RT or an arbitrary unmanaged switch is not automatically IRT. | [P] §§1.2, 5; Fig. 17 |
| PN-10 | Diagnostic alarms can signal device/module/connected-component faults that the actual sensing electronics detect (e.g., missing load power or wire break). They identify a supported fault/location; not every device/channel implements every diagnostic. | [P] §3.3; [G] device diagnosis |
| PN-11 | Example vendor condition: Siemens ET 200eco PN analog output wire-break diagnostic is mode/configuration dependent, enabled in current mode; detection is not available in zero range. Hence an exact channel alarm requires a supporting module/channel and enabled detection; use the engineering diagnostic view only where supported. | [V] §10.2, p.197; [P] §3.3 |

**Sources (frozen editions):**
- [P]: PROFIBUS & PROFINET International (PI), *PROFINET Technology and Application – System Description*, 2018 English update, order 4.132, https://www.profibus.com/fileadmin/media/downloadsection/technical_description_%26_books/PROFINET_System_Description_engl_2018_Update.pdf.
- [G]: PI, *GSDML/GSDX Specification for PROFINET*, description, https://www.profibus.com/download/gsdml-gsdx-specification-for-profinet (accessed 2026-12-27).
- [V]: Siemens, *ET 200eco PN Operating Instructions*, 07/2022, A5E01250250-AN, https://support.industry.siemens.com/cs/attachments/29999018/et200eco_pn_operating_instructions_en-US_en-US.pdf#page=197 (vendor-specific diagnostic example, not universal).

Required topic concepts: device name vs IP, cyclic data/update time, IRT, diagnostics. 4 ms is teaching example; show the correct controller/device path and actual alarm/repair.
