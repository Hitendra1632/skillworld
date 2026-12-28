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

var fan=$('#fan');if(!fan)return;

/* links that used to point at parts of the old home page */
var h=location.hash,mine={'':1,'#job':1,'#ai':1,'#go':1,'#main':1,'#choose':1,'#see':1,'#start':1,'#goals':1,'#source':1};
if(!mine[h]||/[?&]g=/.test(location.search)){location.replace('browse.html'+location.search+h);return}

var tb=$('#theme'),root=document.documentElement,body=document.body;
if(tb)tb.addEventListener('click',function(){var d=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',d);store.set('theme',d)});

var cards=$$('.card',fan),others=JSON.parse($('#jobs').textContent),start=$('#start');
var urls={claude:'https://claude.ai/new',gemini:'https://gemini.google.com/app','chatgpt-work':'https://chatgpt.com/','chatgpt-personal':'https://chatgpt.com/'};
var asked=function(){return (/[?&]job=([a-z0-9-]+)/.exec(location.search)||[])[1]||''};
var card=function(j){return cards.filter(function(c){return c.getAttribute('data-job')===j})[0]};
var has=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};
var first=cards[0].getAttribute('data-job'),job=first;

/* the gold line runs from the chosen card down into the next section */
function thread(i){
  var x=640+1330*Math.sin((i-3.5)*5.62*Math.PI/180);
  $('#thread').setAttribute('d','M'+x.toFixed(1)+' 0V204Q'+x.toFixed(1)+' 222 '+(x-18).toFixed(1)+' 222H104Q84 222 84 242V326');
}
/* a job without a card takes the shared block: its name, its words, its first question */
function fill(j){
  var o=others[j],g=$('.jobgo[data-for="any"]'),t=$('textarea',g),b=$('[data-paste]',g);
  $('.jn',g).textContent=o.n;$('.first .ui',g).textContent=o.q;$('.seeit',g).href='autopilots/'+j+'/';$('.codenote',g).hidden=!o.code;
  t.value='';b.disabled=true;b.textContent='Getting the words…';
  fetch('downloads/simple/'+j+'.txt').then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(x){if(job!==j)return;t.value=x;b.disabled=false;b.textContent='Copy the words'})
    .catch(function(){if(job===j)b.textContent='Could not get the words. Reload the page.'});
}
function choose(j){
  var c=card(j);if(!c&&!has(others,j)){j=first;c=cards[0]}
  job=j;body.classList.toggle('other',!c);
  cards.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
  $$('[data-for]').forEach(function(p){p.classList.toggle('on',p.getAttribute('data-for')===(c?j:'any'))});
  if(c)thread(cards.indexOf(c));else fill(j);
  $$('.gbtn[data-paste]').forEach(function(b){if(!b.disabled)b.textContent='Copy the words'});
  $$('.keep a[data-file]').forEach(function(a){a.href='downloads/simple/'+j+'.zip';a.closest('details').hidden=!!(others[j]&&!others[j].up)});
}
var small=window.matchMedia('(max-width:1000px)'),calm=window.matchMedia('(prefers-reduced-motion:reduce)');
function go(el){el.scrollIntoView({behavior:calm.matches?'auto':'smooth',block:'start'})}
function toStart(){go(start);$('h2',start).focus({preventScroll:true})}
cards.forEach(function(c){c.addEventListener('click',function(){
  choose(c.getAttribute('data-job'));history.replaceState(null,'','?job='+job);
  $('#chosen').textContent=$('strong',c).textContent+' chosen. The whole path is below.';
  if(small.matches)go($('#see'));   /* the path is far below the cards on a phone */
})});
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

choose(asked()||first);
if(h==='#ai'||h==='#go'||(asked()&&!card(job)))toStart();
window.addEventListener('popstate',function(){choose(asked()||first)});
})();
