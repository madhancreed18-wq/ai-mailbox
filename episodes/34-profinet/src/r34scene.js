/* Profinet episode renderer: light studio, ChatGPT 205 assets. Locations side by side in x. */
(function(){
const T=THREE,V=(x,y,z)=>new T.Vector3(x,y,z);let R,S,cam,KEY,W=1920,H=1080;
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
const L={line:[0,0,0],net:[40,0,0],inside:[80,0,0],chain:[120,0,0],tia:[200,0,0]};
const D={};
function env(r){const pm=new T.PMREMGenerator(r),es=new T.Scene();es.add(new T.Mesh(new T.SphereGeometry(20,32,16),new T.MeshBasicMaterial({side:T.BackSide,color:'#e8edf3'})));
 [[0,8,0,10,4],[6,3,4,4,3],[-6,4,2,4,3]].forEach(([x,y,z,w,h])=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:'#fff',side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);es.add(m)});return pm.fromScene(es,.03).texture}
const SM=(c,m,r)=>new T.MeshStandardMaterial({color:c,metalness:m||0,roughness:r==null?.6:r});
function wpos(o){const v=new T.Vector3();o.getWorldPosition(v);return v}
function by(o,n){return o.getObjectByName(n)}
function grab(k){const g=window.G34[k];if(!g)throw new Error('missing glb '+k);const c=g.clone(true);c.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true;if(q.material&&!Array.isArray(q.material))q.material=q.material.clone()}});return c}
function bb(o){return new T.Box3().setFromObject(o)}
function init(w,h){W=w;H=h;R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.0;R.outputColorSpace=T.SRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 S=new T.Scene();S.background=new T.Color('#e6ebf1');S.environment=env(R);S.environmentIntensity=.85;S.fog=new T.Fog('#e6ebf1',6,16);
 S.add(new T.HemisphereLight('#ffffff','#b8c2cf',.75));KEY=new T.DirectionalLight('#fffaf2',1.9);KEY.castShadow=true;KEY.shadow.mapSize.set(2048,2048);KEY.shadow.bias=-.0003;KEY.shadow.normalBias=.01;S.add(KEY);S.add(KEY.target);
 const fill=new T.DirectionalLight('#dfe9ff',.45);fill.position.set(-3,2,-2);S.add(fill);
 const fl=new T.Mesh(new T.PlaneGeometry(400,40),SM('#eef1f5',0,.85));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
 cam=new T.PerspectiveCamera(32,W/H,.005,80);
 if(window.B34)B34.build({T,S,R,D,L,V,SM,grab,by,bb,wpos,get cam(){return cam},get KEY(){return KEY}});
 return Object.keys(D)}
function probe(q){S.updateMatrixWorld(true);const out=[];const f=(o,pre)=>{const b=bb(o);out.push(pre+' min '+b.min.toArray().map(v=>v.toFixed(3))+' max '+b.max.toArray().map(v=>v.toFixed(3)))};
 Object.entries(D).forEach(([k,o])=>{if(o&&o.isObject3D)f(o,k)});(q||'').split(',').filter(Boolean).forEach(s=>{const [k,n]=s.split(':');const o=D[k]&&by(D[k],n);if(o){const p=wpos(o);out.push(s+' pos '+p.toArray().map(v=>v.toFixed(4))+' | ');f(o,'   '+s)}else out.push(s+' MISSING')});return out.join('\n')}
window.R34I={get S(){return S},get cam(){return cam},get R(){return R},get KEY(){return KEY},D,L,V,SM,grab,by,bb,wpos,ease,T};
window.R34={init,probe,setSeg:s=>window.B34.setSeg(s),frame:(t,pre)=>window.B34.frame(t,pre)};
})();
