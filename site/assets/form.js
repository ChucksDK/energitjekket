(function(){
  var d=document, b=d.body;
  // mobilmenu
  var mb=d.querySelector('.menu-btn'), menu=d.getElementById('menu');
  function setMenu(o){ if(!mb) return; mb.setAttribute('aria-expanded',o?'true':'false'); menu.classList.toggle('open',o); b.classList.toggle('menu-open',o); }
  if(mb){ mb.addEventListener('click',function(){ setMenu(mb.getAttribute('aria-expanded')!=='true'); });
    menu.addEventListener('click',function(e){ var a=e.target.closest('a'); if(a && a.getAttribute('href').indexOf('#')>-1) setMenu(false); }); }
  // dropdowns
  [].slice.call(d.querySelectorAll('.dd-t')).forEach(function(t){ t.addEventListener('click',function(){
    var li=t.closest('.dd'), o=!li.classList.contains('open');
    [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){ if(x!==li){x.classList.remove('open'); x.querySelector('.dd-t').setAttribute('aria-expanded','false');} });
    li.classList.toggle('open',o); t.setAttribute('aria-expanded',o?'true':'false'); }); });
  d.addEventListener('keydown',function(e){ if(e.key==='Escape'){ setMenu(false); [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){x.classList.remove('open');}); } });
  d.addEventListener('click',function(e){ if(!e.target.closest('.dd')) [].slice.call(d.querySelectorAll('.dd.open')).forEach(function(x){ if(window.innerWidth>=960){x.classList.remove('open'); x.querySelector('.dd-t').setAttribute('aria-expanded','false');} }); });
  // sticky mobil-CTA: skjules, når heroens knapper, formularen, startkortet, det grønne bånd eller bunden er synlig
  var mc=d.getElementById('mcta'), f=d.getElementById('lead-form');
  if(mc && 'IntersectionObserver' in window){ var seen=new Set(); mc.classList.add('hide');
    var io=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting) seen.add(en.target); else seen.delete(en.target); }); mc.classList.toggle('hide',seen.size>0); },{rootMargin:'0px 0px -8% 0px'});
    [d.querySelector('.hero-actions'),f,d.getElementById('start'),d.querySelector('.ctaband'),d.querySelector('.site-footer')].forEach(function(t){ if(t) io.observe(t); }); }
  // elpris: vis note, hvis den indbyggede dag ikke er i dag (siden er statisk og opdateres dagligt)
  try{ var td=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Copenhagen'}).format(new Date()).slice(0,10);
    [].slice.call(d.querySelectorAll('[data-elday]')).forEach(function(x){ if(x.getAttribute('data-elday')!==td){ var n=x.classList.contains('el-stale')?x:x.querySelector('.el-stale'); if(n) n.hidden=false; } }); }catch(_){}
  // forsidens startkort: valgt ydelse -> tilbudssiden; postnummeret følger med
  var st=d.querySelector('[data-start]');
  if(st){ st.addEventListener('submit',function(e){ e.preventDefault(); var y=(st.querySelector('input[name=ydelse]:checked')||{}).value||'solceller', pn=(st.elements.pn.value||'').replace(/\D/g,'').slice(0,4);
    location.href='/'+(y==='varmepumpe'?'varmepumpe':'solceller')+'/tilbud/'+(pn.length===4?'?pn='+pn:''); }); }
  // bysøgning på forsiden: kendt bynavn -> byens side, ellers oversigten
  var cf=d.querySelector('.cityfind');
  if(cf){ cf.addEventListener('submit',function(e){ try{ var m=JSON.parse(cf.getAttribute('data-cities')), q=(cf.elements.by.value||'').trim().toLowerCase();
    e.preventDefault(); location.href=m[q]||'/solceller/'; }catch(_){} }); }
  if(!f) return;
  var steps=[].slice.call(f.querySelectorAll('.step')), i=0, sl=[].slice.call(f.querySelectorAll('.stepper li')), cnt=f.querySelector('.step-count');
  var names=((f.querySelector('.stepper')||{getAttribute:function(){return '';}}).getAttribute('data-names')||'').split('|');
  var rc=f.querySelector('.recap'), ff=f.querySelector('.form-foot'), fp=f.querySelector('[data-last]');
  // ?by=<slug> vælger byen, ?pn=1234 udfylder postnummeret
  try{ var q=new URLSearchParams(location.search), by=(q.get('by')||'').replace(/[^a-z-]/g,''), cm=JSON.parse(f.getAttribute('data-cities')||'{}');
    if(by && cm[by]){ f.setAttribute('data-city',cm[by]); f.elements.by.value=cm[by]; }
    var pn=(q.get('pn')||'').replace(/\D/g,''); if(pn.length===4) f.elements.postnummer.value=pn; }catch(_){}
  function lbl(n){ var c=f.querySelector('input[name='+n+']:checked'); return c?(c.closest('label').textContent||'').trim():''; }
  function sv(n){ var e=f.elements[n]; return e&&e.value?(e.options?e.options[e.selectedIndex].text:e.value):''; }
  function recap(){ if(!rc) return; var svc=f.getAttribute('data-service'), p;
    if(svc==='varmepumpe'){ var fv=lbl('fjernvarme'); p=[lbl('varmekilde'), fv==='Nej'?'ikke i fjernvarmeområde':(fv?'fjernvarme: '+fv.toLowerCase():''), (f.elements.areal.value?f.elements.areal.value+' m²':''), sv('varmesystem').toLowerCase()]; }
    else if(svc==='ladeboks'){ var ch=[].slice.call(f.querySelectorAll('input[name=loesning]:checked')).map(function(x){return (x.closest('label').textContent||'').trim().toLowerCase();}); p=[lbl('boligtype'), lbl('parkering')?('parkering: '+lbl('parkering').toLowerCase()):'', sv('km_aar')].concat(ch); }
    else { var ch=[].slice.call(f.querySelectorAll('input[name=oensker]:checked')).map(function(x){return (x.closest('label').textContent||'').trim().toLowerCase();}); p=[lbl('boligtype'), sv('tagtype').toLowerCase(), sv('elforbrug')].concat(ch); }
    p=p.filter(function(x){return x;}); if(f.getAttribute('data-city')) p.push(f.getAttribute('data-city'));
    rc.hidden=!p.length; var t=p.join(', '); rc.querySelector('strong').textContent=t.charAt(0).toUpperCase()+t.slice(1); }
  var ed=f.querySelector('[data-edit]'); if(ed) ed.addEventListener('click',function(){ show(0,true); });
  var prev=f.querySelector('[data-prev]'), next=f.querySelector('[data-next]'), sub=f.querySelector('[data-submit]'), msg=f.querySelector('.form-msg');
  function track(e,x){ try{ x=x||{}; x.service=f.getAttribute('data-service')||''; x.city=f.getAttribute('data-city')||''; if(window.etT) window.etT(e,x); }catch(_){} }
  // form_step 1 = formularen er set (min. 15 % synlig, fanen er aktiv); senere trin taelles kun fremad, en gang hver
  var fsMax=1, fsSeen=0; function fsView(){ if(fsSeen) return; fsSeen=1; track('form_step',{step:1}); }
  if('IntersectionObserver' in window){ var fsIO=new IntersectionObserver(function(es){ es.forEach(function(en){ if(en.isIntersecting && document.visibilityState!=='hidden'){ fsView(); fsIO.disconnect(); } }); },{threshold:0.15}); fsIO.observe(f); } else fsView();
  function show(n,focus){ steps.forEach(function(s,k){s.classList.toggle('on',k===n)}); i=n;
    sl.forEach(function(li,k){ li.classList.toggle('on',k===n); li.classList.toggle('done',k<n); });
    if(cnt) cnt.textContent='Trin '+(n+1)+' af '+steps.length+(names[n]?': '+names[n]:'');
    var last=n===steps.length-1; if(ff) ff.style.display=(n===0)?'':'none'; if(fp) fp.hidden=!last; if(last) recap();
    prev.style.display=n>0?'inline-flex':'none'; next.style.display=n<steps.length-1?'inline-flex':'none'; sub.style.display=last?'inline-flex':'none'; msg.textContent=''; msg.className='form-msg';
    if(focus && n+1>fsMax){ fsMax=n+1; track('form_step',{step:n+1}); }
    if(focus){ var r=f.getBoundingClientRect(); if(r.top<60) f.scrollIntoView({block:'start'}); var el=steps[n].querySelector('input:not([type=hidden]),select'); if(el && window.innerWidth>=960) el.focus({preventScroll:true}); } }
  function ltxt(l){ if(!l) return ''; var t=''; for(var k=0;k<l.childNodes.length;k++){ if(l.childNodes[k].nodeType===3) t+=l.childNodes[k].textContent; } return t.trim(); }
  function valid(s){ var bad=null; [].slice.call(s.querySelectorAll('input,select')).forEach(function(el){ if(!bad && !el.checkValidity()) bad=el; });
    if(bad){ msg.textContent= bad.type==='checkbox' ? 'Du skal give samtykke, før vi kan sende din forespørgsel videre.' : (bad.type==='radio' ? 'Vælg en af mulighederne for at fortsætte.' : bad.type==='email' ? 'Tjek din e-mailadresse. Den skal have formen navn@domæne.dk.' : 'Tjek feltet: '+ltxt(bad.closest('label'))+'.'); msg.className='form-msg err'; if(bad.focus) bad.focus(); return false;} return true; }
  next.addEventListener('click',function(){ if(valid(steps[i])) show(i+1,true); });
  prev.addEventListener('click',function(){ show(i-1,true); });
  var SB_URL='https://ckdrjxjdxprezsvfdpet.supabase.co', SB_KEY='sb_publishable_aRI1q3wllbs5kT-nIaYp1w_VtVo_mJR', CV='2026-10-25-v2', HOSTS=["energitjekket.dk", "www.energitjekket.dk"], busy=false;
  function val(n){ var el=f.elements[n]; if(!el) return ''; if(el.length!==undefined && !el.tagName){ for(var k=0;k<el.length;k++){ if(el[k].checked) return el[k].value; } return ''; } return (el.value||'').trim(); }
  function utm(){ var o={}; try{ var q=new URLSearchParams(location.search); ['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','fbclid'].forEach(function(k){ var v=q.get(k); if(v) o[k]=v.slice(0,100); }); }catch(_){} return o; }
  f.addEventListener('submit',function(e){ e.preventDefault(); if(busy || !valid(steps[i])) return;
    // Enter i et felt før sidste trin: gå videre til næste trin i stedet for at sende
    if(i<steps.length-1){ show(i+1,true); return; }
    // honeypot: udfyldt af bots -> lad som om alt gik godt, men send intet
    if(val('website')){ location.href='/tak/'; return; }
    var skip={service:1,by:1,navn:1,email:1,telefon:1,postnummer:1,samtykke:1,website:1}, ans={};
    [].slice.call(f.elements).forEach(function(el){ if(!el.name || skip[el.name] || el.type==='button' || el.type==='submit') return; if((el.type==='radio'||el.type==='checkbox') && !el.checked) return; var v=(el.value||'').trim(); if(!v) return; if(el.type==='checkbox' && ans[el.name]) v=ans[el.name]+', '+v; ans[el.name]=v.slice(0,200); });
    var ct=f.querySelector('.consent-txt'), row={ service:f.getAttribute('data-service'), city:(f.getAttribute('data-city')||'').slice(0,60)||null,
      page_url:(location.origin+location.pathname).slice(0,500), answers:ans, name:val('navn').slice(0,120), email:val('email').slice(0,254),
      phone:val('telefon').replace(/[^0-9 +]/g,'').slice(0,20), postal_code:val('postnummer'), consent_text:ct?ct.textContent.replace(/\s+/g,' ').trim():'',
      consent_version:CV, user_agent:(navigator.userAgent||'').slice(0,500), utm:utm() };
    // kun det rigtige domæne sender; lokale kopier og previews viser rækken i konsollen i stedet
    if(HOSTS.indexOf(location.hostname)<0){ msg.className='form-msg preview'; msg.textContent='Forhåndsvisning: formularen sender kun fra energitjekket.dk, så intet er sendt eller gemt herfra.'; try{ console.log('[preview] lead-række, som ville blive sendt:',row); }catch(_){} return; }
    busy=true; sub.disabled=true; msg.className='form-msg'; msg.textContent='Sender …';
    fetch(SB_URL+'/rest/v1/leads',{method:'POST',headers:{'apikey':SB_KEY,'Content-Type':'application/json','Prefer':'return=minimal'},body:JSON.stringify(row)})
      .then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); try{ sessionStorage.setItem('et_fs',JSON.stringify({service:row.service||'',city:row.city||'',p:location.pathname})); }catch(_){} location.href='/tak/'; })
      .catch(function(err){ busy=false; sub.disabled=false; msg.className='form-msg err';
        var st=/^HTTP (\d+)$/.exec((err&&err.message)||''); track('form_error',{status:st?+st[1]:0});
        msg.textContent='Vi kunne ikke sende din forespørgsel lige nu. Tjek dine oplysninger og prøv igen om lidt, eller skriv til kontakt@energitjekket.dk.'; });
  });
  show(0);
})();