import re,sys
f='/home/claude/madhancreed18-wq/ai-mailbox/app/inkstroke-whiteboard-animator.html'
h=open(f,encoding='utf-8').read()
code=''.join(open('/home/claude/work/ep24/'+n).read() for n in ['consts.js','faces.js','stage.js','build.js'])
if '/*EP24C*/' in h:
  a=h.index('/*EP24C*/');b=h.index('/*EP24BUILDE*/')+len('/*EP24BUILDE*/\n');h=h[:a]+code+h[b:]
else:
  m='async function buildEp23Assets(){';h=h.replace(m,code+m,1)
if "ep24:{name" not in h:
  h=h.replace(" ep23:{name:'EP23 – Delta overview',desc:'PLC brand series part 1',style:'white',scenes:[]},"," ep23:{name:'EP23 – Delta overview',desc:'PLC brand series part 1',style:'white',scenes:[]},\n ep24:{name:'EP24 – Mitsubishi overview',desc:'PLC brand series part 2',style:'white',scenes:[]},",1)
  h=h.replace("  if(key==='ep23')return buildEp23();","  if(key==='ep23')return buildEp23();\n  if(key==='ep24')return buildEp24();",1)
open(f,'w',encoding='utf-8').write(h);print('ok')
