# film.py <start s> <eind s> <uit.mp4>  – tekent de aftiteling beeldje voor beeldje met een nepklok
import asyncio,sys,subprocess,os
from playwright.async_api import async_playwright
A,B,U=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3];FPS=30;MAX=int(sys.argv[4]) if len(sys.argv)>4 else 0
NEP='''()=>{let T=0;const Q=[];let id=1e6;const RT=window.setTimeout.bind(window),RAF=requestAnimationFrame.bind(window);performance.now=()=>T;window.setTimeout=(f,ms=0)=>{Q.push({i:++id,t:T+ms,f});return id};window.clearTimeout=i=>{const k=Q.findIndex(q=>q.i===i);if(k>=0)Q.splice(k,1)};
const rust=()=>new Promise(r=>{const c=new MessageChannel();c.port1.onmessage=r;c.port2.postMessage(0)});
const B=new WeakMap();window._stap=async t=>{T=t;for(let n=0;n<4;n++){const d=Q.filter(q=>q.t<=T).sort((a,b)=>a.t-b.t);d.forEach(q=>{Q.splice(Q.indexOf(q),1);q.f()});await rust();
 for(const a of document.getAnimations()){if(!B.has(a)){B.set(a,T);a.pause()}const e=a.effect.getComputedTiming().endTime,s=a.effect.target.classList.contains('af-loopduif')?1.7:1;const c=(T-B.get(a))*s;if(c>=e&&e!==Infinity){if(a.playState!=='finished')a.finish()}else a.currentTime=c}
 await rust();if(!Q.some(q=>q.t<=T)&&n>0)break}
 await new Promise(r=>RAF(()=>RAF(r)))}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');g=await b.new_page(viewport={'width':1920,'height':1080})
        await g.goto('file:///home/claude/tv/spel/index.html');await g.wait_for_timeout(1500)
        await g.add_script_tag(url='file:///home/claude/tv/spel/frietbaas-aftiteling.js')
        await g.add_style_tag(content='#af .af-boven,#af .af-hint,#af .af-rij{display:none!important}')
        g.on('pageerror',lambda e:print('FOUT',e,flush=True));await g.evaluate(NEP)
        await g.evaluate("()=>{startAftiteling({naam:'Jij!',av:avObj(state.avatar),avKop,kraam:{naam:kraamNaam(),k:kraam4().k}})}")
        await g.evaluate('document.fonts.ready.then(()=>1)')
        t=U.replace('.mp4','.deel.mp4');ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),t],stdin=subprocess.PIPE)
        s,e=round(A*FPS),round(B*FPS)
        for i in range(0,e):
            await g.evaluate('t=>_stap(t)',i*1000/FPS)
            if i>=s: ff.stdin.write(await g.screenshot(type='jpeg',quality=93))
            if i%300==0: print(i,await g.evaluate("(document.querySelector('.af-naam')||{}).textContent||[...document.querySelector('.af-laag').children].map(x=>x.className).join()"),flush=True)
        ff.stdin.close();assert ff.wait()==0;os.replace(t,U);await b.close()
asyncio.run(main())
