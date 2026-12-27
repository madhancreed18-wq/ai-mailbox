# Frozen facts — Modbus RTU (train)
Revision F1, 2026-12-27. Same input for v0f and v1; do not turn this into spoken citations or tune the held-out topics. Values below are standard rules or explicitly marked examples. Device-specific register maps and serial settings require the actual manual.

| ID | Verified fact | Official source |
|---|---|---|
| RTU-01 | RTU specifies binary serial framing; the common two-wire RS-485 installation is a physical layer, not Modbus itself. RS-485 Modbus also specifies a signal common conductor; four-wire implementations exist. | [S] §§2.3, 2.5, 3.2, 3.6 |
| RTU-02 | One serial master initiates transactions; a slave normally replies only to its own addressed request. Unique device addresses 1–247; address 0 is a write broadcast with no response; 248–255 reserved. | [S] §§2.1–2.2 |
| RTU-03 | RTU ADU order is one address byte, function code, data, two CRC bytes. Function/data are the application PDU. | [S] §§2.3, 2.5.1 |
| RTU-04 | Function 03 (0x03) reads contiguous 16-bit holding registers; request contains start offset and quantity (1–125). Response includes byte count and register values. | [A] §6.3 |
| RTU-05 | Function 06 (0x06) writes one holding register at its specified offset, with a 16-bit value. Successful normal response echoes request. | [A] §6.6 |
| RTU-06 | PDU register addresses are zero-based. In the conventional 4xxxx holding-register notation, 40001 maps to offset 0 (00 00) for FC03/06. Do not send decimal 40001 as the offset; vendor display/API numbering varies. | [A] §§4.4, 6.3, 6.6; [I] FC03 example |
| RTU-07 | CRC-16 is calculated across address, function and data bytes; low CRC byte first. A corrupt RTU request is discarded rather than treated as a valid command. CRC is error detection, not security or a guarantee of delivery. | [S] §§2.4, 2.5.1.2 and annex B |
| RTU-08 | Nodes must agree on serial mode and port settings. Standard RTU uses 8 data bits, even parity by default with one stop bit; no parity uses two stop bits. 9600 baud is an illustrative supported rate; not a universal fixed setting. Vendor-specific 8N1 must be explicitly identified, not taught as standard RTU framing. | [S] §§2.5, 2.5.1, 3.2; implementation classes table p.34 |
| RTU-09 | RTU frame separation uses at least 3.5 character times; excessive gaps inside a frame can invalidate it. Above 19.2 kbit/s the guide recommends fixed 750 µs / 1.75 ms intercharacter/interframe timers. Avoid treating all serial speeds alike. | [S] §2.5.1.1 |
| RTU-10 | The RS-485 balanced pair uses the relative voltage of two conductors; common-mode disturbance can be rejected within receiver limits, not all noise. Follow documented D0/D1/common, bus termination at physical ends and manufacturer polarity labels. | [S] §§3.3–3.4, 3.6 |
| RTU-11 | Duplicate IDs violate unique addressing; two slave responses may collide/corrupt a frame or produce ambiguous response/timeout. This is a possible cause, not proof from one CRC error. Verify IDs and configure the master accordingly. | [S] §§2.1–2.2, 2.4, 2.5.1 |
| RTU-12 | A communication failure does not mandate a PLC display value of zero. A serial master detects error/absence and decides retry/timeout handling; what the application displays is its own logic (e.g., stale value, bad quality or engineered substitute). | [S] §2.4 master state diagram and response timeout; application example is an inference, not a mandated value |

**Sources (frozen editions):**
- [S]: Modbus Organization, *Modbus over Serial Line Specification and Implementation Guide V1.02*, 20 Dec 2006, https://www.modbus.org/file/secure/modbusoverserial.pdf (current listed serial guide: https://www.modbus.org/modbus-specifications).
- [A]: Modbus Organization, *Modbus Application Protocol Specification V1.1b3*, 26 Apr 2012, https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf.
- [I]: Modbus Organization, *Introduction to Modbus*, FC03/06 relative-address examples, https://www.modbus.org/introduction-to-modbus (accessed 2026-12-27).

Required topic concepts: RS-485, slave ID, FC03/06, CRC, conventional 40001 vs wire offset. Other facts are grounding/constraints, not a demand to recite every one.
