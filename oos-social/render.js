/* Renders OOS social posts and videos from studio.html.
   node render.js statics            -> out/<lang>/*.png
   node render.js video <id> <lang>  -> out/<lang>/<id>.mp4
   node render.js frames <id> <lang> <t1,t2,...> -> preview frames */
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
const base = 'http://localhost:8765/oos-social/studio.html';
const NAMES={a1:'meet-01-hello',a2:'meet-02-systems-not-memory',a3:'meet-03-values',s1:'service-01-governance',s2:'service-02-risk',s3:'service-03-systems',s4:'service-04-change',s5:'service-05-performance',s6:'service-06-method',s7:'service-07-start-small',r1:'reel-01-who-is-oos',r2:'reel-02-build-connect-run',r3:'reel-03-proof-rafiq',lv:'video-why-oos-exists'};
const [mode,id,lang,ts]=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch();
  const open=async(id,lang,w,h)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
    await p.goto(`${base}?id=${id}&lang=${lang}&render=1`,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);return p};
  if(mode==='statics'){
    for(const lang of ['en','ar']){fs.mkdirSync(`out/${lang}`,{recursive:true});
      for(const id of ['a1','a2','a3','s1','s2','s3','s4','s5','s6','s7']){const p=await open(id,lang,1080,1350);
        await p.screenshot({path:`out/${lang}/${NAMES[id]}.png`});await p.close()}}
  } else if(mode==='frames'){
    const p=await open(id,lang,1080,1920);
    for(const t of ts.split(',')){await p.evaluate(t=>STUDIO.seek(t),+t);await p.screenshot({path:`/tmp/claude-0/s/300098113414/scratchpad/f-${id}-${lang}-${t}.jpg`,type:'jpeg',quality:70})}
  } else if(mode==='video'){
    fs.mkdirSync(`out/${lang}`,{recursive:true});
    const p=await open(id,lang,1080,1920);const dur=await p.evaluate(()=>STUDIO.duration);const fps=30,n=Math.ceil(dur*fps);
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-',
      '-f','lavfi','-i','anullsrc=channel_layout=stereo:sample_rate=44100','-shortest',
      '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',`out/${lang}/${NAMES[id]}.mp4`]);
    for(let i=0;i<n;i++){await p.evaluate(t=>STUDIO.seek(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:94});
      if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
    ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',id,lang,dur.toFixed(1)+'s');
  }
  await b.close();
})();
