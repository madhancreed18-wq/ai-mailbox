# Industrial communication series (explanation style, 3D)
Order (one protocol per episode, each stands alone):
1. EP31 Modbus RTU over RS-485 (master/slave, frame, registers, wiring, field mistakes)
2. Modbus TCP (Ethernet, IP, port 502, unit ID, gateway RTU<->TCP)
3. Profibus DP
4. Profinet
5. EtherNet/IP
6. CC-Link / CC-Link IE
7. CANopen
8. IO-Link
9. OPC UA / MQTT (PLC to SCADA / cloud)
Then back to PLC (new concept).

## EP31 visuals
- Hook: engineer task (4-20 mA temperature) -> manager wants more -> wire explosion -> Industrial Communication. See edit-concept.md.
- 3D panel (EP29 panel style, isolator/MCB/terminal strip): Delta DVP14SS2 COM2 RS-485 (+/-), VFD, energy meter, temperature controller on DIN rail, daisy-chained twisted pair, 120 ohm resistors at both ends.
- Differential signal: A/B waveforms with common-mode noise riding on both, difference clean.
- Frame packets travelling along the cable: [ID][FC][ADDR][COUNT][CRC]; non-matching slaves ignore (dim), matching slave replies.
- Register map table on the energy meter (3D panel-style board, not a heavy 2D card).
- Settings: 9600 / Even / 1 on both sides.
- Star vs daisy-chain reflection; termination.
- Mistakes: A/B swapped, duplicate ID, baud mismatch, no termination.
- EP31 = Modbus RTU only (detailed: half duplex, ID 1-247, 3.5-char gap, timeout/retry, 4 data types + FCs, offset, 32-bit word order, exception codes). EP32 = Modbus TCP (separate, standalone).
