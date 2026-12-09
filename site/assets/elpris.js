(function(){
var d=document;
// faner (prisområde): virker for alle .el-tabs; elprissiden skifter også hash
[].slice.call(d.querySelectorAll('.el-tabs')).forEach(function(g){
 var tabs=[].slice.call(g.querySelectorAll('[role=tab]'));
 function sel(a,push){tabs.forEach(function(t){var on=t.getAttribute('data-area')===a;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;var p=d.getElementById(t.getAttribute('aria-controls'));if(p)p.hidden=!on})}
 tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(t.getAttribute('data-area'))});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){var n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];n.focus();sel(n.getAttribute('data-area'))}})});
 if(tabs.length&&tabs[0].id==='tab-dk1'){var h=(location.hash||'').slice(1);sel(h==='dk2'?'dk2':'dk1');window.addEventListener('hashchange',function(){var h=location.hash.slice(1);if(h==='dk1'||h==='dk2')sel(h)})}
});
// "lige nu": marker den aktuelle time og vis dens pris i stedet for dagens gennemsnit
var f=new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Copenhagen',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',hour12:false}).format(new Date());
var day=f.slice(0,10),hh=('0'+parseInt(f.slice(11,13),10)%24).slice(-2),h2=('0'+(parseInt(hh,10)+1)%24).slice(-2);
[].slice.call(d.querySelectorAll('.mbars[data-day="'+day+'"]')).forEach(function(o){
 var li=o.querySelector('li[data-h="'+hh+'"]');if(!li)return;li.classList.add('now');
 var box=o.closest('.mpanel')||o.closest('.meter');if(!box)return;
 var n=box.querySelector('[data-num]'),u=box.querySelector('[data-unit]');if(n){n.textContent=li.getAttribute('data-v')}if(u){u.textContent=u.textContent.replace(', gennemsnit','')}
 var m=o.closest('.meter'),lab=m&&m.querySelector('[data-lab]');if(lab&&!lab.getAttribute('data-done')){lab.textContent=(m.classList.contains('meter-xl')?'Lige nu':'Elprisen lige nu')+', kl. '+hh+'-'+h2+(m.classList.contains('meter-s')?lab.textContent.replace(/^[^,]*/,''):'');lab.setAttribute('data-done','1')}
});
})();