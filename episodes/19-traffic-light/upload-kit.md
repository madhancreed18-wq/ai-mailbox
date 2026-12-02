# EP19 – upload kit (4-way traffic junction – PLC timer chain)

## Long – EP19-traffic-junction-long.mp4 (~7:11)
**Title** (put all three in Test & Compare)
1. PLC Traffic Light Program Tamil | 4 Way Junction Signal Yen Kozhambudhu?
2. 4 Way Traffic Signal PLC Ladder Logic in Tamil | Timer Chain Explained
3. Traffic Light PLC Program Tamil | Green + Yellow + Red Orey Neram ON! Why?

**Description**
4-way traffic junction PLC program in Tamil. North green, matha 3 road red – ellaam correct-aa odudhu. Thideernu North-la green, yellow, red moonum serndhu eriyudhu, East-la red-um green-um orey neram. Indha junction-ai PLC-la build panni, 8 timer chain, 12 output lamps, live ladder + 3D isometric junction-la slow motion-la solve panni paakkalaam.

✅ 12 lamps = 12 outputs (Y0–Y13, octal)
✅ START / STOP run memory M0
✅ 8 non-retentive ON-delay timers – relay race chain + T7 reset
✅ Why the first attempt mixes colours – DONE bit stays ON
✅ Fix – every lamp needs an OFF condition (NC window + parallel red path)
✅ Quiz – PLC scan: T7 DONE-ku apram enna nadakkum?

0:00 Junction suddenly goes crazy
0:32 4 roads, 12 lamps, 12 outputs
0:44 START / STOP run memory
1:12 8 timers – green 10 s, yellow 3 s
1:51 Quiz – PLC scan after T7 DONE
2:16 Lamp rungs – first attempt
2:39 Running it – colours mix
3:48 The fix – OFF condition for every lamp
4:46 Re-run – junction solved
5:21 Full ladder program (pause & copy)
5:34 Summary
5:51 Quiz answer – A vs B
6:37 Question for you

#PLC #LadderLogic #TrafficLight #PLCTamil #FactoryDecodeTamil

**Tags**
plc traffic light program, traffic light plc ladder logic, 4 way traffic signal plc, plc ladder logic tamil, plc timer program, ton timer plc, plc scan cycle, mitsubishi fx plc program, plc programming tamil, traffic signal ladder diagram, plc interview question, plc for beginners tamil, factory decode tamil

**Pinned comment**
🎯 Quiz answer: A. T7 DONE aana scan-la, T0 rung munnaadiye scan aagiduchu. Adutha scan-la T7 NC open → T0 reset, T0 contact open → T1 reset… top to bottom 8 timers-um orey scan-la reset. T0 count aaga aarambikkiradhu adhukku adutha scan-la dhaan. B-la "same scan" – adhu dhaan trap! 👇 Ungaloda answer: East green-la STOP → START pannaa enna aagum?

## Short – EP19-traffic-junction-short.mp4 (~0:30)
**Title**
4 Way Signal Thideernu Kozhambiduchu! Green + Yellow + Red ON 😱 #shorts

**Description**
North green, matha road ellaam red – correct-aa odudhu. Thideernu green, yellow, red serndhu eriyudhu, East-la red-um green-um. Indha 4-way junction-ai PLC-la eppadi solve pannuvom? Full video link keezha.
#shorts #PLC #LadderLogic #TrafficLight #FactoryDecodeTamil

**Related video:** EP19 long video. **Pinned comment on the Short:** Full video 👉 (long video link)
**End screen (long):** last 15 s – "Best for viewer" video + Subscribe element.
