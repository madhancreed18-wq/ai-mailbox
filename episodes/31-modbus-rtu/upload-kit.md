# EP31 upload kit

**Title**
Modbus RTU Explained in Tamil | RS-485, Slave ID, Registers, Function Codes, CRC | Industrial Communication Part 1

**Description**
4–20 mA-la oru value thaan varum. Energy meter, VFD, temperature controller-kulla irukura ellaa data-vum PLC-ku ore RS-485 line-la eppadi kondu varradhu? Indha video-la Modbus RTU-va basic-lendhu practical troubleshooting varaikkum 3D animation-la paakkalaam: cable-kulla bits eppadi oodudhu, meter-kulla registers eppadi irukku, PLC anuppura actual message enna.

Indha video-la:
• Industrial communication edhukku? 4–20 mA limit
• Bit, byte, serial communication, baud rate (9600 / 19200)
• RS-485 vs Modbus – rendum onnaa? (A/B, D+/D- terminals)
• Daisy chain, Slave ID (1–247, 0 = broadcast), Master/Slave, Polling
• Registers & register map (40001…), manual edhukku mukkiyam
• Function codes: Coil 01/05/15, Discrete Input 02, Input Register 04, Holding Register 03/06/16
• Real frame: 01 03 00 00 00 01 84 0A – ovvoru byte-um enna
• Address offset (40001 → 0) – romba common mistake
• CRC, Modbus frame, 3.5-character silent gap
• Scaling (2305 × 0.1 = 230.5 V), 32-bit float, word order
• Troubleshooting: baud/parity (8E1), same ID, A/B polarity, 120 Ω termination, timeout vs exception (01/02/03)
• 4–20 mA vs Modbus – edhu eppo use pannanum

Chapters
0:00 Intro – 4–20 mA task
1:24 Industrial communication
2:08 Bit & byte
2:29 Serial communication
2:44 Baud rate
3:02 Communication protocol
3:48 Modbus RTU / ASCII / TCP
4:00 RS-485 terminals (A/B, D+/D-)
4:22 RS-485 vs Modbus
4:42 Daisy chain
4:53 Slave ID
5:38 Master/Slave, request/response, polling
5:54 Registers & register map
6:48 Function codes & data types
7:53 Real Modbus message byte by byte
8:39 Address offset (40001 → 0)
9:23 CRC – error check
10:00 Modbus frame & silent gap
10:14 Scaling
10:38 32-bit value & word order
11:21 Troubleshooting – settings, ID, wiring
12:03 Timeout
12:16 Exception response
12:44 Back to the task – one RS-485 line
13:02 4–20 mA vs Modbus
13:28 Summary
14:02 Quiz

Industrial Communication Series:
Part 1 – Modbus RTU (this video)
Part 2 – Modbus TCP (coming next)

#modbus #modbusrtu #rs485 #plctamil #industrialautomation #factorydecodetamil

**Tags**
modbus rtu tamil, modbus tamil, modbus rtu explained, rs485 tamil, rs485 vs modbus, modbus registers, modbus function codes, modbus slave id, modbus crc, modbus address offset, 40001 register, energy meter modbus, vfd modbus communication, plc communication tamil, industrial communication tamil, plc tamil, factory decode tamil, industrial automation tamil

**Thumbnail**: thumbs/thumb-A.png
**Pinned comment**
Quiz answer enna – A, B, illa C? Unga factory-la endha device-ku Modbus use pannureenga? Comment-la sollunga 👇
