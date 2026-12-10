f='/home/claude/madhancreed18-wq/ai-mailbox/app/inkstroke-whiteboard-animator.html'
D='/home/claude/madhancreed18-wq/ai-mailbox/episodes/27-schneider-omron-plc/src/'
h=open(f,encoding='utf-8').read()
code=''.join(open(D+n).read() for n in ['consts.js','stage.js','build.js'])
if '/*EP27C*/' in h:
  a=h.index('/*EP27C*/');b=h.index('/*EP27BUILDE*/')+len('/*EP27BUILDE*/\n');h=h[:a]+code+h[b:]
else:
  m='async function buildEp23Assets(){';h=h.replace(m,code+m,1)
if 'ep27assets.js' not in h:
  h=h.replace('<script src="ep26assets.js"></script>','<script src="ep26assets.js"></script>\n<script src="ep27assets.js"></script>',1)
t25=" ep26:{name:'EP26 – Allen-Bradley overview',desc:'PLC brand series part 4',style:'white',scenes:[]},"
if "ep27:{name" not in h:
  assert t25 in h
  h=h.replace(t25,t25+"\n ep27:{name:'EP27 – Schneider + Omron overview',desc:'PLC brand series part 5',style:'white',scenes:[]},",1)
d25="  if(key==='ep26')return buildEp26();"
if "key==='ep27'" not in h:
  assert d25 in h
  h=h.replace(d25,d25+"\n  if(key==='ep27')return buildEp27();",1)
open(f,'w',encoding='utf-8').write(h);print('ok',h.count('/*EP27C*/'),h.count('ep27assets.js'),h.count("key==='ep26'"))
