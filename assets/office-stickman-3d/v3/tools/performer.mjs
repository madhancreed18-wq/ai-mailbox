import * as THREE from "three";
const V=THREE.Vector3,Q=THREE.Quaternion;
export function performer(scene, manifest){
 const get=n=>scene.getObjectByName(n);
 const loc=n=>get(n).getWorldPosition(new V());
 function props(names=[]){for(const n of manifest.props)get(n).visible=names.includes(n)}
 props();
 function aim(bone,oldDirection,newDirection,weight){
  const q=bone.getWorldQuaternion(new Q()),p=bone.parent.getWorldQuaternion(new Q());
  const next=new Q().setFromUnitVectors(oldDirection.normalize(),newDirection.normalize()).multiply(q).premultiply(p.invert());
  bone.quaternion.slerp(next,weight);bone.updateWorldMatrix(true,true)
 }
 // Call after mixer.update. Pass a world-space tip or wrist goal.
 function reach(side,goal=loc('ik_hand_'+side),weight=1,tip=true){
  const key=n=>n+'_'+side,arm=get(key('upperarm')),fore=get(key('forearm')),hand=get(key('hand'));
  const wrist=hand.getWorldQuaternion(new Q()),start=loc(key('upperarm')),mid=loc(key('forearm')),end=loc(key('hand'));
  const w=goal.clone();if(tip)w.sub(loc(key('tip_index')).sub(end));
  const a=mid.distanceTo(start),b=end.distanceTo(mid),dir=w.clone().sub(start),dist=dir.length();
  if(dist<1e-8)return {reachable:false};
  dir.normalize();
  const length=THREE.MathUtils.clamp(dist,Math.abs(a-b)+1e-6,a+b-1e-6),ax=(a*a-b*b+length*length)/(2*length);
  const pole=loc(key('pole')).sub(start).projectOnPlane(dir);
  if(pole.lengthSq()<1e-10)pole.set(0,-1,0).projectOnPlane(dir);
  const elbow=dir.clone().multiplyScalar(ax).addScaledVector(pole.normalize(),Math.sqrt(Math.max(0,a*a-ax*ax)));
  aim(arm,mid.sub(start),elbow,weight);
  const at=loc(key('forearm'));
  aim(fore,loc(key('hand')).sub(at),start.clone().addScaledVector(dir,length).sub(at),weight);
  hand.quaternion.slerp(fore.getWorldQuaternion(new Q()).invert().multiply(wrist),weight);
  hand.updateWorldMatrix(true,true);
  return {reachable:Math.abs(length-dist)<1e-5,error:goal.distanceTo(loc(key(tip?'tip_index':'hand')))}
 }
 function lookAt(target=loc('look_at'),weight=.6){
  const h=get('head'),d=target.clone().sub(loc('head')).normalize();
  aim(h,new V(0,0,1).applyQuaternion(h.getWorldQuaternion(new Q())),d,weight);
  const local=h.worldToLocal(target.clone());
  for(const k of ['L','R'])get('pupil_'+k).position.set(.004*Math.tanh(local.x*3),.003*Math.tanh(local.y*3),.004)
 }
 function speak(sheet,time,beats=true){
  const row=sheet.frames[Math.floor(time*sheet.fps)]||[1,0,0,0,0,0,0,0,0,0];
  for(const name of ['mouth','teeth','tongue']){
   const m=get(name);m.morphTargetInfluences.fill(0);
   for(let i=0;i<8;i++)m.morphTargetInfluences[m.morphTargetDictionary[sheet.columns[i]]]=row[i];
   m.position.y=-.002*(row[2]+row[4]+row[6]*.6)
  }
  if(beats){
   get('head').rotateX(.045*row[8]);
   for(const s of ['L','R']){
    const m=get('brow_'+s);m.morphTargetInfluences[m.morphTargetDictionary.up]=Math.min(1,.35*row[8]+row[9]);
    get('hand_'+s).rotateZ((s==='L'?1:-1)*row[8]*.075)
   }
  }
 }
 return {props,reach,lookAt,speak}
}
