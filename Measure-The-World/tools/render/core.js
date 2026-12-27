// Shared look for Anong Sukat explainers: stage, labels, props, titles, captions, end card.
import * as T from 'three';
document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:B;src:url(node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2)}
@font-face{font-family:A;src:url(node_modules/@fontsource/archivo/files/archivo-latin-600-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:720px;height:1280px;overflow:hidden;position:relative;color:#17211C}
canvas,.x,.l{position:absolute}canvas{left:0;top:-35px}
.l{font:30px/1.1 B;color:#D8321F;white-space:nowrap;background:#fff;padding:6px 12px;border-radius:8px;text-align:center}
#h{left:0;width:720px;top:105px;text-align:center;font:70px/1 B;letter-spacing:-.03em}
#c{text-wrap:balance;left:60px;width:600px;top:985px;text-align:center;font:40px/1.22 A}
#n{left:0;width:720px;top:187px;text-align:center;font:28px A}
#end{inset:0;background:#FFC91F;color:#17211C;font-family:B}#end div{position:absolute;width:720px;text-align:center}</style>`);
document.body.innerHTML=`<div id=h class=x></div><div id=n class=x></div><div id=c class=x></div>
<div id=end class=x><div id=e0 style="top:330px;font-size:142px;line-height:.92;letter-spacing:-.035em">Anong<br>Sukat</div><svg class=x style="left:0;top:640px" width=720 height=110 id=tape></svg><div id=e1 style="top:810px;font-size:50px">EXPLORE.</div><div id=e2 style="top:872px;font-size:50px">DISCOVER.</div><div id=e3 style="top:934px;font-size:50px;color:#D8321F">BE AMAZED!</div></div>`;
const $=i=>document.getElementById(i);
export const PI=Math.PI,V=(...a)=>new T.Vector3(...a),BL=0x2aa3f0,RED=0xD8321F,INK=0x3a4742,YEL=0xFFC91F,BRASS=0xe0a030;
export const r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setPixelRatio(devicePixelRatio);r.setSize(720,1280);r.shadowMap.enabled=true;document.body.prepend(r.domElement);
export const s=new T.Scene(),cam=new T.PerspectiveCamera(32,720/1280,.1,200);
s.add(new T.HemisphereLight(0xffffff,0xffe9b0,2.2));const d=new T.DirectionalLight(0xffffff,2.4);d.position.set(4,10,6);d.castShadow=true;d.shadow.mapSize.set(2048,2048);d.shadow.radius=5;Object.assign(d.shadow.camera,{left:-7,bottom:-7,right:7,top:7});s.add(d);
export const M=(c,o=1)=>new T.MeshStandardMaterial({color:c,roughness:.4,transparent:o<1,opacity:o,depthWrite:o>.9});
export const me=(geo,m,p=[0,0,0],par)=>{const x=new T.Mesh(geo,m.isMaterial?m:M(m));x.position.set(...p);x.castShadow=x.material.opacity>.9;x.receiveShadow=true;par&&par.add(x);return x};
export const bx=(w,h,z)=>new T.BoxGeometry(w,h,z),cy=(a,b,h,n=64)=>new T.CylinderGeometry(a,b,h,n),sp=a=>new T.SphereGeometry(a,48,32),cap=(a,h)=>new T.CapsuleGeometry(a,h,8,24);
export const cl=x=>Math.min(1,Math.max(0,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},bk=x=>{x=cl(x);return Math.max(.001,1+2.7*(x-1)**3+1.7*(x-1)**2)},mix=(a,b,k)=>a+(b-a)*k;
export const G=par=>{const g=new T.Group();(par||s).add(g);return g};
const table=me(cy(1,1,.16),0xffffff,[0,-.09,0],s);table.castShadow=false;
const NP=14,pool=[...Array(NP)].map(()=>{const e=document.createElement('div');e.className='l';document.body.insertBefore(e,$('end'));return e});let pi=0;
export const lab=(txt,p,k=1,size=30)=>{if(k<=0)return;const e=pool[pi++],q=p.clone().project(cam);e.style.display='';e.style.fontSize=size+'px';e.innerHTML=txt;e.style.left=(q.x+1)*360+'px';e.style.top=(1-q.y)*640-35+'px';e.style.transform=`translate(-50%,-50%) scale(${bk(k)})`};
export const view=(az,R,h,ly,lx=0)=>{cam.position.set(lx+Math.sin(az)*R,h,Math.cos(az)*R);cam.lookAt(lx,ly,0);cam.updateMatrixWorld()};
// bar from a to b, grown by k; optional arrow head
export const bar=(par,a,b,c=RED,w=.035,head=0)=>{const A=V(...a),v=V(...b).sub(A),L=v.length(),g=G(par),mt=new T.MeshBasicMaterial({color:c}),m=new T.Mesh(cy(w,w,1,16),mt);g.add(m);let h;if(head){h=new T.Mesh(new T.ConeGeometry(head,head*2,32),mt);g.add(h)}g.position.copy(A);g.quaternion.setFromUnitVectors(V(0,1,0),v.clone().normalize());
 g.grow=k=>{k=cl(k);g.visible=k>.01;const l=Math.max(.001,L*k-(head?head*2:0));m.scale.y=l;m.position.y=l/2;if(h)h.position.y=l+head};g.grow(1);return g};
// plain faceless figure, total height 1 (scale it), facing +z
export const person=(par,shirt=RED,skin=0xc98b5b)=>{const g=G(par),S=M(skin),K=M(shirt),P=M(INK);for(const x of[-.052,.052]){me(cap(.043,.37),P,[x,.255,0],g);me(cap(.03,.27),S,[x*2.75,.6,0],g).rotation.z=x>0?.1:-.1;me(sp(.045),K,[x*2.45,.775,0],g);const f=me(cap(.03,.06),S,[x,.03,.03],g);f.rotation.x=PI/2}
 me(cap(.105,.17),K,[0,.655,0],g).scale.z=.7;me(cy(.035,.035,.08),S,[0,.84,0],g);me(sp(.075),S,[0,.925,0],g);return g};
// flat strip with printed scale, bottom at y=0. o:{len,u(world per unit),w,px,sub,num,side,bg}
export const strip=(par,o)=>{const c=document.createElement('canvas');c.height=Math.round(o.len*o.px);c.width=Math.round(o.w/o.u*o.px);const x=c.getContext('2d'),W=c.width,H=c.height,F=o.font;x.fillStyle=o.bg||'#fff';x.fillRect(0,0,W,H);x.fillStyle='#17211C';const n=Math.round(o.len*o.sub+1e-6);
 for(let i=0;i<=n;i++){const big=i%(o.sub*o.every)==0,mid=i%(o.sub*o.every/2)==0,l=W*(big?.42:mid?.3:.18),th=H*.0009*(big?2:1)+1.5,y=H-i*o.px/o.sub;x.fillStyle='#17211C';x.fillRect(o.side>0?W-l:0,y-th/2,l,th);if(big&&i&&i/o.sub<o.len-.01){x.fillStyle='#D8321F';x.font=F+'px B';x.textAlign='center';x.textBaseline='middle';x.fillText(+(i/o.sub).toFixed(3),o.side>0?W*.29:W*.71,y)}}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const h=o.len*o.u,g=G(par);const m=new T.Mesh(new T.PlaneGeometry(o.w,h),new T.MeshBasicMaterial({map:t}));m.position.set(0,h/2,.041);g.add(m);me(bx(o.w,h,.08),0xffffff,[0,h/2,0],g);return g};
// balance: tilt(k): + left heavy
export const balance=par=>{const g=G(par),tm=M(INK);me(cy(.9,1.1,.25),tm,[0,.12,0],g);me(cy(.1,.14,3.2),tm,[0,1.7,0],g);me(sp(.2),RED,[0,3.35,0],g);const beam=me(bx(4,.14,.2),tm,[0,3.35,0],g);
 const pan=()=>{const p=G(g);me(cy(1,.9,.1),0xffffff,[0,-2.25,0],p);for(let i=0;i<3;i++){const a=i*2*PI/3+.5,e=V(Math.cos(a)*.95,-2.2,Math.sin(a)*.95),m=me(cy(.018,.018,e.length()),tm,[e.x/2,e.y/2,e.z/2],p);m.quaternion.setFromUnitVectors(V(0,1,0),e.clone().normalize())}return p};g.L=pan();g.R=pan();
 g.tilt=a=>{beam.rotation.z=a;g.L.position.set(-1.9*Math.cos(a),3.35-1.9*Math.sin(a),0);g.R.position.set(1.9*Math.cos(a),3.35+1.9*Math.sin(a),0)};return g};
export const weight=(par,k=1,c=BRASS)=>{const g=G(par);me(cy(.5,.55,.85),c,[0,.425,0],g);me(cy(.13,.13,.2),c,[0,.93,0],g);me(sp(.22),c,[0,1.13,0],g);g.scale.setScalar(k);return g};
export const clock=par=>{const g=G(par);const rim=me(cy(2.2,2.2,.35),RED,[0,0,0],g);rim.rotation.x=PI/2;me(cy(2,2,.38),0xffffff,[0,0,0],g).rotation.x=PI/2;g.ticks=[];for(let i=0;i<60;i++){const a=i*PI/30,b=i%5==0,t=me(bx(b?.09:.045,b?.32:.17,.04),b?0x17211C:0x5c6a64,[Math.sin(a)*(b?1.7:1.78),Math.cos(a)*(b?1.7:1.78),.21],g);t.rotation.z=-a;g.ticks.push(t)}
 const hand=(l,w,c,z)=>{const h=G(g);me(bx(w,l,.04),c,[0,l/2-.15,z],h);return h};g.hr=hand(1.1,.13,0x17211C,.24);g.mn=hand(1.55,.09,0x17211C,.29);g.sc=hand(1.75,.045,RED,.34);me(cy(.12,.12,.12),RED,[0,0,.36],g).rotation.x=PI/2;g.set=x=>{g.sc.rotation.z=-x*PI/30};g.hr.rotation.z=-PI/3;g.mn.rotation.z=-PI/3*5;return g};
export const stars=(par,n=140)=>{const p=[];let q=7;const R=()=>(q=q*16807%2147483647)/2147483647;for(let i=0;i<n;i++)p.push((R()-.5)*22,(R()-.5)*30,-14);const b=new T.BufferGeometry();b.setAttribute('position',new T.Float32BufferAttribute(p,3));const m=new T.Points(b,new T.PointsMaterial({color:0xffffff,size:.09}));par.add(m);return m};
// line between two moving points, drawn on top
export const seg=(par,c=RED,w=.035)=>{const m=new T.Mesh(cy(w,w,1,12),new T.MeshBasicMaterial({color:c,depthTest:false,transparent:true}));m.renderOrder=9;par.add(m);m.set=(a,b,k=1)=>{k=cl(k);const A=V(...a),v=V(...b).sub(A).multiplyScalar(k),L=v.length();m.visible=L>.01;if(L>.01){m.scale.y=L;m.position.copy(A).addScaledVector(v,.5);m.quaternion.setFromUnitVectors(V(0,1,0),v.normalize())}};m.set([0,0,0],[0,0,0]);return m};
export const redwood=(par,h)=>{const g=G(par);me(cy(h*.008,h*.032,h*.98,24),0x9a5a3a,[0,h*.49,0],g);for(let i=0;i<13;i++){const q=i/12;me(new T.ConeGeometry(h*mix(.115,.035,q),h*.13,20),i%2?0x2f7d4a:0x276b40,[0,h*mix(.36,.935,q),0],g)}return g};
export const leafy=(par,h,c=0x3a9a52)=>{const g=G(par);me(cy(h*.035,h*.05,h*.55,20),0x8a5a34,[0,h*.27,0],g);for(const[x,y,z,a]of[[0,.8,0,.2],[-.13,.66,.05,.17],[.13,.66,.02,.17],[0,.62,-.1,.17],[.02,.64,.13,.15]])me(sp(h*a),c,[x*h,y*h,z*h],g);return g};
export const mountain=(par,h,rad,cs,seed=3)=>{const N=14,H=10,geo=new T.ConeGeometry(rad,h,N,H).toNonIndexed(),p=geo.attributes.position,col=[],w=(x,y,z)=>Math.sin(x*3.1/rad+seed)*Math.cos(z*2.7/rad+seed*2)+.6*Math.sin((x+z)*6/rad+y*5/h+seed);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=y>h/2-1e-4||y<-h/2+1e-4?0:.13;const f=1+k*w(x,y,z);p.setX(i,x*f);p.setZ(i,z*f)}for(let i=0;i<p.count;i+=3){const y=(p.getY(i)+p.getY(i+1)+p.getY(i+2))/3/h+.5+.05*w(p.getX(i),0,p.getZ(i));const c=new T.Color(cs.filter(q=>q[0]<=Math.max(0,y)).pop()[1]);for(let j=0;j<3;j++)col.push(c.r,c.g,c.b)}geo.setAttribute('color',new T.Float32BufferAttribute(col,3));geo.computeVertexNormals();return me(geo,new T.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.8}),[0,h/2,0],par)};
export const EVC=[[0,0x6d7a88],[.3,0x8795a3],[.6,0xf4f8fb]];
// whale, length 1 along +y (nose up), back facing +z
export const whale=par=>{const g=G(par),c=0x3f78a8,pr=[[-.5,.006],[-.42,.016],[-.3,.03],[-.12,.055],[.08,.07],[.24,.07],[.36,.058],[.45,.036],[.49,.016],[.5,0]].map(([y,a])=>new T.Vector2(a,y)),b=me(new T.LatheGeometry(new T.SplineCurve(pr).getPoints(60).map(v=>new T.Vector2(Math.max(0,v.x),v.y)),40),c,[0,0,0],g);b.scale.z=.9;const L=me(new T.LatheGeometry(new T.SplineCurve([new T.Vector2(.015,-.22),new T.Vector2(.05,-.06),...pr.slice(5)]).getPoints(40).map(v=>new T.Vector2(Math.max(0,v.x),v.y)),40),0xc9dbe6,[0,0,-.006],g);L.scale.z=.9;for(const x of[-1,1]){const f=me(sp(.5),c,[x*.055,-.49,0],g);f.scale.set(.13,.05,.012);f.rotation.z=x*.35;const p=me(sp(.5),c,[x*.095,.17,-.02],g);p.scale.set(.13,.035,.012);p.rotation.z=x*.75;me(sp(.006),0x17211C,[x*.058,.33,-.005],g)}const d=me(new T.ConeGeometry(.012,.03,12),c,[0,-.26,.035],g);d.rotation.x=PI/2;return g};
export const rain=(par,n,w,h,c=0x4aa8e8)=>{const m=new T.InstancedMesh(cy(.014,.014,.3,6),new T.MeshBasicMaterial({color:c,transparent:true,opacity:.75}),n),o=new T.Object3D();m.frustumCulled=false;par.add(m);const R=i=>{const x=Math.sin(i*127.1+3)*43758.5;return x-Math.floor(x)};m.set=(t,k=1)=>{for(let i=0;i<n;i++){const y=h*(1-((R(i)+t*(.9+.3*R(i+500)))%1));o.position.set((R(i+99)-.5)*w,y,(R(i+300)-.5)*w);o.scale.setScalar(i<n*k?1:1e-4);o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.instanceMatrix.needsUpdate=true};m.set(0);return m};
export const at=(L,t)=>L.filter(x=>x[0]<=t).pop();
{let q='<rect width=720 height=110 fill="#fff"/><rect width=720 height=4 fill="#17211C"/>';for(let i=0;i<=80;i++){const m=i%10==0;q+=`<rect x=${i*9-1} width=${m?4:2} height=${m?60:i%5?26:42} fill="#17211C"/>`;if(m&&i<80)q+=`<text x=${i*9+8} y=94 font-family=B font-size=36 fill="#D8321F">${i/10}</text>`}$('tape').innerHTML=q}
export {T};
await document.fonts.load('20px B');await document.fonts.load('20px A');
// text: one string per narration cue; '|' splits a long cue. tag: times of the three tagline words
export async function start({ep,S,HD,NT=[[0,'']],text,tag}){const K=(await(await fetch('cues.json')).json())[ep],E=K.end,CP=[[0,'']];
 K.cues.slice(0,-1).forEach(([a,b,p],i)=>{let t=p;const q=text[i].split('|'),n=text[i].length;for(const x of q){CP.push([t,x]);t+=(b-a)*x.length/n}const nx=K.cues[i+1][2];if(nx-(p+b-a)>.8)CP.push([p+b-a+.4,''])});
 {const x=document.createElement('canvas').getContext('2d');x.font='70px B';for(const h of HD)h[2]=Math.min(70,70*620/Math.max(...h[1].split('<br>').map(q=>x.measureText(q).width)))}
 if(text.length!=K.cues.length-1)throw Error('caption count '+text.length);S.forEach((x,i)=>x.t=K.scenes[i]);
 window.draw=t=>{pi=0;const c=S.filter(x=>x.t<=t).pop();for(const x of S)x.g.visible=x===c;table.visible=!!c.tb;table.scale.set(c.tb||1,1,c.tb||1);document.body.style.background=c.bg;document.body.style.color=c.fg||'#17211C';if(t<E)c.u(t-c.t);for(let i=pi;i<NP;i++)pool[i].style.display='none';
  r.domElement.style.clipPath=c.clip?'inset(270px 0 0 0)':'';const H=at(HD,t);$('h').innerHTML=H[1];$('h').style.fontSize=H[2]+'px';$('h').style.transform=`scale(${.8+.2*bk((t-H[0])/.3+.001)})`;$('n').textContent=at(NT,t)[1];$('c').textContent=at(CP,t)[1];
  $('end').style.display=t>=E?'':'none';if(t>=E){$('e0').style.transform=`scale(${.7+.3*bk((t-E)/.35)})`;$('tape').style.clipPath=`inset(0 ${100-100*ez((t-E-.1)/.6)}% 0 0)`;tag.forEach((a,i)=>{const e=$('e'+(i+1));e.style.visibility=t>=a?'':'hidden';e.style.transform=`scale(${bk((t-a)/.25)})`})}
  r.render(s,cam)};draw(0);window.ready=1}
