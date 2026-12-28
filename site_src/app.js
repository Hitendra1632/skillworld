(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var root=document.documentElement;

/* theme toggle */
var tb=$('#theme');
if(tb)tb.addEventListener('click',function(){var d=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',d);try{localStorage.setItem('theme',d)}catch(e){}});

/* tabs (keyboard accessible) */
$$('.tabs').forEach(function(list){
  var tabs=$$('[role=tab]',list),box=list.parentNode;
  function pick(t){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;var p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!on})}
  tabs.forEach(function(t,i){t.addEventListener('click',function(){pick(t)});
    t.addEventListener('keydown',function(e){var n=e.key==='ArrowRight'?i+1:e.key==='ArrowLeft'?i-1:-1;if(n>=0){n=(n+tabs.length)%tabs.length;tabs[n].focus();pick(tabs[n]);e.preventDefault()}})});
});

/* copy + download micro-animations */
var CHECK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function flash(b,label){var old=b.innerHTML;b.classList.add('done');b.innerHTML=CHECK+'<span>'+label+'</span>';setTimeout(function(){b.classList.remove('done');b.innerHTML=old},1800)}
document.addEventListener('click',function(e){
  var c=e.target.closest('[data-copy]');
  if(c){var t=c.getAttribute('data-copy');(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).catch(function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy')}catch(x){}a.remove()});flash(c,'Copied');return}
  var d=e.target.closest('[data-dl]');if(d&&!d.classList.contains('done'))flash(d,'Downloading');
});

/* a link into a folded block opens it */
function unfold(){var t=location.hash&&document.getElementById(location.hash.slice(1));if(!t)return;var d=t.querySelector('details.fold')||t.closest('details');if(d&&!d.open){d.open=true;t.scrollIntoView({behavior:'instant'})}}
addEventListener('hashchange',unfold);unfold();

/* browse page as a flow: one view at a time, then area, then job, then three steps to start it */
(function(){if(!$('.areas'))return;
  var VIEW={workflows:'workflows',browse:'skills',list:'skills',install:'help',why:'help',how:'help',yours:'help',scout:'help','how-we-rank':'help'};
  $$('#main>section').forEach(function(s){s.setAttribute('data-in',VIEW[s.id]||'jobs')});
  document.body.classList.add('app');
  var q=$('#q');
  function route(){var h=location.hash.slice(1),t=h&&document.getElementById(h);
    var view=VIEW[h]||(!h&&/[?&]g=/.test(location.search)?'skills':'jobs'),area=t&&t.classList.contains('sec')?h:'';
    document.body.setAttribute('data-view',view);document.body.classList.toggle('in-area',!!area);
    $$('#rgrid .sec').forEach(function(s){s.classList.toggle('on',s.id===area)});
    $$('.views a').forEach(function(a){if(a.getAttribute('data-view')===view)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
    var fold=t&&t.querySelector('details.fold');
    if(fold){fold.open=true;t.scrollIntoView({behavior:'instant'})}else if(h&&h!=='list')scrollTo({top:0,behavior:'instant'});
    q.placeholder=view==='skills'?'Search the single skills':'What job do you want done?'}
  /* the "also in single skills" link keeps the search; every other move starts clean */
  var keep=false;
  function clear(){if(q.value){q.value='';q.dispatchEvent(new Event('input'))}}
  $('#also').addEventListener('click',function(e){if(e.target.closest('a'))keep=true});
  addEventListener('hashchange',function(){if(!keep)clear();keep=false;route()});route();
  $$('.views a').forEach(function(a){a.addEventListener('click',function(){if(a.hash===location.hash)clear()})});
  q.addEventListener('input',function(){document.body.classList.toggle('searching',!!q.value.trim())});
  $$('#rgrid .sec').forEach(function(s){var a=document.createElement('a');a.className='back';a.href='#autopilots';a.textContent='← All areas';s.insertBefore(a,s.firstChild)});

  var dlg=document.createElement('dialog');dlg.className='startbox';document.body.appendChild(dlg);
  function esc(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function open(row){var a=$('h3 a',row),text=$('[data-copy]',row).getAttribute('data-copy'),gets=$('.gets',row).textContent.replace(/^You get:\s*/,'');
    dlg.innerHTML='<form method="dialog"><button class="x" aria-label="Close">×</button></form><h2>'+esc(a.firstChild.textContent)+'</h2><p>'+esc($('.one',row).textContent)+'</p>'+
      '<ol><li><b>Copy the message</b><button type="button" class="btn" data-copy="'+esc(text)+'"><span>Copy</span></button></li>'+
      '<li><b>Paste it into your AI</b><span class="ais"><a href="https://claude.ai/new" target="_blank" rel="noopener">Claude</a><a href="https://chatgpt.com/" target="_blank" rel="noopener">ChatGPT</a><a href="https://gemini.google.com/app" target="_blank" rel="noopener">Gemini</a></span><small>It needs to be able to open links.</small></li>'+
      '<li><b>Answer its questions</b><small>You get: '+esc(gets)+'</small></li></ol><a href="'+esc(a.getAttribute('href'))+'">See every step and an example</a>';
    dlg.showModal()}
  $$('#rgrid .rc.row').forEach(function(row){var b=document.createElement('button');b.type='button';b.className='go';b.textContent='Start';b.setAttribute('aria-label','Start: '+$('h3 a',row).textContent);row.appendChild(b)});
  $('#rgrid').addEventListener('click',function(e){var hit=e.target.closest('.go,.rc.row h3 a');if(!hit||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();open(hit.closest('.rc'))});
  dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});
})();

/* home: search, filters, sort */
var grid=$('#grid');if(!grid)return;
var cards=$$('.sk',grid),data=null,state={q:'',g:'',v:'',lim:24,sig:''},PAGE=24;
var SYN={cover:'resume career job application',letter:'resume career job writing',resume:'cv career job portfolio',cv:'resume career portfolio',slides:'pptx presentation deck powerpoint',slide:'pptx presentation deck powerpoint',presentation:'pptx slides deck',deck:'pptx slides presentation',spreadsheet:'xlsx excel data csv',spreadsheets:'xlsx excel data csv',analyse:'analyze analysis data',analyze:'analysis data statistics',excel:'xlsx spreadsheet',word:'docx document',pdf:'document pdf forms',contract:'legal nda agreement terms',contracts:'legal nda agreement terms',lawyer:'legal contract',legal:'contract nda privacy',trip:'travel itinerary plan',travel:'trip itinerary planning',website:'landing page web frontend seo',ads:'advertising marketing creative copy',email:'newsletter copywriting marketing',blog:'writing seo content',video:'media editing film',image:'media design graphics',teacher:'education lesson course syllabus',lesson:'education teaching course',job:'career resume interview',money:'finance budget accounting',invoice:'finance accounting'};
var STOP={make:1,using:1,use:1,a:1,an:1,the:1,to:1,my:1,for:1,of:1,and:1,in:1,on:1,with:1,i:1,me:1,want:1,get:1,better:1,at:1,how:1,do:1,is:1,it:1,claude:1};
function words(s){return s.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean)}
function lev1(a,b){if(a===b)return true;var la=a.length,lb=b.length;if(Math.abs(la-lb)>1)return false;var i=0;while(i<la&&i<lb&&a[i]===b[i])i++;if(la===lb)return a.slice(i+1)===b.slice(i+1);if(la>lb)return a.slice(i+1)===b.slice(i);return a.slice(i)===b.slice(i+1)}
function scoreSkill(s,qt){var tot=0,hit=0;
  qt.forEach(function(t){var best=0;
    for(var k=0;k<s._n.length;k++){var w=s._n[k];if(w===t)best=Math.max(best,6);else if(w.indexOf(t)===0&&t.length>=2)best=Math.max(best,4);else if(t.length>=4&&lev1(w,t))best=Math.max(best,3)}
    for(var j=0;j<s._h.length;j++){var x=s._h[j];if(x===t)best=Math.max(best,3);else if(x.indexOf(t)===0&&t.length>=3)best=Math.max(best,2);else if(t.length>=5&&lev1(x,t))best=Math.max(best,1)}
    if(best){hit++;tot+=best}});
  return hit?tot*(1+hit/qt.length):0}
function expand(q){var out=[];words(q).forEach(function(w){if(STOP[w])return;out.push({t:w,alts:(SYN[w]||'').split(' ').filter(Boolean)})});return out}
var DF={};
function prep(){data.forEach(function(s){s._n=words(s.name);s._h=words(s.summary+' '+s.vtitle+' '+s.repo+' '+s.who);var seen={};s._n.concat(s._h).forEach(function(w){if(!seen[w]){seen[w]=1;DF[w]=(DF[w]||0)+1}})})}
function idf(t){return Math.log(1+data.length/(1+(DF[t]||0)))}
function apply(){
  var qs=expand(state.q),scores=new Array(data.length),max=0,i;
  if(qs.length){for(i=0;i<data.length;i++){var s=data[i],tot=0,hb=0;
      qs.forEach(function(o){var best=scoreSkill(s,[o.t])*idf(o.t);
        o.alts.forEach(function(x){best+=scoreSkill(s,[x])*idf(x)*.35});
        if(best){tot+=best;hb++}});
      tot*=(0.4+hb/qs.length);
      tot*=1+0.3/Math.max(1,s._n.length);
      scores[i]=tot;if(tot>max)max=tot}}
  var n=0,list=[];
  for(i=0;i<data.length;i++){var s2=data[i],ok=true;
    if(state.g&&s2.g!==state.g)ok=false;
    if(state.v&&s2.v!==state.v)ok=false;
    if(qs.length&&(max===0||scores[i]<max*.45))ok=false;
    cards[i].hidden=!ok;
    if(ok){n++;list.push(i)}}
  list.sort(function(a,b){
    if(qs.length&&scores[a]!==scores[b])return scores[b]-scores[a];
    return a-b});
  var sig=state.q+'|'+state.g+'|'+state.v;if(sig!==state.sig){state.sig=sig;state.lim=PAGE}
  list.forEach(function(idx,pos){cards[idx].style.order=pos;if(pos>=state.lim)cards[idx].hidden=true});
  var shown=Math.min(n,state.lim),mb=$('#more');
  if(mb){mb.hidden=n<=state.lim;mb.textContent='Show '+Math.min(PAGE,n-state.lim)+' more ('+(n-state.lim)+' left)'}
  $('#count').textContent=(n>shown?'Showing '+shown+' of '+n:n)+' skill'+(n===1?'':'s');
  $('#empty').hidden=n!==0;
  var al=$('#also');al.hidden=!state.q||!n;al.innerHTML='Also '+n+' single skill'+(n===1?'':'s')+' for \u201c'+esc(state.q)+'\u201d. <a href="#browse">See '+(n===1?'it':'them')+'</a>';
  var t=$('#listtitle');t.textContent=state.q?'Results for “'+state.q+'”':state.v?(vt[state.v]||'Skills'):state.g?$('.pill[data-g="'+state.g+'"]').getAttribute('data-name'):'All skills';
}
function esc(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function stars(n){return n>=1000?(n/1000).toFixed(1).replace('.0','')+'k':String(n)}
function build(s){var a=document.createElement('article');a.className='sk';
  a.innerHTML=(s.new?'<span class="ribbon">New this week</span>':'')+'<h3><a href="skills/'+esc(s.slug)+'/">'+esc(s.name)+'</a></h3><p>'+esc(s.summary)+'</p><div class="meta"><span class="tag">'+esc(s.vtitle)+'</span><span class="rank">Score '+s.score+'</span><span>'+esc(s.repo)+' \u2605 '+stars(s.stars)+'</span><span>'+esc(s.lic||'see source')+'</span></div><a class="btn ghost" href="skills/'+esc(s.slug)+'/#get">Get this skill</a>';return a}
fetch('skills.json').then(function(r){return r.json()}).then(function(d){data=d;
  var f=document.createDocumentFragment();for(var i=cards.length;i<data.length;i++){var el=build(data[i]);f.appendChild(el);cards.push(el)}grid.appendChild(f);
  prep();if(tg&&$('.pill[data-g="'+tg[1]+'"]')){state.g=tg[1];sync();apply();$('#list').scrollIntoView({behavior:'instant'})}else apply()});

var mo=$('#more');if(mo)mo.addEventListener('click',function(){state.lim+=PAGE;apply()});
var rg=$('#rgrid');
function autopilotFilter(){if(!rg)return;var qs=words(state.q).filter(function(w){return !STOP[w]}),shown=0;
  $$('.rc',rg).forEach(function(c){var t=c.getAttribute('data-t'),ok=qs.every(function(w){if(t.indexOf(w)>-1)return true;var al=(SYN[w]||'').split(' ').filter(Boolean);return al.some(function(x){return t.indexOf(x)>-1})});if(qs.length&&c.hasAttribute('data-dup'))ok=false;c.hidden=!ok;if(ok)shown++;
    var ti=$('h3',c).textContent.toLowerCase(),one=$('.one',c).textContent.toLowerCase();
    c._s=ok?qs.reduce(function(n,w){return n+(ti.indexOf(w)>-1?9:one.indexOf(w)>-1?3:t.indexOf(w)>-1?1:0)},0):-1;c.style.order=qs.length?-c._s:''});
  $$('.sec',rg).forEach(function(s){var top=Math.max.apply(null,$$('.rc',s).map(function(c){return c._s}));s.hidden=qs.length>0&&top<0;s.style.order=qs.length?-top:''});
  $$('[data-hide-search]').forEach(function(x){x.hidden=qs.length>0});
  var re=$('#rempty');if(re)re.hidden=shown!==0||!qs.length}
var q=$('#q');q.addEventListener('input',function(){state.q=q.value.trim();autopilotFilter();$$('.chip').forEach(function(c){c.setAttribute('aria-pressed','false')});if(data)apply()});
$$('.chip').forEach(function(c){c.addEventListener('click',function(){q.value=c.textContent;state.q=c.textContent;autopilotFilter();$$('.chip').forEach(function(x){x.setAttribute('aria-pressed',x===c)});state.g='';state.v='';sync();apply();autopilotFilter();($('#autopilots')||$('#list')).scrollIntoView()})});
var vt={};
function subs(){var box=$('#subs');box.innerHTML='';if(!state.g||!data){box.hidden=true;return}
  var seen={},list=[];data.forEach(function(s){if(s.g===state.g&&!seen[s.v]){seen[s.v]=1;vt[s.v]=s.vtitle;list.push(s.v)}});
  if(list.length<2){box.hidden=true;return}
  var all=document.createElement('button');all.type='button';all.className='pill';all.textContent='Everything';all.setAttribute('aria-pressed',!state.v);all.onclick=function(){state.v='';sync();apply()};box.appendChild(all);
  list.forEach(function(v){var p=document.createElement('button');p.type='button';p.className='pill';p.textContent=vt[v];p.setAttribute('aria-pressed',state.v===v);p.onclick=function(){state.v=state.v===v?'':v;sync();apply()};box.appendChild(p)});
  box.hidden=false}
function sync(){$$('.pill[data-g]').forEach(function(p){p.setAttribute('aria-pressed',p.getAttribute('data-g')===state.g)});subs()}
function pickG(g,scroll){state.g=state.g===g&&g?'':g;state.v='';if(g){state.q='';q.value='';$$('.chip').forEach(function(c){c.setAttribute('aria-pressed','false')})}sync();apply();if(scroll)$('#list').scrollIntoView()}
$$('.pill[data-g]').forEach(function(p){p.addEventListener('click',function(){pickG(p.getAttribute('data-g'),false)})});
var tg=/[?&]g=([a-z]+)/.exec(location.search);

/* path progress is saved in this browser only */
(function(){var KEY='sw-paths';function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}function save(o){try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
  function paint(){var st=load();$$('[data-path]').forEach(function(p){var s=p.getAttribute('data-path'),done=st[s]||[],boxes=p.querySelectorAll('input[data-r]');boxes.forEach(function(i){i.checked=done.indexOf(i.getAttribute('data-r'))>-1});var pr=p.querySelector('.pprog');if(pr)pr.textContent=done.length+' of '+boxes.length+' done'})}
  document.addEventListener('change',function(e){var i=e.target;if(!i.matches||!i.matches('input[data-r]'))return;var p=i.closest('[data-path]'),s=p.getAttribute('data-path'),st=load(),a=st[s]||[],r=i.getAttribute('data-r'),k=a.indexOf(r);if(i.checked&&k<0)a.push(r);if(!i.checked&&k>-1)a.splice(k,1);st[s]=a;save(st);paint()});paint()})();
})();
