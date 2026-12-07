const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);
  const ts=process.argv.slice(2).map(Number);
  for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:`prev/f_${t}.jpg`,type:'jpeg',quality:80});}
  console.log('errors:',errs.slice(0,5));await b.close();
})();
