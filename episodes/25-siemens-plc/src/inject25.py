f='/home/claude/madhancreed18-wq/ai-mailbox/app/inkstroke-whiteboard-animator.html'
D='/home/claude/madhancreed18-wq/ai-mailbox/episodes/25-siemens-plc/src/'
h=open(f,encoding='utf-8').read()
code=''.join(open(D+n).read() for n in ['consts.js','stage.js','build.js'])
if '/*EP25C*/' in h:
  a=h.index('/*EP25C*/');b=h.index('/*EP25BUILDE*/')+len('/*EP25BUILDE*/\n');h=h[:a]+code+h[b:]
else:
  m='async function buildEp23Assets(){';h=h.replace(m,code+m,1)
if 'ep25assets.js' not in h: h=h.replace('<script src="ep23bodies.js"></script>','<script src="ep23bodies.js"></script>\n<script src="ep25assets.js"></script>',1)
if "ep25:{name" not in h:
  h=h.replace(" ep24:{name:'EP24 – Mitsubishi overview',desc:'PLC brand series part 2',style:'white',scenes:[]},"," ep24:{name:'EP24 – Mitsubishi overview',desc:'PLC brand series part 2',style:'white',scenes:[]},\n ep25:{name:'EP25 – Siemens overview',desc:'PLC brand series part 3',style:'white',scenes:[]},",1)
  h=h.replace("  if(key==='ep24')return buildEp24();","  if(key==='ep24')return buildEp24();\n  if(key==='ep25')return buildEp25();",1)
open(f,'w',encoding='utf-8').write(h);print('ok',h.count('ep25'))
