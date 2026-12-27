# Frozen facts — Modbus TCP (train)
Revision F1, 2026-12-27. Identical input for v0f and v1. Scope: conventional unencrypted Modbus TCP, not Modbus Security. Device-specific port configuration, register maps and gateway routing require its manual.

| ID | Verified fact | Official source |
|---|---|---|
| TCP-01 | Modbus application PDU remains function code + data. TCP mapping attaches MBAP ahead of PDU, not a serial RTU address/CRC trailer. | [T] §§3.1.1–3.1.2; [A] §4.1 |
| TCP-02 | Conventional Modbus TCP service uses TCP destination/listening port 502; the client opens a TCP connection. Client source port is not necessarily 502. A switch change alone does not imply a firewall block. | [T] §§3.1.3, 4.2 TCP connection management |
| TCP-03 | Client initiates a Modbus application request, server processes it and returns a response or exception as appropriate; PLC/SCADA roles depend on their actual configuration, not equipment names. | [T] §§1, 2, 4.4 |
| TCP-04 | MBAP means Modbus Application Protocol header, seven bytes: transaction ID 2, protocol ID 2, length 2, unit ID 1. | [T] §3.1.3 |
| TCP-05 | Client assigns transaction ID and server echoes it, allowing responses to be associated with requests on the connection. | [T] §§3.1.3, 4.4.1 |
| TCP-06 | Protocol ID is 0 for conventional Modbus TCP. Length counts subsequent bytes, including unit ID and PDU (not preceding header fields). It identifies message boundaries in a TCP stream that can split or combine data across segments. | [T] §§3.1.2–3.1.3 |
| TCP-07 | Unit ID routes requests behind a gateway sharing an IP, typically to an RTU slave address; server returns the requested identifier. It is not an IP address. Direct TCP server usually does not need a serial destination ID; the guide uses 0xFF in that case, but honor device configuration. | [T] §§3.1.3, 4.4.1.3 |
| TCP-08 | RTU's CRC-16 trailer is absent from conventional TCP ADU. Ethernet link FCS and TCP's transport checksum provide error detection; MBAP is identification/framing/routing metadata, not a CRC or replacement checksum. | [T] §§3.1.2–3.1.3; [R] §3.1 checksum |
| TCP-09 | A TCP-to-RTU gateway receives the TCP PDU, routes it by unit ID to the serial device, builds RTU framing including CRC, and maps the response back to TCP. Serial speed/address settings still matter downstream. | [T] §§3.1.2–3.1.3, 4.4.1.3; [S] §§2.2–2.5 |
| TCP-10 | If TCP requests to one gateway endpoint are blocked/misdirected, PLC data on a separate reachable endpoint may still arrive. This is a plausible controlled example, not a universal switch behavior; verify destination IP, TCP 502 reachability and serial/gateway status before concluding. Loss of data does not require zero on SCADA; application quality handling varies. | [T] §4.2 connections and §4.4 transaction handling; diagnostic inference explicitly marked |

**Sources (frozen editions):**
- [T]: Modbus Organization, *Modbus Messaging on TCP/IP Implementation Guide V1.0b*, 24 Oct 2006, https://www.modbus.org/docs/Modbus_Messaging_Implementation_Guide_V1_0b.pdf.
- [A]: Modbus Organization, *Modbus Application Protocol Specification V1.1b3*, 26 Apr 2012, https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf.
- [S]: Modbus Organization, *Modbus over Serial Line Specification and Implementation Guide V1.02*, 20 Dec 2006, https://www.modbus.org/file/secure/modbusoverserial.pdf.
- [R]: IETF RFC 9293, *Transmission Control Protocol (TCP)*, Aug 2022, https://www.rfc-editor.org/rfc/rfc9293.html#section-3.1 (transport checksum supplement).

Required topic concepts: port 502, MBAP fields and purpose, unit ID, client/server, gateway to RTU. No invented port or switch capability.
