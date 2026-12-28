/* A job's own page: the replay, and which AI you use. Without JavaScript every part stays visible and readable. */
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

/* which AI: a link to open, a way to keep the job, and help. Never needed for copy and paste. */
var kind=$('#kind'),picks=$$('.pick');
function ai(id){
  var gpt=id.indexOf('chatgpt')===0;
  picks.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-pid')===id||(gpt&&b.getAttribute('data-ai')==='chatgpt'))});
  kind.hidden=!gpt;
  $$('.keep').forEach(function(k){k.hidden=k.getAttribute('data-pid')!==id});
}
picks.forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-pid')||'chatgpt';ai(id);if(id!=='chatgpt')store.set('ai',id)})});
var known=store.get('ai');if(known&&picks.some(function(b){return b.getAttribute('data-pid')===known}))ai(known);

/* "Stuck?" links open their list */
$$('[data-open]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var d=$(a.getAttribute('href'));if(d){d.open=true;d.scrollIntoView({block:'nearest'})}})});
})();
