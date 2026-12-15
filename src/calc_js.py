# v7: beregner til /beregner/ (ren JS, ingen cookies, ingen netværkskald, intet gemmes; knapper med data-set udfylder et felt)
CALC_JS = r"""(function(){
function n(f,k){var x=parseFloat(f.elements[k].value);return isFinite(x)?x:0}
function kr(x){return Math.round(x).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kr.'}
function yrs(x){if(!isFinite(x)||x<=0)return 'tjener sig ikke hjem med disse tal';if(x>40)return 'over 40 år';return (Math.round(x*10)/10).toString().replace('.',',')+' år'}
function out(f,k,t){var el=f.querySelector('[data-o="'+k+'"]');if(el)el.textContent=t}
function sol(f){
 var kwp=n(f,'kwp'),pris=n(f,'pris'),prod=n(f,'prod')*kwp,eg=n(f,'eg')/100,p1=n(f,'p1'),p2=n(f,'p2'),salg=n(f,'salg'),aar=n(f,'aar'),drift=n(f,'drift');
 var selv=prod*eg,solgt=prod-selv,g1=selv*p1+solgt*salg-drift,g2=selv*p2+solgt*salg-drift;
 var rest=pris,y=0;for(var i=0;i<60&&rest>0;i++){var g=i<aar?g1:g2;if(g<=0){y=Infinity;break}if(rest<=g){y+=rest/g;rest=0}else{rest-=g;y+=1}}
 if(rest>0)y=Infinity;var tot=0;for(var j=0;j<25;j++)tot+=(j<aar?g1:g2);
 out(f,'prod',Math.round(prod).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kWh');out(f,'g1',kr(g1));out(f,'g2',kr(g2));out(f,'tb',yrs(y));out(f,'tot',kr(tot-pris));
}
function vp(f){
 var beh=n(f,'beh'),scop=n(f,'scop')||1,el=n(f,'el'),pris=n(f,'pris'),tils=f.elements['tils'].checked?n(f,'tilsk'):0,old=n(f,'old'),serv=n(f,'serv');
 var drift=beh/scop*el+serv,spar=old-drift,net=pris-tils;
 out(f,'kwh',Math.round(beh/scop).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kWh');out(f,'drift',kr(drift));out(f,'spar',kr(spar));out(f,'net',kr(net));out(f,'tb',spar>0?yrs(net/spar):'tjener sig ikke hjem med disse tal');
}
document.querySelectorAll('form.calc').forEach(function(f){
 if(f.dataset.k!=='sol'&&f.dataset.k!=='vp') return;
 var run=function(){f.dataset.k==='sol'?sol(f):vp(f)};
 f.addEventListener('input',run);f.addEventListener('change',function(e){if(e.target.name==='kilde'&&e.target.value){f.elements['old'].value=e.target.value}run()});
 f.addEventListener('submit',function(e){e.preventDefault();run()});
 f.addEventListener('reset',function(){setTimeout(run,0)});
 [].slice.call(f.querySelectorAll('[data-set]')).forEach(function(b){b.addEventListener('click',function(){var el=f.elements[b.getAttribute('data-set')];if(el){el.value=b.getAttribute('data-v');run()}})});
 run();
});
})();"""

# 15/12 2026: elbil-beregnere (behov + km-pris). Samme regler: ingen cookies, ingen netværk, intet gemmes.
ELBIL_CALC_JS = r"""(function(){
function n(f,k){var x=parseFloat(f.elements[k].value);return isFinite(x)?x:0}
function kr(x){return (Math.round(x*100)/100).toFixed(2).replace('.',',').replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kr.'}
function kra(x){return Math.round(x).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kr.'}
function out(f,k,t){var el=f.querySelector('[data-o="'+k+'"]');if(el)el.textContent=t}
function behov(f){
 var km=n(f,'km'),hjem=n(f,'hjem'),aar=n(f,'aar'),bolig=f.elements.bolig.value,park=f.elements.parkering.value,model=f.elements.model.value;
 var kwh=Math.round(km*20/100);
 out(f,'kwh',kwh.toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kWh');
 var type,why;
 if(park==='nej'||bolig==='leje'||bolig==='andel'){
  type='Afklar parkering og accept først';
  why='Fast ladeboks kræver typisk privat plads og skriftlig accept i leje-/andelsbolig. Overvej offentlig opladning eller foreningens fællesløsning, indtil det er på plads.';
 } else if(hjem<50){
  type='Abonnement med offentlig opladning';
  why='Du lader under halvdelen hjemme. Et abonnement med offentlig opladning (FDM nævner eksempler omkring 799 kr./md.) kan samle hjemme og farten – tjek totalen.';
 } else if(model==='leje'||(model==='aaben'&&aar<4)){
  type='Leje eller køb med service';
  why='Lav opstart og service i månedsprisen passer, hvis du flytter inden ca. 3–4 år. Hos OK indhenter køb typisk leje efter ca. 42 mdr. på faste udgifter.';
 } else {
  type='Køb uden abonnement (eller med lav service)';
  why='Høj hjemmeandel og flere år i boligen. I 2026–2027 er elafgiften 0,8 øre/kWh, så refusion næsten uden værdi – køb uden dyr serviceaftale er ofte billigst.';
 }
 out(f,'type',type);out(f,'why',why);
 console.log('[elbil-behov]',{km:km,hjem:hjem,aar:aar,bolig:bolig,park:park,model:model,kwh:kwh,type:type});
}
function kmpris(f){
 var km=n(f,'km'),ef=n(f,'el_forbrug'),ep=n(f,'elpris'),dp=n(f,'dieselpris'),df=n(f,'diesel_forbrug'),bp=n(f,'benzinpris'),bf=n(f,'benzin_forbrug');
 var elKm=(ef/100)*ep, diKm=(df/100)*dp, beKm=(bf/100)*bp;
 out(f,'el_km',kr(elKm)+'/km');out(f,'di_km',kr(diKm)+'/km');out(f,'be_km',kr(beKm)+'/km');
 out(f,'el_aar',kra(elKm*km));out(f,'di_aar',kra(diKm*km));out(f,'be_aar',kra(beKm*km));
 console.log('[elbil-km]',{km:km,elKm:elKm,diKm:diKm,beKm:beKm,omraade:f.elements.omraade?f.elements.omraade.value:''});
}
function setElFromArea(f){
 var el=f.elements.elpris, area=f.elements.omraade; if(!el||!area) return;
 var v=el.getAttribute('data-day-'+area.value); if(v){ el.value=v; console.log('[elbil-km] sat dagspris',area.value,v); }
}
document.querySelectorAll('form.calc').forEach(function(f){
 if(f.dataset.k!=='elbil-behov'&&f.dataset.k!=='elbil-km') return;
 var run=function(){f.dataset.k==='elbil-behov'?behov(f):kmpris(f)};
 f.addEventListener('input',run);
 f.addEventListener('change',function(e){ if(f.dataset.k==='elbil-km'&&e.target&&e.target.name==='omraade') setElFromArea(f); run(); });
 f.addEventListener('submit',function(e){e.preventDefault();run()});
 f.addEventListener('reset',function(){setTimeout(function(){ if(f.dataset.k==='elbil-km'){ if(f.elements.omraade) f.elements.omraade.value='DK1'; setElFromArea(f);} run(); },0)});
 [].slice.call(f.querySelectorAll('[data-set]')).forEach(function(b){b.addEventListener('click',function(){
  var el=f.elements[b.getAttribute('data-set')]; if(!el) return;
  el.value=b.getAttribute('data-v');
  var a=b.getAttribute('data-area'); if(a&&f.elements.omraade) f.elements.omraade.value=a;
  console.log('[elbil-km] chip',b.getAttribute('data-set'),el.value,a||'');
  run();
 })});
 run();
});
})();"""
