const fs=require('fs');const d=__dirname;
let h=fs.readFileSync(d+'/template.html','utf8');
h=h.replace('__FONTS__',fs.readFileSync(d+'/fonts.css','utf8')).replace('__MAP__',fs.readFileSync(d+'/map.json','utf8'));
const logo=fs.readFileSync(d+'/logo.svg','utf8');h=h.split('__LOGO__').join(logo);
fs.writeFileSync(d+'/index.html',h);console.log('built',h.length);
