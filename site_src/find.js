/* The search on the All jobs page. The same rules as Skill Scout (scout/scripts/find.py): the same words are left out, joined and weighed.
   tests/test_home.py checks both give the same first job. */
function swFind(query,data){
  var K1=1.4,B=0.75,stop={},docs=data.docs,n=docs.length,df={},len=[],sum=0;
  data.stop.forEach(function(w){stop[w]=1});
  var has=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};
  var toks=function(s){return ((s||'').toLowerCase().replace(/a\/b/g,'ab').match(/[a-z0-9]+/g)||[]).filter(function(t){return t.length>1&&!has(stop,t)})};
  var stem=function(t){var suf=['ing','ers','er','ed','es','s'];for(var i=0;i<suf.length;i++){var s=suf[i];if(t.slice(-s.length)===s&&t.length-s.length>=4)return t.slice(0,-s.length)}return t};
  var raw=toks(query),base=raw.map(stem),q=[];
  raw.forEach(function(t){q.push([stem(t),1]);if(has(data.syn,t))data.syn[t].split(' ').forEach(function(x){q.push([stem(x),0.35])})});
  docs.forEach(function(d,i){var l=0,seen={},t;for(t in d[3]){l+=d[3][t];seen[t]=1}d[2].forEach(function(x){seen[x]=1});for(t in seen)df[t]=(has(df,t)?df[t]:0)+1;len[i]=l;sum+=l});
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
  jobs.sort(function(a,b){return b.score-a.score});
  return {jobs:jobs.filter(function(j){return j.score>=jobs[0].score*0.6}),near:near&&near.group};
}
if(typeof module!=='undefined')module.exports=swFind;
