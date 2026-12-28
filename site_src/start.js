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

/* All jobs: the map, the group names and the search choose which jobs are shown */
var mapwrap=$('#mapwrap');
if(mapwrap){
  var gsay=$('#said'),hits=$('#hits');
  var middle=function(g){var t=$('.tag-btn[data-group="'+g+'"]');if(t&&mapwrap.scrollWidth>mapwrap.clientWidth+4)mapwrap.scrollLeft=t.offsetLeft-mapwrap.clientWidth/2};
  var group=function(g){
    if(!$('.group[data-group="'+g+'"]'))return;
    $$('[data-group]').forEach(function(x){var on=x.getAttribute('data-group')===g;if(x.classList.contains('group'))x.classList.toggle('on',on);else x.setAttribute('aria-pressed',on)});
    $$('.place').forEach(function(p){p.classList.toggle('on',p.getAttribute('data-place')===g)});
    middle(g);
  };
  var pickGroup=function(g){hits.hidden=true;gsay.textContent='';group(g);history.replaceState(null,'','#g-'+g);var t=$('.group.on h2');$('#said').textContent='Showing: '+t.textContent};
  $$('button[data-group]').forEach(function(b){b.addEventListener('click',function(){pickGroup(b.getAttribute('data-group'))})});
  $$('.place').forEach(function(p){p.addEventListener('click',function(){pickGroup(p.getAttribute('data-place'))})});
  var words=JSON.parse($('#search').textContent);
  $('#ask').addEventListener('submit',function(e){
    e.preventDefault();
    var q=$('#goal').value,r=swFind(q,words),ul=$('ul',hits);
    ul.textContent='';hits.hidden=!r.jobs.length;
    if(!q.trim()){gsay.textContent='Type a few words first.';return}
    r.jobs.slice(0,5).forEach(function(j){var li=$('.group li[data-slug="'+j.slug+'"]');if(li)ul.appendChild(li.cloneNode(true))});
    var name=function(g){return $('.group[data-group="'+g+'"] h2').textContent};
    if(r.jobs.length){group(r.jobs[0].group);gsay.textContent=(ul.children.length===1?'One job fits':ul.children.length+' jobs fit')+', listed below.';go($('#list'));$('h2',hits).focus({preventScroll:true})}
    else if(r.near){group(r.near);gsay.textContent='No job fits that yet. The closest group is “'+name(r.near)+'”, shown below.'}
    else gsay.textContent='No job fits that yet. Try other words, or tap a place on the map.';
  });
  group((/^#g-([a-z]+)$/.exec(location.hash)||[])[1]||$('.group.on').getAttribute('data-group'));
}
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

/* the home page */
var fan=$('#fan');if(!fan)return;

/* links that used to point at parts of the old home page */
var h=location.hash,mine={'':1,'#job':1,'#ai':1,'#go':1,'#main':1,'#choose':1,'#see':1,'#start':1,'#goals':1,'#source':1};
if(!mine[h]||/[?&]g=/.test(location.search)){location.replace('browse.html'+location.search+h);return}


var cards=$$('.card',fan),others=JSON.parse($('#jobs').textContent);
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
cards.forEach(function(c){c.addEventListener('click',function(){
  choose(c.getAttribute('data-job'));history.replaceState(null,'','?job='+job);
  $('#chosen').textContent=$('strong',c).textContent+' chosen. The whole path is below.';
  if(small.matches)go($('#see'));   /* the path is far below the cards on a phone */
})});
choose(asked()||first);
if(h==='#ai'||h==='#go'||(asked()&&!card(job)))toStart();
window.addEventListener('popstate',function(){choose(asked()||first)});
})();
