{
const WA='972524401505';
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const track=(ev,p={})=>{try{(window.dataLayer=window.dataLayer||[]).push({event:ev,...p});if(window.gtag)gtag('event',ev,p)}catch(e){}};
const waLink=t=>'https://wa.me/'+WA+'?text='+encodeURIComponent(t);

/* nav */
const burger=$('.burger'),nav=$('.nav');
if(burger)burger.addEventListener('click',()=>{const o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o)});

/* click tracking */
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;
  if(a.href.includes('wa.me'))track('whatsapp_click',{loc:a.dataset.loc||location.pathname});
  else if(a.href.startsWith('tel:'))track('phone_click',{loc:a.dataset.loc||location.pathname});});

/* strips */
$$('[data-strip]').forEach(w=>{const s=$('.strip',w);$$('.strip-nav button',w).forEach(b=>b.addEventListener('click',()=>{s.scrollBy({left:(b.dataset.dir==='next'?-1:1)*s.clientWidth*.8,behavior:'smooth'})}));
  s.tabIndex=0;s.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')s.scrollBy({left:-300,behavior:'smooth'});if(e.key==='ArrowRight')s.scrollBy({left:300,behavior:'smooth'})})});

/* lead forms */
// keep campaign info for the whole visit (first touch)
try{const q=new URLSearchParams(location.search),u={};['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(k=>{if(q.get(k))u[k]=q.get(k).slice(0,80)});
  if(Object.keys(u).length&&!sessionStorage.getItem('nxUtm'))sessionStorage.setItem('nxUtm',JSON.stringify(u));
  if(!sessionStorage.getItem('nxRef'))sessionStorage.setItem('nxRef',(document.referrer&&!document.referrer.includes(location.host))?document.referrer.slice(0,120):'')}catch(x){}
$$('form.form').forEach(f=>{
  const fe=(n,t)=>{const i=$('[name='+n+']',f),m=$('#'+i.getAttribute('aria-describedby'),f);if(m)m.textContent=t||'';i.setAttribute('aria-invalid',t?'true':'false')};
  ['name','phone'].forEach(n=>$('[name='+n+']',f).addEventListener('input',()=>fe(n,'')));
  f.addEventListener('submit',async e=>{
    e.preventDefault();
    const d=Object.fromEntries(new FormData(f).entries());
    const err=$('.err',f);err.textContent='';
    const phone=(d.phone||'').replace(/[^\d+]/g,'');
    let bad=null;
    if(!d.name||d.name.trim().length<2){fe('name','נשמח לדעת איך לפנות אליכם');bad=bad||'name'}else fe('name','');
    if(!/^(\+?972|0)5\d{8}$/.test(phone)&&!/^(\+?972|0)[2-9]\d{7,8}$/.test(phone)){fe('phone','מספר הטלפון לא נראה תקין, בדקו שוב');bad=bad||'phone'}else fe('phone','');
    if(bad){$('[name='+bad+']',f).focus();return}
    const extra=window.__nxPlan?('\nהמלצת המתכנן: '+window.__nxPlan):'';
    const zones=window.__nxZones&&window.__nxZones.length?('\nאזורי כיסוי: '+window.__nxZones.join(', ')):'';
    const msg=`היי נקסוס ארט, אשמח לייעוץ.\nשם: ${d.name}\nטלפון: ${phone}\nרכב: ${d.car||'-'}\nשירות: ${d.service||'-'}${d.area?'\nאזור: '+d.area:''}${extra}${zones}\n${d.msg||''}`;
    d.page=location.pathname;d.plan=window.__nxPlan||'';d.zones=(window.__nxZones||[]).join(', ');
    try{d.utm=sessionStorage.getItem('nxUtm')||'';d.ref=sessionStorage.getItem('nxRef')||''}catch(x){}
    const btn=$('button[type=submit]',f),bt=$('.bt',btn),bt0=bt.textContent;btn.disabled=true;btn.setAttribute('aria-busy','true');bt.textContent='שולחים…';
    let saved=false,stored=false;
    try{const r=await fetch('/api/lead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)});const j=await r.json().catch(()=>({}));saved=r.ok;stored=!!j.stored;
      if(r.status===400){err.textContent='משהו בפרטים לא תקין. בדקו את השם והטלפון ונסו שוב.';btn.disabled=false;btn.removeAttribute('aria-busy');bt.textContent=bt0;return}}catch(x){}
    track('lead_submit',{service:d.service||'',page:location.pathname,saved,stored,area:d.area||''});
    const ok=$('.ok',f);
    $('.ok-t',ok).textContent=saved?'תודה! קיבלנו את הפרטים ונחזור אליכם בהקדם.':stored?'הפרטים נשמרו. לתשובה הכי מהירה, שלחו אותם גם בוואטסאפ:':'עוד צעד אחד: שלחו לנו את הפרטים בוואטסאפ';
    const wa=$('.ok-wa',ok);wa.href=waLink(msg+'\n(אצרף תמונות של הרכב)');
    f.classList.add('sent');btn.disabled=false;btn.removeAttribute('aria-busy');bt.textContent=bt0;ok.focus();
  });
});

/* planner */
const P=$('#planner');
if(P){
  const Q=[
    {k:'car',q:'איזה רכב יש לכם?',o:[['new','רכב חדש','עד חצי שנה מהמסירה'],['young','רכב צעיר','עד 4 שנים, צבע במצב טוב'],['old','רכב ותיק יותר','צבע עם סימני שימוש'],['lux','רכב יוקרה / ספורט','ערך גבוה, צבע רגיש'],['ev','רכב חשמלי','טסלה, BYD, IONIQ ועוד']]},
    {k:'use',q:'איך הרכב נוסע רוב הזמן?',o:[['hwy','הרבה כבישים מהירים','חצץ ואבנים מהמשאיות'],['city','בעיקר עירוני','חניונים, שריטות קטנות'],['mix','שילוב',''],['week','רכב סופ״ש / אספנות','מעט קילומטרים']]},
    {k:'goal',q:'מה הכי חשוב לכם?',o:[['chips','הגנה מאבנים ושריטות',''],['gloss','ברק ומראה חדש',''],['easy','שטיפה ותחזוקה קלות',''],['look','לשנות צבע או גימור','מט, צבעוני, סאטן'],['fix','לתקן שריטות והולוגרמות','']]},
    {k:'scope',q:'באיזה היקף אתם חושבים?',o:[['min','מינימום חכם','רק מה שבאמת נפגע'],['front','חזית מלאה',''],['full','כל הרכב',''],['idk','לא יודע, תמליצו לי','']]}
  ];
  const st={},prog=$('.pl-prog',P),body=$('.pl-body',P);let i=0;
  prog.innerHTML=Q.map(()=>'<i></i>').join('')+'<i></i>';
  const rec=()=>{
    const {car,use,goal,scope}=st;let t,why=[],inc=[];
    if(goal==='look'){t='PPF צבעוני או מט';why.push('שינוי גימור עם שכבת הגנה, בלי לגעת בצבע המקורי');inc=['בחירת גוון וגימור מול דוגמאות','הכנת צבע וניקוי יסודי','עטיפה מלאה או חלקית']}
    else if(goal==='fix'||car==='old'){t='פוליש ותיקון צבע, ואחריו ציפוי קרמי';why.push('קודם מחזירים ללכה את הבהירות, אחר כך נועלים את התוצאה');inc=['בדיקת עובי ומצב לכה','פוליש בשלב אחד או יותר לפי הצורך','ציפוי ננו קרמי להגנה ולתחזוקה קלה']}
    else if(goal==='chips'||use==='hwy'){
      t=scope==='full'?'PPF לכל הרכב':(scope==='min'?'PPF לאזורי פגיעה עיקריים':'PPF לחזית מלאה + ציפוי קרמי לשאר');
      why.push('PPF הוא שכבה פיזית שסופגת פגיעות חצץ, וציפוי קרמי לא עושה את זה');
      inc=['מכסה מנוע, פגוש, כנפיים ומראות','אזורי מגע: ידיות ואדני דלת','ציפוי קרמי על שאר הגוף לפי הצורך']}
    else if(goal==='gloss'||goal==='easy'){t='ציפוי ננו קרמי';why.push('ברק עמוק, דחיית מים ומזהמים ושטיפה קלה הרבה יותר');inc=['ניקוי והסרת מזהמים','פוליש הכנה לפי מצב הצבע','ציפוי קרמי ובקרת איכות']}
    else {t='PPF לחזית + ציפוי קרמי';inc=['PPF לחזית','ציפוי קרמי על שאר הגוף']}
    if(car==='new')why.push('ברכב חדש הצבע עוד מושלם, וזה הזמן הזול ביותר להגן עליו');
    if(car==='ev')why.push('ברכבים חשמליים רבים הצבע רך יחסית, ושווה לבדוק התאמה לדגם');
    if(car==='lux')why.push('ברכב יוקרה עלות תיקון צבע גבוהה, ולכן הגנה פיזית משתלמת יותר');
    return {t,why,inc};
  };
  const draw=()=>{
    $$('i',prog).forEach((x,n)=>x.classList.toggle('on',n<=i));
    if(i<Q.length){const q=Q[i];
      body.innerHTML=`<div class="pl-q">${q.q}</div><div class="pl-opts">${q.o.map(o=>`<button type="button" data-v="${o[0]}" aria-pressed="${st[q.k]===o[0]}">${o[1]}${o[2]?`<small>${o[2]}</small>`:''}</button>`).join('')}</div>${i?'<button class="pl-back" type="button">חזרה לשאלה הקודמת</button>':''}`;
      $$('.pl-opts button',body).forEach(b=>b.addEventListener('click',()=>{st[q.k]=b.dataset.v;if(i===0)track('planner_start');i++;draw()}));
      const bk=$('.pl-back',body);if(bk)bk.addEventListener('click',()=>{i--;draw()});
    }else{
      const r=rec();window.__nxPlan=r.t;track('planner_done',{result:r.t});
      body.innerHTML=`<div class="pl-res"><div class="kicker">ההמלצה הראשונית שלנו</div><h3>${r.t}</h3><p>${r.why.join('. ')}.</p><ul>${r.inc.map(x=>`<li>${x}</li>`).join('')}</ul><p class="note">זו המלצה כללית לפי התשובות. ההמלצה הסופית ניתנת אחרי שרואים את הרכב או תמונות שלו.</p><div class="row mt"><a class="btn btn-wa" data-loc="planner" href="${waLink('היי נקסוס ארט, עשיתי את בדיקת ההתאמה באתר. ההמלצה: '+r.t+'. אשמח לייעוץ. הרכב שלי: ')}">שלחו לנו תמונה בוואטסאפ</a><a class="btn btn-o" href="#lead">או השאירו פרטים</a><button class="pl-back" type="button">התחלה מחדש</button></div></div>`;
      $('.pl-back',body).addEventListener('click',()=>{i=0;for(const k in st)delete st[k];draw()});
    }
  };
  draw();
}

/* coverage map */
const C=$('#cov');
if(C){
  const sum=$('.cov-sum',C),zones=$$('.z',C);
  const upd=()=>{const on=zones.filter(z=>z.classList.contains('on')).map(z=>z.dataset.n);window.__nxZones=on;
    sum.textContent=on.length?'בחרתם: '+on.join(', '):'לחצו על חלקי הרכב שתרצו להגן עליהם, או בחרו חבילה מוכנה.';
    zones.forEach(z=>z.setAttribute('aria-pressed',z.classList.contains('on')))};
  zones.forEach(z=>{z.setAttribute('tabindex','0');z.setAttribute('role','button');
    const t=()=>{z.classList.toggle('on');$$('.presets .chip',C).forEach(c=>c.setAttribute('aria-pressed','false'));upd();track('coverage_zone')};
    z.addEventListener('click',t);z.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t()}})});
  const sets={min:['פגוש קדמי','מראות'],front:['פגוש קדמי','מכסה מנוע','כנף קדמית ימין','כנף קדמית שמאל','מראות','פנסים'],track:['פגוש קדמי','מכסה מנוע','כנף קדמית ימין','כנף קדמית שמאל','מראות','פנסים','גג','אדנים'],full:zones.map(z=>z.dataset.n)};
  $$('.presets .chip',C).forEach(c=>c.addEventListener('click',()=>{const s=sets[c.dataset.p];zones.forEach(z=>z.classList.toggle('on',s.includes(z.dataset.n)));$$('.presets .chip',C).forEach(x=>x.setAttribute('aria-pressed',x===c));upd()}));
  const go=$('.cov-wa',C);if(go)go.addEventListener('click',()=>{go.href=waLink('היי נקסוס ארט, אשמח להצעה ל-PPF על: '+(window.__nxZones||[]).join(', ')+'. הרכב שלי: ')});
  upd();
}

/* filters (guides hub) */
const F=$('#gfilter');
if(F){const cards=$$('[data-cat]');const q=$('#gq');
  const apply=()=>{const act=$('.chip[aria-pressed=true]',F);const c=act?act.dataset.c:'all';const s=(q&&q.value||'').trim();
    cards.forEach(k=>{const m=(c==='all'||k.dataset.cat===c)&&(!s||k.textContent.includes(s));k.hidden=!m})};
  $$('.chip',F).forEach(b=>b.addEventListener('click',()=>{$$('.chip',F).forEach(x=>x.setAttribute('aria-pressed',x===b));apply()}));
  if(q)q.addEventListener('input',apply);
}
/* glossary search */
const G=$('#glq');
if(G){const items=$$('.gloss [data-term]');G.addEventListener('input',()=>{const s=G.value.trim().toLowerCase();items.forEach(d=>{const m=!s||d.textContent.toLowerCase().includes(s);d.hidden=!m;const dd=d.nextElementSibling;if(dd)dd.hidden=!m})})}

/* ask the expert (server-side AI, key never in browser) */
const A=$('#ask');
if(A){const ta=$('textarea',A),out=$('.out',A),b=$('button',A);
  b.addEventListener('click',async()=>{const q=ta.value.trim();if(q.length<4){ta.focus();return}
    b.disabled=true;out.style.display='block';out.textContent='חושב על זה…';track('ask_expert');
    try{const r=await fetch('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q,page:location.pathname})});
      if(!r.ok)throw 0;const j=await r.json();out.textContent=j.answer}
    catch(e){out.textContent='כרגע אין חיבור לעוזר הדיגיטלי. אפשר לשאול אותנו ישירות בוואטסאפ, ואחד מאנשי הסטודיו יענה.'}
    b.disabled=false});
}
/* lazy videos */
$$('video[data-src]').forEach(v=>{const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting){v.src=v.dataset.src;v.removeAttribute('data-src');if(!matchMedia('(prefers-reduced-motion: reduce)').matches)v.play().catch(()=>{});io.disconnect()}})});io.observe(v)});
}
{const I=document.getElementById('intro');if(I){const end=()=>{I.classList.add('gone');document.documentElement.classList.remove('intro-on')};I.querySelector('.in-skip').addEventListener('click',end);I.addEventListener('click',end);setTimeout(end,4100)}}
