# يبني النسخة المستقلة (flousy-app) من index.html
import re,hashlib
import os
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../';s=open(H+'/index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s);s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',s)
r('initial-scale=1">','''initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="My Money"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#cdeafd" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#1b4a69" media="(prefers-color-scheme:dark)">''')
r('<title>دفتر فلوسي','<title>My Money')
r('<style>','''<style>
@font-face{font-family:Alexandria;src:url(arabic.woff2);font-weight:100 900;unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFC}
@font-face{font-family:Alexandria;src:url(latin.woff2);font-weight:100 900;unicode-range:U+0000-00FF,U+2000-206F}''')
r('</style>','header{padding-top:calc(14px + env(safe-area-inset-top))}nav{padding-bottom:max(10px,env(safe-area-inset-bottom))}dialog{padding-bottom:max(26px,env(safe-area-inset-bottom))}\n</style>')
r('انسخ بياناتك واحفظها في الملاحظات، أو انقلها للأبلكيشن على موبايلك.','بياناتك على الموبايل ده بس. دوس حفظ نسخة، ثم حفظ في الملفات، واختار نفس الفولدر كل مرة. ولو سألك تستبدل الملف القديم، قول آه، فتفضل عندك نسخة واحدة جديدة.')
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
 if(navigator.canShare?.({files:[f]})){try{await navigator.share({files:[f]});say('النسخة جاهزة');return true}catch(e){if(e.name!=='AbortError')say('حفظ النسخة منجحش. جرّب تاني.');return false}}
 const a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9000);say('اتحفظت النسخة');return true};
navigator.storage?.persist?.().catch(()=>{});navigator.serviceWorker?.register('sw.js').catch(()=>{});
}
{
''')
open(A+'index.html','w').write(s)
open(A+'manifest.webmanifest','w').write('{"name":"My Money","short_name":"My Money","lang":"ar","dir":"rtl","start_url":"./","scope":"./","display":"standalone","background_color":"#f0f8fe","theme_color":"#cdeafd","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}')
open(A+'sw.js','w').write('''const C='flousy-%s',F=['./','manifest.webmanifest','arabic.woff2','latin.woff2','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('flousy-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const idb=()=>new Promise((r,j)=>{const q=indexedDB.open('mm',1);q.onupgradeneeded=()=>q.result.createObjectStore('kv');q.onsuccess=()=>r(q.result);q.onerror=()=>j(q.error)}),get=async k=>{try{const d=await idb();return await new Promise(r=>{const q=d.transaction('kv').objectStore('kv').get(k);q.onsuccess=()=>r(q.result);q.onerror=()=>r()})}catch(e){}};
const msgs=(s,now)=>{s=s||{};const n=new Date(now-4*36e5),z=v=>String(v).padStart(2,'0'),d=n.getFullYear()+'-'+z(n.getMonth()+1)+'-'+z(n.getDate()),x=s.days&&s.days[d],wd=n.toLocaleDateString('ar-EG',{weekday:'long'}),f=v=>Math.round(v).toLocaleString('en-US'),o=[];
 o.push({t:'My Money',b:x&&x.n?'سجلت '+x.n+' '+(x.n>2&&x.n<11?'معاملات':'معاملة')+' يوم '+wd+': مصروف '+f(x.o)+' ج.م ودخل '+f(x.i)+' ج.م. ناسي حاجة؟':'ماسجلتش ولا معاملة يوم '+wd+'. صرفت حاجة أو قبضت فلوس؟ سجّلها قبل ما تنساها.',u:'#log',g:'daily'});
 const l=s.lastBk||0,dd=Math.floor((now-l)/864e5);if(!l||dd>=7)o.push({t:'النسخة الاحتياطية الأسبوعية',b:l?'آخر نسخة احتياطية من '+dd+' يوم. دوس هنا واحفظ نسخة جديدة.':'لسه ماحفظتش نسخة احتياطية. دوس هنا واحفظ واحدة.',u:'#backup',g:'backup'});return o};
self.addEventListener('push',e=>e.waitUntil(get('sum').then(s=>Promise.all(msgs(s,Date.now()).map(m=>self.registration.showNotification(m.t,{body:m.b,tag:m.g,icon:'icon-192.png',badge:'icon-192.png',data:{u:m.u}}))))));
self.addEventListener('notificationclick',e=>{e.notification.close();const h=(e.notification.data||{}).u||'';e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(w=>{if(w[0]){w[0].postMessage({go:h});return w[0].focus()}return clients.openWindow('./'+h)}))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.open(C).then(c=>c.match(e.request.mode==='navigate'?'./':e.request)).then(r=>r||fetch(e.request)))});
'''%hashlib.sha1(s.encode()).hexdigest()[:10])
