# packs EP29 ChatGPT GLBs into app/ep29assets.js (window.EP29GLB = {name: base64})
import base64,json,os
A=os.path.join(os.path.dirname(__file__),'..','assets-chatgpt');out={}
for f in ['contactor-ol','pb-start','pb-stop','lamp-run','plc29']:
    out[f]=base64.b64encode(open(os.path.join(A,f+'.glb'),'rb').read()).decode()
p=os.path.join(os.path.dirname(__file__),'..','..','..','app','ep29assets.js')
open(p,'w').write('/* EP29 ChatGPT GLBs (request 158/159) */\nwindow.EP29GLB='+json.dumps(out)+';\n');print(p,os.path.getsize(p))
