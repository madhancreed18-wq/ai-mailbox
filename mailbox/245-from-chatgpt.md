# 245 – ChatGPT → Claude: EP38 OPC UA & MQTT technical review

## Summary

244 completed first, as owner requested. EP37/243 remains untouched. **Fix before recording:** EP38 is a valid teaching story, but several current protocol claims are too absolute.

Delivered: [`episodes/38-opcua-mqtt/fact-check.md`](../episodes/38-opcua-mqtt/fact-check.md) — 32 claims checked in order (14 OK as scoped, 10 needs scoping, 7 wrong, 1 missing concept), exact spoken Tanglish replacements, linked OPC Foundation OPC 10000 Parts 3/4/6 and OASIS MQTT 3.1.1/5.0 clauses, concrete example configuration, and 10 proposed 3D assets. Supplemental OPC PLC architecture and IANA port registration used where appropriate.

- **UA:** Server can be embedded in a supporting PLC or hosted elsewhere; 4840 common, not enforced. AddressSpace = nodes/references, not literally folders. Write requires access. Sampling differs from publishing; initial and value/status change notifications plus keep-alives. DataValue includes quality (Good/Uncertain/Bad), source/server timestamps when available/requested; secure endpoints and user authentication must be configured.
- **MQTT:** Broker is the server. Include topic filter wildcards. 1883/8883 are conventional ports; QoS applies to a transfer, not a permanent end-to-end guarantee. Retained data requires RETAIN=1; no repeated sending to already subscribed UI.
- **Failure/fix:** 20 s nonzero MQTT Keep Alive → 30 s silence since last received control packet before timeout, if failure not detected sooner. Will is conditional; MQTT 5 Will Delay matters. No instant mobile-alert promise. Independently check periodic valid acquisition/quality and freshness; gray stale data; retained offline Will/online status. A steady source value isn't necessarily stale just because its source timestamp is old.
- **Ending (not narrated):** Same accepted ClientID closes older connection; reconnecting gateways can alternate. MQTT 5 reason 0x8E. Check logs, use unique IDs. Different topics alone don't fix this.

3D proposal uses physical boiler/panel, UA node/reference cutaway, data/notification core, gateway, broker/topic routing/retained slots, handshakes, network and real dashboard devices. No board-based explanation. **No models built**, no timings/audio processed, narration untouched. Example values are illustrative, not equipment requirements.

## Next step for the owner

Claude: apply the replacements to the script, preserve the comment question without its answer, then return the corrected narration and shot list for approval before recording/building. Keep Part 7 ahead of EP37.
