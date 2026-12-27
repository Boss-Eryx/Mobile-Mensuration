// node arki-render.js page.html OUT T0 T1 REALDIR [ORBDIR ORBCOUNT] | node arki-render.js page.html PREFIX stills t,t,t REALDIR [ORBDIR ORBCOUNT]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const [,,page,out,a,b,real,orb,n=0]=process.argv,FPS=30,mime={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.png':'image/png','.webp':'image/webp','.json':'application/json'};
const srv=http.createServer((q,r)=>{const u=path.normalize(decodeURI(q.url.split('?')[0])),f=u.startsWith('/real/')?path.join(real,u.slice(6)):u.startsWith('/orb/')?path.join(orb,u.slice(5)):path.join(__dirname,u);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1',async()=>{
const br=await chromium.launch(),p=await br.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>{console.error(e);process.exit(1)});p.on('console',m=>m.type()=='error'&&console.error(m.text()));
await p.goto(`http://127.0.0.1:${srv.address().port}/${page}?orb=${n}`);await p.waitForFunction('window.ready',null,{timeout:60000});
const shot=async t=>Buffer.from(await p.evaluate(async t=>{await draw(t);return document.querySelector('canvas').toDataURL('image/jpeg',.96).slice(23)},t),'base64');
if(a=='stills'){for(const t of b.split(','))fs.writeFileSync(`${out}-${t}.jpg`,await shot(+t))}
else{const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-color_range','tv','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
const t0=Date.now(),n0=Math.round(a*FPS),n1=Math.round(b*FPS);for(let i=n0;i<n1;i++)if(!f.stdin.write(await shot(i/FPS)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.end();await new Promise(r=>f.on('close',r));console.log(n1-n0,'frames',((Date.now()-t0)/(n1-n0)).toFixed(0),'ms/frame')}
await br.close();srv.close()});
