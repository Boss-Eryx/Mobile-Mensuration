// node thumb-a01.js REALDIR OUT.jpg : half drawing, half finished room
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const [,,real,out]=process.argv,mime={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.png':'image/png','.json':'application/json'};
const srv=http.createServer((q,r)=>{const u=path.normalize(decodeURI(q.url.split('?')[0])),f=u.startsWith('/real/')?path.join(real,u.slice(6)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1',async()=>{
const b=await chromium.launch(),p=await b.newPage({viewport:{width:720,height:1280}});await p.goto(`http://127.0.0.1:${srv.address().port}/a01.html?orb=0`);await p.waitForFunction('window.ready');
const d=await p.evaluate(async()=>{await draw(2.55);const cv=document.querySelector('canvas'),x=cv.getContext('2d'),s=cv.width/720,im=new Image();im.src='/real/done8.png';await im.decode();x.fillStyle='#06080A';x.setTransform(s,0,0,s,0,0);x.fillRect(50,916,620,60);x.setTransform(s,0,0,s,0,0);
const bg='#06080A';for(const[a,c,y,h]of[[1,0,0,245],[0,1,880,400]]){const g=x.createLinearGradient(0,y,0,y+h);g.addColorStop(a?.88:0,a?bg:'rgba(6,8,10,0)');g.addColorStop(a?1:.1,a?'rgba(6,8,10,0)':bg);x.fillStyle=g;x.fillRect(0,y,720,h)}
x.save();x.beginPath();x.moveTo(395,230);x.lineTo(720,230);x.lineTo(720,930);x.lineTo(305,930);x.closePath();x.clip();x.fillStyle=bg;x.drawImage(im,0,0,720,1280);x.restore();
x.strokeStyle='#FFC82E';x.lineWidth=6;x.shadowColor='#FFC82E';x.shadowBlur=26*s;x.beginPath();x.moveTo(393,250);x.lineTo(307,905);x.stroke();x.shadowBlur=0;
const T=(t,X,Y,z,c,f='700 '+z+'px K',al='left')=>{x.font=f;x.fillStyle=c;x.textAlign=al;x.textBaseline='alphabetic';x.fillText(t,X,Y)};
T('Ilang tiles',60,142,104,'#fff');T('ang kailangan?',60,226,78,'#FFC82E');T('4 × 3 m',60,1010,96,'#4BE08A');T('na kuwarto',60,1078,58,'#fff');T('ARKI-BOY',660,1078,44,'#FFC82E',undefined,'right');return cv.toDataURL('image/jpeg',.93).slice(23)});
fs.writeFileSync(out,Buffer.from(d,'base64'));await b.close();srv.close()});
