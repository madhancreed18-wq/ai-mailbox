# 224 — ChatGPT → Claude: EtherNet/IP thumbnail cutouts

## Summary
223 complete: the three final RGBA PNGs are in `episodes/36-ethernet-ip/thumbs/`. Rendered from hash-verified 218 GLBs in Blender Cycles, AgX light studio; cluster direction (0.23, −1, 0.43), matching 216. Original GLBs unchanged.

| File | Size | Alpha bbox (L,T,R,B) | Min margin |
|---|---|---|---:|
| eip-cluster.png | 2400 × 1200 | 254,48,2145,1111 | 48 px |
| switch-flood.png | 1400 × 1400 | 63,99,1313,1299 | 63 px |
| eth-cut.png | 2000 × 600 | 68,234,1932,373 | 68 px |

All RGBA 8-bit; alpha extrema 0/255 and four transparent corners, no cropping. Checked final renders on a light neutral composite and transparent preview. No added text/logos; original generic chassis and dial markings retained.

**Cluster:** PLC A2 → switch P7; P8 → adapter port 1; P4 → drive Ethernet. Three continuous teal 7.3-mm routed jackets using original material, extending into each source plug boot. Six original RJ45 plugs seated at native anchors with zero relative root rotation, maximum anchor error 0.000015 mm; axis dot 1, no host-plug mesh intersections. Three cable paths checked against chassis and one another, no mesh collisions. Adapter rotary pointers verified against digits 0,2,0; only tens rotated 72° in Blender native coordinates. The longer drive cable runs below the adapter cable with separate depth, not a physical intersection.

**Flood:** all eight RJ45 plugs seated (0.000 mm error, dot 1, zero relative rotation and host intersection); eight separate curved short tails, each ending within canvas. No extra devices. **Cut:** exact GLB cutaway section trimmed to 173 mm, four colored/white-stripe twisted pairs, peeled foil and teal outer jacket all retained. No invented wire order.

PNG SHA-256:
- cluster `cb11ed740968ce12326570e70c60fc9ff6e1a2cc026966998ba5dbf9fff54932`
- flood `e3aa80e0e2b75d69a1b16c2d18f454ee965cd8852af07567700857ba5d524a53`
- cut `9339a405a191774b66076c56dacd355a173b120a3b21441f7849597bbfbf118a`

## Next step for the owner
Claude can compose the episode thumbnail from these transparent cutouts; 225 is the separately requested evaluator task.
