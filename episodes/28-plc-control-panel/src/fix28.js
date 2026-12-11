// EP28 cosmetic fix: realistic body colours + hide fake text labels
window.EP28FIX=function(root,kind){const T=THREE;
 const pal={contactor:0xdedfdb,overload:0xd6d7d2,mpcb:0xd9dad6,ssr:0x3a3d40,relay:0x2b2f33,vfd:0x2d3134,switch:0x5f6b72,smps:0xc9ccce,isolator:0x40464b,spd:0xe2e2de,mcb:0xe6e6e2,transformer:0x7c8186,plc:0xd7d8d4,plate:0xd8642a,duct:0xbfc2c4,tb:0xa3a8ac,'plc-dvp':0xd7d8d4};
 root.updateMatrixWorld(true);
 const rb=new T.Box3().setFromObject(root),rs=rb.getSize(new T.Vector3()),R=Math.max(rs.x,rs.y,rs.z);
 root.traverse(o=>{if(!o.isMesh)return;
  let p=o,dev=null;while(p){if(pal[p.name]!==undefined){dev=p.name;break}if(/^duct_cover/.test(p.name)){dev='duct';break}p=p.parent}
  if(!dev && kind && pal[kind]!==undefined)dev=kind;
  if(!dev)return;
  let w=o;while(w){if(/^wire|^cable|^led|^screen|^keypad|^door/.test(w.name))return;w=w.parent}
  const mn=o.material&&o.material.name;
  const b=new T.Box3().setFromObject(o),s=b.getSize(new T.Vector3());const thin=Math.min(s.x,s.y,s.z)<R*0.004;
  if(thin&&(mn==='white'||mn==='slate')){o.visible=false;return}
  if(dev==='plate'&&(Math.max(s.x,s.y,s.z)<R*0.5||/brown|sky|red|blue|graywire|charcoal|yellow|white|metal|green/.test(mn)))return;
  if(dev==='plate'||dev==='duct'||mn==='charcoal'||mn==='slate'||mn==='housing'||mn==='cover'){o.material=o.material.clone();o.material.color.setHex(pal[dev]);}
 });};
