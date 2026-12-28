/* The search on the All jobs page. The same rules as Skill Scout (scout/scripts/find.py): the same words are left out, joined and weighed.
   tests/test_home.py checks both give the same first job. */
function swFind(query,data,typing){
  var K1=1.4,B=0.75,stop={},docs=data.docs,n=docs.length,df={},len=[],sum=0;
  data.stop.forEach(function(w){stop[w]=1});
  var has=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};
  var toks=function(s){return ((s||'').toLowerCase().replace(/a\/b/g,'ab').match(/[a-z0-9]+/g)||[]).filter(function(t){return t.length>1&&!has(stop,t)})};
  var stem=function(t){var suf=['ing','ers','er','ed','es','s'];for(var i=0;i<suf.length;i++){var s=suf[i];if(t.slice(-s.length)===s&&t.length-s.length>=4)return t.slice(0,-s.length)}return t};
  var raw=toks(query),base=raw.map(stem),q=[];
  raw.forEach(function(t){q.push([stem(t),1]);if(has(data.syn,t))data.syn[t].split(' ').forEach(function(x){q.push([stem(x),0.35])})});
  docs.forEach(function(d,i){var l=0,seen={},t;for(t in d[3]){l+=d[3][t];seen[t]=1}d[2].forEach(function(x){seen[x]=1});for(t in seen)df[t]=(has(df,t)?df[t]:0)+1;len[i]=l;sum+=l});
  /* while typing, the last word counts as the most common word that starts with it */
  if(typing&&base.length&&!has(df,base[base.length-1])&&raw[raw.length-1].length>2){
    var last=raw[raw.length-1],best='';
    for(var word in df)if(word.indexOf(last)===0&&(!best||df[word]>df[best]))best=word;
    if(best){base[base.length-1]=best;q.push([best,1])}
  }
  var avg=sum/Math.max(1,n),idf=function(t){var f=has(df,t)?df[t]:0;return Math.log(1+(n-f+0.5)/(f+0.5))};
  var known=base.filter(function(t){return has(df,t)}),uniq=known.filter(function(t,i){return known.indexOf(t)===i});
  var total=known.reduce(function(a,t){return a+idf(t)},0),jobs=[],near=null;
  docs.forEach(function(d,i){
    var score=0,got=0,hit=0;
    q.forEach(function(p){var tf=has(d[3],p[0])?d[3][p[0]]:0;if(d[2].indexOf(p[0])>-1)tf+=3;if(!tf)return;score+=p[1]*idf(p[0])*(tf*(K1+1))/(tf+K1*(1-B+B*len[i]/avg))});
    uniq.forEach(function(t){if(d[2].indexOf(t)>-1||has(d[3],t)){got+=idf(t);hit++}});
    if(!score)return;
    if(!near||score>near.score)near={score:score,group:d[1]};
    if(!known.length)return;
    var cover=got/total;
    if(cover<0.5||(hit<2&&base.length>1)||(known.length*2<=base.length&&base.length>2))return;
    jobs.push({slug:d[0],group:d[1],score:score*(0.5+cover)});
  });
  /* the search box only: when the strict rules find nothing, one word in a job's own name is enough, also by another everyday word for it */
  if(typing&&!jobs.length){
    var loose=[];raw.forEach(function(t){loose.push(stem(t));[data.means,data.syn].forEach(function(m){if(m&&has(m,t))m[t].split(' ').forEach(function(x){loose.push(stem(x))})})});
    docs.forEach(function(d){var s=0;loose.forEach(function(t,i){if(d[2].indexOf(t)>-1)s+=idf(t)/(1+i*0.1)});if(s)jobs.push({slug:d[0],group:d[1],score:s})});
  }
  /* a job's own name, or a phrase we know means it, comes first */
  if(typing){
    var plain=' '+String(query).toLowerCase().replace(/[\u2019']/g,'').replace(/[^a-z0-9]+/g,' ').trim()+' ';
    docs.forEach(function(d){(d[4]||[]).some(function(p){
      if(plain.indexOf(' '+p+' ')<0)return false;
      var j=jobs.filter(function(x){return x.slug===d[0]})[0];if(!j){j={slug:d[0],group:d[1],score:0};jobs.push(j)}
      j.first=1;return true;
    })});
  }
  jobs.sort(function(a,b){return (b.first||0)-(a.first||0)||b.score-a.score});
  return {jobs:jobs.filter(function(j){return j.first||j.score>=Math.max.apply(null,jobs.map(function(x){return x.score}))*0.6}),near:near&&near.group};
}
if(typeof module!=='undefined')module.exports=swFind;
