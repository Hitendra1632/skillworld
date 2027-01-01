/* The home page and the list of all jobs: say what you need, see the job, copy the words. Nothing moves by itself.
   Without JavaScript the story, every job and every bigger goal are still there to read and open. */
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var root=document.documentElement,tb=$('#theme');
if(tb&&!$('script[src$="app.js"]'))tb.addEventListener('click',function(){var d=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',d);try{localStorage.setItem('theme',d)}catch(e){}});

/* on a phone, one kind of job at a time */
var tabs=$$('.tabs8 .pill');
function kind(g){tabs.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-g')===g)});$$('.grp').forEach(function(x){x.classList.toggle('on',x.getAttribute('data-g')===g)})}
tabs.forEach(function(b){b.addEventListener('click',function(){kind(b.getAttribute('data-g'))})});
var wanted=/^#g-([a-z]+)$/.exec(location.hash);
if(wanted&&$('#g-'+wanted[1])){kind(wanted[1]);$('#g-'+wanted[1]).scrollIntoView()}

/* copy: the words come from a file, fetched when the person asks for them. If copying is blocked they are shown to select by hand. */
function copy(btn,label,done,words,show){
  btn.disabled=true;
  function end(t){btn.disabled=false;btn.textContent=t}
  function hand(){words().then(function(t){
    /* the words are shown and selected, so the older way to copy can still work where the newer one is blocked */
    var x=show(t),ok=false;try{ok=document.execCommand('copy')}catch(e){}
    if(ok&&x.className==='byhand')x.remove();end(ok?done:'Copy the words below by hand');if(ok)btn.focus();
  },function(){end('Could not get the words. Try again')})}
  var nav=navigator.clipboard;
  if(nav&&nav.write&&window.ClipboardItem){
    /* asked for inside the click, so the browser still allows it when the file arrives */
    try{nav.write([new ClipboardItem({'text/plain':words().then(function(t){return new Blob([t],{type:'text/plain'})})})]).then(function(){end(done)},later);return}catch(e){}
  }
  later();
  function later(){if(nav&&nav.writeText)words().then(function(t){return nav.writeText(t)}).then(function(){end(done)},hand);else hand()}
}
function area(after,text,id){
  var t=document.getElementById(id);
  if(!t){t=document.createElement('textarea');t.id=id;t.className='byhand';t.readOnly=true;t.rows=8;t.setAttribute('aria-label','The words to copy');after.parentNode.insertBefore(t,after.nextSibling)}
  t.value=text;t.focus();t.select();return t;
}

/* a page that shows its own words: copy them from there */
$$('[data-paste]').forEach(function(b){b.addEventListener('click',function(){
  var t=$('#'+b.getAttribute('data-paste'));
  copy(b,'','Copied. Now paste them in your AI',function(){return Promise.resolve(t.value)},function(){t.closest('details').open=true;t.focus();t.select();return t});
})});

/* bigger goals: who they are for, and a company's line opened from an older link */
$$('[data-who]').forEach(function(b){b.addEventListener('click',function(){
  var w=b.getAttribute('data-who'),n=0;
  $$('[data-who]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  $$('[data-for-who]').forEach(function(g){var ok=!w||g.getAttribute('data-for-who')===w;g.hidden=!ok;if(ok)n++});
  $('#shown').textContent=n+(n===1?' goal':' goals')+' shown.';
})});
var line=/^#c-([a-z-]+)$/.exec(location.hash),co=line&&$('#c-'+line[1]);if(co){$('.every',co).open=true;co.scrollIntoView()}
$$('[data-goal]').forEach(function(b){b.addEventListener('click',function(){
  var row=b.closest('.goalrow'),t=$('#goalwords').textContent.replace('{goal}',b.getAttribute('data-goal'));
  copy(b,'','Copied. Paste them in your AI',function(){return Promise.resolve(t)},function(x){return area(row.lastElementChild,x,'hand-goal')});
})});
var more=$('#moregoals');
if(more){
  var rest=$$('.goalrow.rest');rest.forEach(function(r){r.hidden=true});
  more.addEventListener('click',function(){var open=more.getAttribute('aria-expanded')==='true';rest.forEach(function(r){r.hidden=open});more.setAttribute('aria-expanded',!open);more.textContent=open?more.getAttribute('data-all'):'Show fewer';if(!open)$('a',rest[0]).focus()});
}

var box=$('#job');if(!box||!$('#data'))return;

/* links that used to point at parts of an older home page */
var h=location.hash,mine={'':1,'#job':1,'#ai':1,'#go':1,'#main':1,'#how':1,'#jobs':1,'#goals':1,'#file':1,'#need':1,'#see':1,'#start':1,'#choose':1,'#source':1};
if((!mine[h]&&!wanted)||/[?&]g=/.test(location.search)){location.replace('browse.html'+location.search+h);return}

var data=JSON.parse($('#data').textContent),J=data.jobs,G=data.groups,has=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};
var btn=$('#copy'),cur='';
function asked(){return (/[?&]job=([a-z0-9-]+)/.exec(location.search)||[])[1]||''}
function show(s,say){
  var j=J[s];if(!j)return;cur=s;
  $('.area',box).textContent=G[j[0]];$('h2',box).textContent=j[1];$('#takes').textContent=j[2];join(j[6]);
  $$('.try [data-job]').forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-job')===s)});
  var ul=$('ul',box);ul.textContent='';j[3].forEach(function(x){var li=document.createElement('li');li.textContent=x;ul.appendChild(li)});
  $('.asks',box).textContent=j[4];
  var n=$('.nextjob',box),a=$('a',n);n.hidden=!j[5];if(j[5]){a.textContent=J[j[5]][1];a.href='autopilots/'+j[5]+'/';a.setAttribute('data-job',j[5])}
  $('.more a',box).href='autopilots/'+s+'/';
  btn.disabled=false;btn.textContent='Copy the words';var t=$('#hand-job');if(t)t.remove();
  if(say)$('#now').textContent='Showing: '+j[1]+'. You get: '+j[3].join(', ')+'.';
}
/* the skills of this job, as pieces. They start loose and click together once; the stylesheet leaves them still for people who want less movement */
function join(ps){
  var ol=$('.pieces',box),all={},col={},used=0;ol.textContent='';ol.classList.add('apart');
  ps.forEach(function(p,i){
    var li=document.createElement('li'),t=document.createElement('p'),m=document.createElement('small');
    var k0=p[1].length?p[1][0][0]:'';if(!has(col,k0))col[k0]=used++;li.className='c'+col[k0]%5;li.style.setProperty('--i',i);li.style.setProperty('--up',i%2?1:-1);t.textContent=p[0];
    m.appendChild(document.createTextNode(p[1].length>1?'Skills: ':'Skill: '));
    p[1].forEach(function(s,k){var b=document.createElement('b');b.textContent=s[0].replace(/-/g,' ');all[s[0]]=1;var n=p[1].length;if(k)m.appendChild(document.createTextNode(k===n-1?' and ':', '));m.appendChild(b);if(s[1]&&n<3)m.appendChild(document.createTextNode(' by '+s[1]))});
    li.appendChild(t);li.appendChild(m);ol.appendChild(li);
  });
  var n=Object.keys(all).length;$('.made',box).textContent='One autopilot, made of '+n+(n===1?' skill':' skills');
  ol.getBoundingClientRect();setTimeout(function(){ol.classList.remove('apart')},220);
}
function pick(s,far){
  show(s,true);history.replaceState(null,'','?job='+s);
  if(far){box.scrollIntoView({block:'center'});if(box.getBoundingClientRect().top<0)box.scrollIntoView();box.focus({preventScroll:true})}
}
btn.addEventListener('click',function(){
  var s=cur;copy(btn,'','Copied. Now paste them in your AI',function(){return fetch('downloads/simple/'+s+'.txt').then(function(r){if(!r.ok||s!==cur)throw 0;return r.text()})},function(t){return area(btn.nextElementSibling,t,'hand-job')});
});
/* any job on the page fills the box; with a modifier key it opens its own page, as links do */
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('[data-job]');
  if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
  if(!has(J,a.getAttribute('data-job')))return;
  e.preventDefault();pick(a.getAttribute('data-job'),!a.closest('.try'));
});

/* the search */
var need=$('#need'),hits=$('#hits'),said=$('#said');
function look(){
  var q=need.value,r=q.trim().length>1?swFind(q,data.search,true).jobs.slice(0,5):[];
  hits.textContent='';
  r.forEach(function(x){
    var li=document.createElement('li'),b=document.createElement('button'),n=document.createElement('b'),m=document.createElement('span');
    b.type='button';n.textContent=J[x.slug][1];m.textContent=J[x.slug][2];b.appendChild(n);b.appendChild(m);li.appendChild(b);hits.appendChild(li);
    b.addEventListener('click',function(){clear();pick(x.slug,true)});
  });
  said.textContent=q.trim().length>2&&!r.length?'Nothing fits yet. Try other words, or look through all the autopilots below.':'';
  $('#count').textContent=r.length?r.length+(r.length===1?' autopilot fits.':' autopilots fit.')+' Use the arrow keys.':'';
  return r;
}
function clear(){need.value='';look()}
need.addEventListener('input',look);
$('#find').addEventListener('submit',function(e){e.preventDefault();var r=look();if(r.length){clear();pick(r[0].slug,true)}else if(need.value.trim().length<3)need.focus()});
$('#find').addEventListener('keydown',function(e){
  var list=[need].concat($$('button',hits)),i=list.indexOf(document.activeElement);
  if(i<0||list.length<2)return;
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();list[(i+(e.key==='ArrowDown'?1:list.length-1))%list.length].focus()}
  else if(e.key==='Escape'){clear();need.focus()}
});

var start=has(J,asked())?asked():data.first;show(start);
if(asked()&&(h==='#ai'||h==='#go'||h==='#start'))box.scrollIntoView();
})();
