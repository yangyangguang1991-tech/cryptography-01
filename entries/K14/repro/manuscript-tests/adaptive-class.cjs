"use strict"
const ok=(x,s)=>{if(!x)throw Error(s)}
const C=[1,1,-1,-1],H=[0,0,1,-1],L=[1,-1,0,0]
const terms=[Array(4).fill(1),C,L,H]
const signs=[1,-1]
const alpha=(x,y)=>x<2&&y<2?(-1)**(x+y):H[Math.max(x,y)]
const raw=[]
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let c=C[i]*C[j],m=c<0?1:i<2?1:i===j?2:0
 if(m)raw.push({i,j,m,c,h:alpha(i,j)})
}
const states=[
 raw.filter(a=>a.c<0&&a.i<2),
 raw.filter(a=>a.c<0&&a.i>=2),
 raw,...signs.map(h=>raw.filter(a=>a.h===h))
]
let checks=0,tests=0
for(let t=0;t<5;t++)for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let s=0,m=0
 for(let a of states[t]){m+=a.m;s+=a.m*terms[i][a.i]*terms[j][a.j]}
 let h=t===3?1:-1
 let u=k=>k===0?1:k===1&&t<2?(t===0?1:-1):k===3&&t>2?h/2:0
 let pred=u(i)*u(j)*(j===1?-1:1)+(i===3&&j===3&&t===2?0.25:i===2&&j===2&&t>2?h/4:0)
 ok(s===pred*m,"local table");checks++
}
function visit(n,path,f){if(path.length===n)return f(path)
 for(let s=0;s<5;s++)visit(n,path.concat(s),f)}
let dpCounts=[]
for(let n=2;n<=4;n++){
 let zeros=0,nonzeros=0
 const rule=w=>w.reduce((r,i)=>r*H[i],1)+w.reduce((r,i,j)=>r+L[i]*w.reduce((p,t,k)=>k===j?p:p*C[t],1),0)
 function check(path){
  let sf=0,sg=0,sfg=0,m=0
  function walk(j,u,v,mass){
   if(j===n){let f=rule(u),g=rule(v);m+=mass;sf+=mass*f;sg+=mass*g;sfg+=mass*f*g;return}
   for(let a of states[path[j]])walk(j+1,u.concat(a.i),v.concat(a.j),mass*a.m)
  }
  walk(0,[],[],1)
  let count=path.filter(s=>s>=2).length
  let predicted=count===n?path.includes(2):count===1&&path.some(s=>s>2)
  ok((sfg*m!==sf*sg)===predicted,"adaptive signs")
  if(predicted)nonzeros++;else zeros++
 }
 visit(n,[],check);dpCounts.push({n,zeros,nonzeros})
}
let seed=7301
const rand=n=>((seed=(1664525*seed+1013904223)>>>0)>>>10)%n
for(let b=1;b<=8;b++)for(let k=0;k<500;k++){
 let all=(1<<b)-1,rs=Array.from({length:20},()=>{let v=rand(1<<b),a=rand(1<<b)&~v,c=rand(1<<b)&~v;return [v,a&c,a^c]})
 let i=all,old
 do{old=i;for(let [v,p,e] of rs)if(!v&&!(i&e))i&=~p}while(old!==i)
 let feasible=j=>rs.every(([v,p,e])=>v?j&(v|e):!(j&p)||j&e)
 let any=false
 for(let j=0;j<=all;j++)if(feasible(j)){ok(!(j&~i),"maximal");any=true}
 ok(feasible(i)===any,"deletion");tests++
}
console.log(JSON.stringify({checks,tests,dpCounts}))
