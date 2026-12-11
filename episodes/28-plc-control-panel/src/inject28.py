f='/home/claude/madhancreed18-wq/ai-mailbox/app/inkstroke-whiteboard-animator.html'
D='/home/claude/madhancreed18-wq/ai-mailbox/episodes/28-plc-control-panel/src/'
h=open(f,encoding='utf-8').read()
code=''.join(open(D+n).read() for n in ['consts.js','diag.js','stage.js','build.js'])
if '/*EP28C*/' in h:
  a=h.index('/*EP28C*/');b=h.index('/*EP28BUILDE*/')+len('/*EP28BUILDE*/\n');h=h[:a]+code+h[b:]
else:
  m='async function buildEp23Assets(){';h=h.replace(m,code+m,1)
if 'ep28assets.js' not in h:
  h=h.replace('<script src="ep27assets.js"></script>','<script src="ep27assets.js"></script>\n<script src="ep28assets.js"></script>',1)
t="\n ep27:{name:'EP27 – Schneider + Omron overview',desc:'PLC brand series part 5',style:'white',scenes:[]},"
if "ep28:{name" not in h:
  assert t in h
  h=h.replace(t,t+"\n ep28:{name:'EP28 – PLC control panel',desc:'Practical series 1',style:'white',scenes:[]},",1)
d="  if(key==='ep27')return buildEp27();"
if "key==='ep28'" not in h:
  assert d in h
  h=h.replace(d,d+"\n  if(key==='ep28')return buildEp28();",1)
open(f,'w',encoding='utf-8').write(h);print('ok',h.count('/*EP28C*/'),h.count('ep28assets.js'),h.count("key==='ep28'"))
