// Renders guide/print-en.html and print-ar.html to RAFIQ-guide-EN.pdf / -AR.pdf (A4).
// Run from anywhere after build.py:  node guide/pdf.js   (needs a local server: python3 -m http.server 8765 from the repo root)
const {chromium}=require('playwright'),path=require('path');
const BASE=process.env.BASE||'http://localhost:8765/guide/';
(async()=>{const b=await chromium.launch();
  for(const [l,o] of [['en','RAFIQ-guide-EN.pdf'],['ar','RAFIQ-guide-AR.pdf']]){
    const p=await b.newPage();await p.goto(BASE+'print-'+l+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
    await p.pdf({path:path.join(__dirname,o),preferCSSPageSize:true,printBackground:true});console.log('wrote',o)}
  await b.close()})();
