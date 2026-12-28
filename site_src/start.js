/* The home page (choose a job, start it) and the replay on job pages. Without JavaScript every part stays visible and readable. */
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var store={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

/* replay */
$$('[data-replay]').forEach(function(box){
  var items=$$('li',box),btn=$('[data-play]',box),step=Math.round(30000/Math.max(items.length,1)),timer=null,at=items.length;
  function label(on){btn.textContent=on?'Pause':(at>=items.length?'Play':'Resume');btn.setAttribute('aria-pressed',on)}
  function stop(){clearInterval(timer);timer=null;label(false)}
  function tick(){if(at<items.length){items[at].classList.remove('wait');at++}if(at>=items.length)stop()}
  btn.addEventListener('click',function(){
    if(timer){stop();return}
    if(at>=items.length){at=0;items.forEach(function(i){i.classList.add('wait')})}
    tick();timer=setInterval(tick,step);label(true);
  });
});

/* light or dark (app.js does it on the pages that have it) */
var root=document.documentElement,body=document.body,tb=$('#theme');
if(tb&&!$('script[src$="app.js"]'))tb.addEventListener('click',function(){var d=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',d);store.set('theme',d)});
var urls={claude:'https://claude.ai/new',gemini:'https://gemini.google.com/app','chatgpt-work':'https://chatgpt.com/','chatgpt-personal':'https://chatgpt.com/'};
var small=window.matchMedia('(max-width:1000px)'),calm=window.matchMedia('(prefers-reduced-motion:reduce)');
function go(el){el.scrollIntoView({behavior:calm.matches?'auto':'smooth',block:'start'})}
function toStart(){var s=$('#start');go(s);$('h2',s).focus({preventScroll:true})}
$$('[data-start]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();toStart()})});

/* one button: copy the words */
$$('[data-paste]').forEach(function(b){b.addEventListener('click',function(){
  var t=$('#'+b.getAttribute('data-paste'));
  function done(){b.textContent='Copied. Now open your AI'}
  function byHand(){t.closest('details').open=true;t.focus();t.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}if(ok)done();else b.textContent='Copy the words below by hand'}
  if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(done,byHand);else byHand();
})});

/* which AI: a link to open, a way to keep the job, and help. Never needed for copy and paste. */
var kind=$('#kind'),picks=$$('.pick');
function ai(id){
  var gpt=id.indexOf('chatgpt')===0;
  picks.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-pid')===id||(gpt&&b.getAttribute('data-ai')==='chatgpt'))});
  kind.hidden=!gpt;
  $$('.keep').forEach(function(k){k.hidden=k.getAttribute('data-pid')!==id});
  var o=$('.openit');o.hidden=!urls[id];if(urls[id])$('a',o).href=urls[id];
}
picks.forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-pid')||'chatgpt';ai(id);if(id!=='chatgpt')store.set('ai',id)})});
var known=store.get('ai');if(known&&picks.some(function(b){return b.getAttribute('data-pid')===known}))ai(known);

/* "Stuck?" links open their list */
$$('[data-open]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var d=$(a.getAttribute('href'));if(d){d.open=true;d.scrollIntoView({block:'nearest'})}})});

/* By company: pick a kind of company, open a stop, or go along the line one stop at a time. Nothing moves by itself. */
$$('.company').forEach(function(c){
  var stops=$$('.stop',c),ride=$('[data-ride]',c),live=$('.watchit [aria-live]',c),cur=0,riding=false;
  function at(n,say){
    cur=n;stops.forEach(function(s,i){s.classList.toggle('now',i===n);s.classList.toggle('past',i<n);$('button',s).setAttribute('aria-expanded',i===n)});
    if(ride)ride.textContent=!riding?'Watch an example, stop by stop':n>=stops.length-1?'Start the line again':'Show the next stop';
    if(say&&live)live.textContent='Stop '+$('.stopinfo h3',stops[n]).textContent;
  }
  stops.forEach(function(s,i){$('button',s).addEventListener('click',function(){riding=true;at(i)})});
  if(ride)ride.addEventListener('click',function(){var n=!riding||cur>=stops.length-1?0:cur+1;riding=true;at(n,true);
    if(window.matchMedia('(max-width:900px)').matches)$('button',stops[n]).scrollIntoView({behavior:calm.matches?'auto':'smooth',block:'center'})});
  at(0);
});
function company(s){
  if(!$('.company[data-company="'+s+'"]'))return;
  $$('[data-pick]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-pick')===s)});
  $$('.company').forEach(function(c){c.classList.toggle('on',c.getAttribute('data-company')===s)});
}
$$('[data-pick]').forEach(function(b){b.addEventListener('click',function(){var s=b.getAttribute('data-pick');company(s);history.replaceState(null,'','#c-'+s);$('.company.on h2').focus({preventScroll:true});if(small.matches)go($('#line'))})});
if($('.company'))company((/^#c-([a-z-]+)$/.exec(location.hash)||[])[1]||'');

/* Bigger goals: who it is for */
$$('[data-who]').forEach(function(b){b.addEventListener('click',function(){
  var w=b.getAttribute('data-who'),n=0;
  $$('[data-who]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  $$('[data-for-who]').forEach(function(g){var ok=!w||g.getAttribute('data-for-who')===w;g.hidden=!ok;if(ok)n++});
  $('#shown').textContent=n+(n===1?' goal':' goals')+' shown.';
})});
})();
