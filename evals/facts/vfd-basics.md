# Frozen facts — VFD basics (train)
Revision F1, 2026-12-27. Identical input for v0f and v1. Scope a typical voltage-source AC drive feeding a three-phase induction motor. Illustrative values are not installation or tuning prescriptions.

| ID | Verified fact | Official source |
|---|---|---|
| VFD-01 | The drive varies the frequency and effective voltage supplied to the motor. In a typical AC drive, the rectifier converts fixed-frequency AC input to DC; common conventional designs use a diode bridge, while other designs exist. | [D1] Fig. 2; [D4] p.14 |
| VFD-02 | DC link/bus stores and filters rectified energy (capacitors, and depending on design inductance), smoothing ripple; it is not the output motor frequency. | [D4] p.14; [D105] §2.0 |
| VFD-03 | On the cited ABB conventional drives, approximate bus voltage is 1.35 × line-line RMS input under load and 1.41 × unloaded; actual value varies with supply, topology and load. For an illustrative 415 V line-line supply, ~560 V loaded, ~585 V unloaded. Never claim a single exact DC bus voltage for all drives. | [DC] p.1; [FW2] DC voltage levels table |
| VFD-04 | IGBT inverter switches DC into pulses; PWM changes pulse pattern/width to synthesize an AC fundamental of desired voltage and frequency. Instantaneous output voltage is pulsed, not a clean sine; motor current/flux may be much smoother. | [D1] Fig. 2 and scalar V/f; [D105] §2.0 |
| VFD-05 | A motor's rotating field synchronous speed is 120 × electrical frequency (Hz) / pole count in rpm; e.g., four poles at 50 Hz -> 1500 rpm. | [M] §9.3 |
| VFD-06 | An induction motor under normal motoring runs somewhat below synchronous speed due to slip, depending on load and motor design. Around 1450 rpm is a plausible four-pole 50 Hz example, not a universal exact motor speed. | [M] §9.3; [D4] p.14 |
| VFD-07 | For basic scalar V/f below base frequency, reducing voltage with frequency approximately maintains magnetic flux. Illustrative linear ratio on 415 V at 50 Hz: about 207.5 V at 25 Hz; actual low-speed compensation, voltage limits and other control modes differ. | [D1] Fig. 3; [D105] §2.0; [FW] scalar motor control |
| VFD-08 | Frequency, current, speed, voltage and mechanical/motor limits constrain the output; not any arbitrary frequency. Select settings from motor nameplate/application and drive manual, and do not assume running a conveyor at every frequency is safe. | [FW] Limits submenu p.58; [MG] §10.3 |
| VFD-09 | Acceleration/deceleration ramps limit rate of reference change. On ABB ACS580, frequency ramp time is defined relative to frequency scaling parameter 46.02; a five-second selected ramp is not necessarily a five-second transition from any speed to any other speed. | [FW] parameters 28.72–28.73 |
| VFD-10 | Too-fast acceleration with heavy/inertial load can demand more current/torque and trip or cause a drive to limit/extend the ramp. ABB ACS580 can extend it when torque limits are reached. Not every short acceleration causes an overcurrent trip. | [FW] parameters 23.12, 28.72; [M] §9.4 |
| VFD-11 | During fast deceleration or an overhauling load the motor may regenerate into the DC link, raising its voltage. A drive may reduce generating torque/extend the ramp; it may trip if voltage exceeds allowable limits. | [FW1] p.137, DC voltage control; [FW] 23.13 |
| VFD-12 | For some high-inertia applications, longer deceleration is adequate; where short deceleration is required, properly rated compatible braking chopper/resistor or another supported regenerative solution may be needed. Not every drive supports a directly connected resistor; follow that hardware manual and safe design. | [FW] 23.13 and 28.73; [FW1] p.137 |

**Sources (frozen editions and section locators):**
- [D1]: ABB, *Technical guide No. 1 – Direct Torque Control*, 3AFE58056685 Rev D, p.8, https://library.e.abb.com/public/3dc7259dcd684a55841165ddefe7eb3f/Technical_guide_No_1_3AFE58056685_RevD_EN.pdf.
- [D4]: ABB, *Technical guide No. 4 – Guide to variable speed drives*, Rev C, p.14, https://library.e.abb.com/public/5212850908d44d979d34b61b703feeaa/ABB_Technical_guide_No_4_REVC.pdf.
- [D105]: ABB, *Technical Guide No. 105 – AC Drive Motors*, §2.0, https://library.e.abb.com/public/5bb2a39854cc468695bcd63b6c2df9bd/SOUND.pdf.
- [DC]: ABB, *Technical Note 225 – DC Voltage Levels*, p.1, https://library.e.abb.com/public/8aea1896a6b64d5cadcc71955dfd1d00/LVD-EOTKN225U_en_A_Tech%20Note%20255_%20DC%20Voltage%20Levels.pdf.
- [M]: ABB, *Motor Guide*, 9AKK105285 Rev C, Oct 2018, §§9.3–9.4, https://library.e.abb.com/public/891764f173c5494b82b7e66e0b2d6080/9AKK105285%20REV%20C%2010-2018.pdf.
- [MG]: ABB, *Low voltage motors Motor Guide*, July 2019, §10.3, https://library.e.abb.com/public/1fd380f8ca8b4934ae3fa609d764fd33/21043_ABB_Motor_Guide_REV_D.pdf.
- [FW]: ABB, *ACS580 drives standard control program firmware manual*, Rev G, p.58 and parameters 23.12–23.13/28.72–28.73, https://library.e.abb.com/public/98541e3698b4490b8bf7b6b38ad34bdf/EN_ACS580_standard_control_program_FW_G_A5.pdf.
- [FW1]: ABB, same product firmware manual Rev E, p.137, https://library.e.abb.com/public/e61bd38148024a94947662a2002d3a37/EN_ACS580_standard_control_program_FW_E_A5.pdf.
- [FW2]: ABB, same product firmware manual Rev J, p.193, https://library.e.abb.com/public/d03c76db17d34239a838ed3baf814028/EN_ACS580_FW_J_A5.pdf.

Required topic concepts: speed/frequency mechanism, rectifier, DC bus, IGBT inverter, V/f, acceleration/deceleration. Examples should stay connected to the actual load and specify limits/conditions; no unsafe electrical service procedure.
