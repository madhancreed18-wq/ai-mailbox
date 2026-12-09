f='/home/claude/madhancreed18-wq/ai-mailbox/app/inkstroke-whiteboard-animator.html'
D='/home/claude/madhancreed18-wq/ai-mailbox/episodes/26-allen-bradley-plc/src/'
h=open(f,encoding='utf-8').read()
code=''.join(open(D+n).read() for n in ['consts.js','stage.js','build.js'])
if '/*EP26C*/' in h:
  a=h.index('/*EP26C*/');b=h.index('/*EP26BUILDE*/')+len('/*EP26BUILDE*/\n');h=h[:a]+code+h[b:]
else:
  m='async function buildEp23Assets(){';h=h.replace(m,code+m,1)
if 'ep26assets.js' not in h:
  h=h.replace('<script src="ep25assets.js"></script>','<script src="ep25assets.js"></script>\n<script src="ep26assets.js"></script>',1)
t25=" ep25:{name:'EP25 – Siemens overview',desc:'PLC brand series part 3',style:'white',scenes:[]},"
if "ep26:{name" not in h:
  assert t25 in h
  h=h.replace(t25,t25+"\n ep26:{name:'EP26 – Allen-Bradley overview',desc:'PLC brand series part 4',style:'white',scenes:[]},",1)
d25="  if(key==='ep25')return buildEp25();"
if "key==='ep26'" not in h:
  assert d25 in h
  h=h.replace(d25,d25+"\n  if(key==='ep26')return buildEp26();",1)
open(f,'w',encoding='utf-8').write(h);print('ok',h.count('/*EP26C*/'),h.count('ep26assets.js'),h.count("key==='ep26'"))
