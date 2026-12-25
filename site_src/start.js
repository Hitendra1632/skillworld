/* The Start flow (home page) and the replay on autopilot pages. Without JavaScript every part stays visible and readable. */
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

var app=$('.start');if(!app)return;

/* links that used to point at parts of the old home page */
var h=location.hash,mine={'':1,'#job':1,'#ai':1,'#go':1,'#main':1};
if(!mine[h]||/[?&]g=/.test(location.search)){location.replace('browse.html'+location.search+h);return}

var tb=$('#theme'),root=document.documentElement;
if(tb)tb.addEventListener('click',function(){var d=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',d);store.set('theme',d)});

var names={claude:'Claude',gemini:'Gemini','chatgpt-work':'ChatGPT','chatgpt-personal':'ChatGPT',other:'your AI',none:'your AI'};
var urls={claude:'https://claude.ai/new',gemini:'https://gemini.google.com/app','chatgpt-work':'https://chatgpt.com/','chatgpt-personal':'https://chatgpt.com/'};
var job=(/[?&]job=([a-z0-9-]+)/.exec(location.search)||[])[1]||'';
var others=$('#jobs')?JSON.parse($('#jobs').textContent):{};
function known(j){return !!(others[j]||$('.jobgo[data-job="'+j+'"]'))}
/* the shared block takes the name, the message and the file of whichever other job was picked */
function fill(){
  var o=others[job];if(!o)return;
  var g=$('.jobgo[data-job="any"]'),t=$('textarea',g),b=$('[data-paste]',g),want=job;
  $('h2',g).textContent=o.button;$('.lead',g).textContent=o.sentence;$('.codenote',g).hidden=!o.code;
  $('.seeit',g).href='autopilots/'+job+'/';
  $$('a[data-file]',g).forEach(function(a){a.href='downloads/simple/'+job+'.zip';a.closest('details').hidden=!o.upload});
  t.value='';b.disabled=true;b.textContent='Getting the message…';
  fetch('downloads/simple/'+job+'.txt').then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(x){if(job!==want)return;t.value=x;b.disabled=false;b.textContent='Copy the message'})
    .catch(function(){b.textContent='Could not get the message. Reload the page.'});
}
if(job&&!known(job))job='';
var ai=store.get('ai');if(ai&&!names[ai])ai=null;
app.classList.add('js');

function show(screen){
  $$('.screen',app).forEach(function(s){s.hidden=s.id!==screen});
  var t=$('#'+screen+' h1, #'+screen+' h2');
  if(t&&screen!=='job'){t.tabIndex=-1;t.focus({preventScroll:true})}
  window.scrollTo(0,0);
}
function go(){
  var shown=others[job]?'any':job;fill();
  $$('.jobgo',app).forEach(function(g){
    g.hidden=g.getAttribute('data-job')!==shown;
    $$('.keep',g).forEach(function(k){k.hidden=k.getAttribute('data-pid')!==ai});
    $$('.ainame',g).forEach(function(n){n.textContent=names[ai]||'your AI'});
    $$('a.open',g).forEach(function(a){a.hidden=!urls[ai];if(urls[ai]){a.href=urls[ai];a.textContent=' ('+urls[ai].replace('https://','').split('/')[0]+')'}});
  });
  show('go');
}
function route(){
  if(!job)return show('job');
  if(!ai||location.hash==='#ai')return show('ai');
  go();
}
function moveTo(hash){history.pushState(null,'',(job?'?job='+job:location.pathname)+hash);route()}

$$('[data-job].choice',app).forEach(function(c){c.addEventListener('click',function(e){e.preventDefault();job=c.getAttribute('data-job');moveTo(ai?'#go':'#ai')})});
$$('#ai .choice',app).forEach(function(b){b.addEventListener('click',function(){
  if(b.getAttribute('data-ai')==='chatgpt'){$('#kind').hidden=false;$('#kind h3').scrollIntoView({block:'nearest'});return}
  ai=b.getAttribute('data-pid');store.set('ai',ai);$('#kind').hidden=true;moveTo('#go');
})});
$$('[data-back]',app).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();if(a.getAttribute('data-back')==='job'){job='';moveTo('')}else moveTo('#ai')})});
window.addEventListener('popstate',function(){job=(/[?&]job=([a-z0-9-]+)/.exec(location.search)||[])[1]||'';route()});

/* "Or type what you need" */
var need=$('#need');
if(need)need.addEventListener('input',function(){
  var q=need.value.toLowerCase().split(/\s+/).filter(function(w){return w.length>1}),n=0;
  $$('.found li',app).forEach(function(li){var ok=q.length&&n<8&&q.every(function(w){return li.getAttribute('data-t').indexOf(w)>-1});li.hidden=!ok;if(ok)n++});
  $('.none',app).hidden=!q.length||n>0;
});

/* one button: copy the message */
$$('[data-paste]',app).forEach(function(b){b.addEventListener('click',function(){
  var t=$('#'+b.getAttribute('data-paste'));
  function done(){b.textContent='Copied. Now paste it into a new chat.'}
  function byHand(){t.hidden=false;t.focus();t.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}if(ok)done();else b.textContent='Select all the text below and copy it'}
  if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(done,byHand);else byHand();
})});

/* "Stuck?" links open their list */
$$('[data-open]',app).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var d=$(a.getAttribute('href'));if(d){d.open=true;d.scrollIntoView({block:'nearest'})}})});
route();
})();
