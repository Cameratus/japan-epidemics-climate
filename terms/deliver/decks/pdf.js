const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [dir,out]=process.argv.slice(2);
const d=JSON.parse(fs.readFileSync(dir+'/deck.json'));const css=fs.readFileSync(dir+'/deck.css','utf8');
const body=d.order.map(id=>fs.readFileSync(`${dir}/slides/${id}.html`,'utf8')).join('\n');
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
await pg.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400..700&family=IBM+Plex+Sans:wght@400;600&family=Noto+Serif+JP:wght@400;600&display=swap" rel="stylesheet"><style>@page{size:1920px 1080px;margin:0}body{margin:0}section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;page-break-after:always;break-after:page}${css}</style></head><body>${body}</body></html>`,{waitUntil:'networkidle'});
await pg.waitForTimeout(800);
await pg.pdf({path:out,width:'1920px',height:'1080px',printBackground:true});
console.log(d.order.length);await b.close();})();
