/* Eve — wspólne skrypty: lightbox, osadzanie gier, wideo, menu (kopia warianty/shared.js + etykiety i18n) */
const EVE_L={pl:['Zamknij','Poprzednie','Następne'],en:['Close','Previous','Next'],es:['Cerrar','Anterior','Siguiente'],pt:['Fechar','Anterior','Próxima'],it:['Chiudi','Precedente','Successiva'],ja:['閉じる','前へ','次へ'],zh:['关闭','上一张','下一张'],fr:['Fermer','Précédent','Suivant'],de:['Schließen','Zurück','Weiter']}[(document.documentElement.lang||'pl').slice(0,2)]||['Zamknij','Poprzednie','Następne'];
(()=>{
const y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();
const burger=document.querySelector('[data-burger]'),menu=document.querySelector('[data-menu]');
if(burger&&menu){burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o)});menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>menu.classList.remove('open')))}
// rozwijana lista języków: zamknij po kliknięciu obok lub Esc
const dd=document.querySelector('.langdd');if(dd){const sm=dd.querySelector('summary'),sync=()=>sm&&sm.setAttribute('aria-expanded',dd.open?'true':'false');dd.addEventListener('toggle',sync);sync();
 const outside=e=>{if(dd.open&&!dd.contains(e.target))dd.open=false};document.addEventListener('click',outside);document.addEventListener('pointerdown',outside,{passive:true});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&dd.open){dd.open=false;sm&&sm.focus()}});
 const bg=document.querySelector('[data-burger]');if(bg)bg.addEventListener('click',()=>{if(dd.open)dd.open=false})}
const items=[...document.querySelectorAll('[data-full]')];
if(items.length){
 const lb=document.createElement('div');lb.className='lb';lb.hidden=true;lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');
 lb.innerHTML='<button class="lb-x" aria-label="'+EVE_L[0]+'">✕</button><button class="lb-p" aria-label="'+EVE_L[1]+'">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-n" aria-label="'+EVE_L[2]+'">›</button>';
 document.body.appendChild(lb);
 const st=document.createElement('style');st.textContent='.lb{position:fixed;inset:0;z-index:999;background:rgba(6,5,9,.94);display:flex;align-items:center;justify-content:center}.lb[hidden]{display:none}.lb figure{margin:0;text-align:center}.lb img{max-width:88vw;max-height:84vh;border-radius:10px;box-shadow:0 20px 80px rgba(0,0,0,.6)}.lb figcaption{color:#ccc;margin-top:10px;font:14px/1.4 system-ui,sans-serif}.lb button{position:absolute;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.08);color:#fff;font-size:26px;cursor:pointer}.lb-x{top:18px;right:18px;font-size:18px!important}.lb-p{left:18px}.lb-n{right:18px}@media(max-width:700px){.lb-p,.lb-n{top:auto;bottom:18px}}';
 document.head.appendChild(st);
 const img=lb.querySelector('img'),cap=lb.querySelector('figcaption');let i=0;
 const show=k=>{i=(k+items.length)%items.length;const b=items[i];img.src=b.dataset.full;img.alt=b.querySelector('img')?.alt||'';cap.textContent=b.dataset.cap||''};
 const close=()=>{lb.hidden=true;document.body.style.overflow='';items[i].focus()};
 items.forEach((b,k)=>b.addEventListener('click',e=>{e.preventDefault();show(k);lb.hidden=false;document.body.style.overflow='hidden';lb.querySelector('.lb-x').focus()}));
 lb.querySelector('.lb-x').onclick=close;lb.querySelector('.lb-p').onclick=()=>show(i-1);lb.querySelector('.lb-n').onclick=()=>show(i+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 document.addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
 let tx=0;lb.addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)show(i+(d<0?1:-1))});
}
document.querySelectorAll('video[data-hover]').forEach(v=>{if(matchMedia('(hover:hover)').matches){v.addEventListener('mouseenter',()=>v.play().catch(()=>{}));v.addEventListener('mouseleave',()=>v.pause())}});
const startEmbed=box=>{if(box.querySelector('iframe'))return;const f=document.createElement('iframe');f.src=box.dataset.embed;f.title=box.dataset.title||"Gra Eve";f.allow='autoplay; fullscreen';f.allowFullscreen=true;f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0;z-index:2';box.appendChild(f);const b=box.querySelector('[data-play]');if(b)b.remove()};
document.querySelectorAll('[data-embed]').forEach(box=>{const btn=box.querySelector('[data-play]');if(btn)btn.addEventListener('click',()=>startEmbed(box))});
// pełny ekran: Fullscreen API na ramce gry; bez wsparcia (np. iPhone) — gra w nowej karcie
const fsOK=document.fullscreenEnabled||document.webkitFullscreenEnabled;
document.querySelectorAll('[data-fs]').forEach(b=>{const g=b.closest('.game'),box=g&&g.querySelector('[data-embed]');if(!box)return;
 b.addEventListener('click',()=>{if(!fsOK){window.open(box.dataset.embed,'_blank','noopener');return}
  startEmbed(box);const rq=box.requestFullscreen||box.webkitRequestFullscreen;try{const p=rq.call(box);if(p&&p.catch)p.catch(()=>window.open(box.dataset.embed,'_blank','noopener'))}catch(_){window.open(box.dataset.embed,'_blank','noopener')}})});
})();
