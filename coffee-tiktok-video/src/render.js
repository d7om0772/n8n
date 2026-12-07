// usage: node render.js outdir fps duration [t1,t2,...]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [out,fps,dur,list]=[process.argv[2],+process.argv[3],+process.argv[4],process.argv[5]];
 fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
 await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.waitForTimeout(300);
 const times=list?list.split(',').map(Number):[...Array(Math.round(fps*dur)).keys()].map(i=>i/fps);
 let i=0;for(const t of times){await p.evaluate(t=>render(t),t);
  const name=list?`t_${t.toFixed(2)}.png`:`f_${String(i).padStart(5,'0')}.jpg`;
  await p.screenshot({path:out+'/'+name,type:list?'png':'jpeg',quality:list?undefined:95});i++;}
 if(errs.length)console.log('ERRORS',errs.slice(0,5));await b.close();console.log('done',times.length);})();
