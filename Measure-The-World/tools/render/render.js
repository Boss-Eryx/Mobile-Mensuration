// node render.js page.html out.mp4 endSeconds scale [stillTimes or -] [startSeconds]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const [,,page,out,sec,scale,stills,from='0']=process.argv,FPS=30;
const mime={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(decodeURI(q.url.split('?')[0])));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0,'127.0.0.1',async()=>{
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:+scale});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.goto(`http://127.0.0.1:${srv.address().port}/${page}`);await p.waitForFunction('window.ready');
if(stills&&stills!='-'){for(const t of stills.split(',')){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:`${out}-${t}.png`})}}
else{const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
const t0=Date.now(),n0=Math.round(from*FPS),n=Math.round(sec*FPS);for(let i=n0;i<n;i++){await p.evaluate(t=>draw(t),i/FPS);if(!f.stdin.write(await p.screenshot({type:'jpeg',quality:95})))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));console.log(n,'frames',((Date.now()-t0)/(n-n0)).toFixed(0),'ms/frame')}
await b.close();srv.close()});
