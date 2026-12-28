// Opens each kind of page in a real browser at 360, 720 and 1280 px, light and dark, and prints what is wrong as JSON.
// node tests/look.js <address of the built site> <chrome> <empty folder> [folder for pictures]
// Checks: nothing scrolls sideways, every text has enough contrast, buttons are easy to tap, "Light or dark" works, no script fails.
const {spawn}=require('child_process'),fs=require('fs'),path=require('path');
const [,,BASE,CHROME,TMP,PICS]=process.argv,wait=ms=>new Promise(r=>setTimeout(r,ms));
const site=path.join(__dirname,'..','site'),first=d=>fs.readdirSync(path.join(site,d)).filter(x=>fs.existsSync(path.join(site,d,x,'index.html')))[0];
const PAGES={'home':'','all-jobs':'jobs/','one-job':'autopilots/find-a-job/','code-job':'autopilots/bug-to-fix-with-tests/','film-job':'autopilots/make-a-documentary/','bigger-goals':'goals/','one-goal':'workflows/zero-to-launch/',
  'line-goal':'workflows/run-a-marketing-agency/','companies':'companies/','watch':'watch/','samples':'samples/','one-file':'get/','browse':'browse.html','one-skill':'skills/'+first('skills')+'/'};
const KEEP=['home','all-jobs','one-job','bigger-goals','one-goal','companies','watch','samples','one-file'];
const AUDIT=`(()=>{document.querySelectorAll('details').forEach(d=>{d.open=true});document.querySelectorAll('.keep,#kind').forEach(k=>{k.hidden=false});
function L(c){var m=(c.match(/[\\d.]+/g)||[0,0,0]).map(Number);if(/^color\\(/.test(c))m=m.map((x,i)=>i<3?x*255:x);var a=m.slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)});return [.2126*a[0]+.7152*a[1]+.0722*a[2],m.length>3?m[3]:1]}
function bg(e){while(e){var s=getComputedStyle(e);if(s.backgroundImage.includes('gradient'))return null;var b=L(s.backgroundColor);if(b[1]>.99)return b[0];e=e.parentElement}return 1}
var r=[],D=document.documentElement;if(D.scrollWidth>D.clientWidth)r.push('scrolls sideways: '+D.scrollWidth+' px wide');
document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent||e.closest('svg,[aria-hidden=true],.vh,.skip'))return;if(![...e.childNodes].some(n=>n.nodeType==3&&n.data.trim()))return;
 var s=getComputedStyle(e),b=bg(e),what=e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,20);if(b===null){r.push('gradient: '+what);return}
 var c=L(s.color)[0],q=(Math.max(b,c)+.05)/(Math.min(b,c)+.05);if(q<(parseFloat(s.fontSize)>=24?3:4.5))r.push('contrast '+q.toFixed(2)+': '+what);
 if(!e.closest('.dev,.views')&&document.querySelector('header.p,.bar')&&!document.querySelector('.views')&&parseFloat(s.fontSize)<15.8)r.push('small text '+s.fontSize+': '+what)});
if(document.querySelector('body.plain'))document.querySelectorAll('main button,main a.b,main a.btn,main summary').forEach(e=>{var h=e.getBoundingClientRect().height;if(e.offsetParent&&h&&h<43.5&&!e.closest('.dev'))r.push('hard to tap '+h+': '+e.className+' '+e.textContent.slice(0,20))});
var b=document.querySelector('#theme');if(b){var was=D.getAttribute('data-theme');b.click();if(D.getAttribute('data-theme')===was)r.unshift('the Light or dark button does nothing');b.click()}
return JSON.stringify([...new Set(r)].slice(0,8))})()`;
const chrome=spawn(CHROME,['--headless=new','--disable-gpu','--no-first-run','--no-sandbox','--hide-scrollbars','--remote-debugging-port=0','--user-data-dir='+TMP,'about:blank'],{stdio:'ignore'});
let port='';const found=[];
async function one(name,w,theme){
 const t=await (await fetch('http://127.0.0.1:'+port+'/json/new?about:blank',{method:'PUT'})).json(),ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
 let id=0;const p={},errs=[];ws.onmessage=m=>{const d=JSON.parse(m.data);if(p[d.id]){p[d.id](d.result||d);delete p[d.id]}if(d.method==='Runtime.exceptionThrown')errs.push('script: '+String(d.params.exceptionDetails.exception?.description).slice(0,160))};
 const cmd=(method,params={})=>new Promise(r=>{p[++id]=r;ws.send(JSON.stringify({id,method,params}))}),ev=async e=>(await cmd('Runtime.evaluate',{expression:e,returnByValue:true})).result.value;
 await cmd('Runtime.enable');await cmd('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:theme}]});
 await cmd('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
 await cmd('Page.enable');await cmd('Page.addScriptToEvaluateOnNewDocument',{source:'Storage.prototype.setItem=function(){}'});   // a click on Light or dark must not change the pages opened next
 await cmd('Page.navigate',{url:BASE+PAGES[name]});for(let i=0;i<60&&await ev('document.readyState')!=='complete';i++)await wait(100);await ev('document.fonts.ready.then(()=>1)');await wait(500);
 if(PICS&&KEEP.includes(name)&&w!==720){const h=await ev('document.documentElement.scrollHeight'),r=await cmd('Page.captureScreenshot',{format:'jpeg',quality:70,captureBeyondViewport:true,clip:{x:0,y:0,width:w,height:h,scale:1}});fs.writeFileSync(path.join(PICS,name+'-'+w+'-'+theme+'.jpg'),Buffer.from(r.data,'base64'))}
 if(await ev('document.title')==='')errs.push('did not open');
 const shown=await ev("document.querySelector('#theme')?document.documentElement.getAttribute('data-theme'):''");if(shown&&shown!==theme)errs.push('shows the '+shown+' look');
 JSON.parse(await ev(AUDIT)).concat(errs).forEach(x=>found.push(name+' '+w+' '+theme+': '+x));ws.close();await fetch('http://127.0.0.1:'+port+'/json/close/'+t.id);
}
(async()=>{let code=0;try{
 const f=path.join(TMP,'DevToolsActivePort');for(let i=0;i<80&&!port;i++){await wait(250);if(fs.existsSync(f))port=fs.readFileSync(f,'utf8').split('\n')[0]}
 const jobs=[];for(const n of Object.keys(PAGES))for(const w of [360,720,1280])for(const t of ['light','dark'])jobs.push([n,w,t]);const views=jobs.length;
 await Promise.all([0,1,2,3,4,5].map(async()=>{while(jobs.length)await one(...jobs.shift())}));console.log(JSON.stringify({views,found}))}catch(e){console.error(e);code=1}finally{chrome.kill();process.exitCode=code}})();
