const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/gfx.html');await p.evaluate(()=>document.fonts.ready);
for(const id of ['header','lower','msg1','msg2','endc']){await p.evaluate(i=>{document.querySelectorAll('.f').forEach(e=>e.style.display=e.id===i?'block':'none')},id);
await p.screenshot({path:id+'.png',omitBackground:true,clip:{x:0,y:0,width:1080,height:1920}});}await b.close()})();
