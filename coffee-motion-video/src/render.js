const { chromium } = require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const FPS=30;
(async()=>{
  const W=+process.argv[2], N=+process.argv[3];
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
  await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);
  const total=await p.evaluate(()=>TOTAL);
  if(W===0) fs.writeFileSync('sfx.json',JSON.stringify(await p.evaluate(()=>SFX)));
  const nf=Math.ceil(total*FPS);const per=Math.ceil(nf/N);const f0=W*per,f1=Math.min(nf,f0+per);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',String(FPS),`seg_${W}.mp4`],{stdio:['pipe','inherit','inherit']});
  const t0=Date.now();
  for(let f=f0;f<f1;f++){await p.evaluate(t=>render(t),f/FPS);const buf=await p.screenshot({type:'jpeg',quality:94});
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
    if((f-f0)%300===0)console.log(`w${W} ${f-f0}/${f1-f0} ${((Date.now()-t0)/1000).toFixed(0)}s`);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(`w${W} done`);
})();
