# يبني النسخة المستقلة (flousy-app) من index.html
import re,hashlib
import os
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../';s=open(H+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s);s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',s)
r('initial-scale=1">','''initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="فلوسي"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#cdeafd" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#1b4a69" media="(prefers-color-scheme:dark)">''')
r('<title>دفتر فلوسي','<title>فلوسي')
r('<style>','''<style>
@font-face{font-family:Alexandria;src:url(arabic.woff2);font-weight:100 900;unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFC}
@font-face{font-family:Alexandria;src:url(latin.woff2);font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}''')
r('</style>','header{padding-top:calc(14px + env(safe-area-inset-top))}nav{padding-bottom:max(10px,env(safe-area-inset-bottom))}main{padding-bottom:calc(110px + env(safe-area-inset-bottom))}dialog{padding-bottom:max(26px,env(safe-area-inset-bottom))}\n</style>')
r('انسخ بياناتك واحفظها في الملاحظات، أو انقلها للأبلكيشن على موبايلك.','بياناتك على الموبايل ده بس. احفظ نسخة في الملفات أو iCloud كل فترة عشان متضيعش.')
r('نسخ البيانات</button>','حفظ نسخة</button>')
r("'الحفظ منجحش. اتأكد من النت وجرّب تاني.'","'الحفظ منجحش. جرّب تاني.'")
r('<script>\n{\n','''<script>
{ // تخزين على الموبايل نفسه بدل حساب Claude
const L={},key=n=>'flousy.'+n,read=n=>JSON.parse(localStorage.getItem(key(n))||'{}');
const fire=n=>{const o=read(n),s={docs:Object.entries(o).map(([id,d])=>({id,data:()=>d})),metadata:{fromCache:false}};L[n]?.forEach(f=>f(s))};
const write=(n,o)=>{try{localStorage.setItem(key(n),JSON.stringify(o))}catch(e){throw{code:'quota_exceeded'}}fire(n)};
const collection=p=>{const n=p.split('/').pop();return{doc:(id=Date.now().toString(36)+Math.random().toString(36).slice(2,10))=>({id,set:async d=>{const o=read(n);o[id]=d;write(n,o)},delete:async()=>{const o=read(n);delete o[id];write(n,o)}}),onSnapshot:f=>{(L[n]??=[]).push(f);fire(n)}}};
window.claude={use:async k=>k==='db'?{collection}:{id:async()=>'me'}};
addEventListener('storage',e=>{if(e.key?.startsWith('flousy.'))fire(e.key.slice(7))});
window.saveCopy=async(t,name,say)=>{const f=new File([t],name,{type:'application/json'});
 if(navigator.canShare?.({files:[f]})){try{await navigator.share({files:[f]});say('النسخة جاهزة')}catch(e){if(e.name!=='AbortError')say('حفظ النسخة منجحش. جرّب تاني.')}return}
 const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9000);say('اتحفظت النسخة')};
navigator.storage?.persist?.().catch(()=>{});navigator.serviceWorker?.register('sw.js').catch(()=>{});
}
{
''')
open(A+'index.html','w').write(s)
open(A+'manifest.webmanifest','w').write('{"name":"فلوسي","short_name":"فلوسي","lang":"ar","dir":"rtl","start_url":"./","scope":"./","display":"standalone","background_color":"#f0f8fe","theme_color":"#cdeafd","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}')
open(A+'sw.js','w').write('''const C='flousy-%s',F=['./','manifest.webmanifest','arabic.woff2','latin.woff2','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('flousy-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.open(C).then(c=>c.match(e.request.mode==='navigate'?'./':e.request)).then(r=>r||fetch(e.request)))});
'''%hashlib.sha1(s.encode()).hexdigest()[:10])
