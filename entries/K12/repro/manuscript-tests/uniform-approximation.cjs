"use strict";
const seq=n=>Array.from({length:n},(_,i)=>i);
const sum=a=>a.reduce((x,y)=>x+y,0);
let checks=0,err=0,cases=0;
function eq(x,y){checks++;err=Math.max(err,Math.abs(x-y));if(Math.abs(x-y)>1e-10)throw Error(x+" vs "+y)}
function le(x,y){checks++;if(x>y+1e-10)throw Error(x+" > "+y)}
let seed=13591;function rand(){seed=(Math.imul(seed,1103515245)+12345)>>>0;return seed/4294967296}
const root=Math.sqrt(2),L=[root,-root,0,0],H=[0,0,root,-root],phi=[[1,1,1,1],[1,1,-1,-1],L,H];
for(let x of [1,1.5,2,10,100]){
 let bins=seq(5).map(()=>[]),raw=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let b=(i<2)!==(j<2);
   if(i>=2&&j>=2&&i!==j)continue;
   let h=b?Math.max(i,j)-2:i<2?i^j:i-2;
   let z=b?2+4*i+j:h,m=b?x:i<2?1:2;
   raw.push([i,j,z,m]);
   if(b&&x>1)bins[i<2?0:1].push([i,j,x-1]);
   bins[2].push([i,j,b?.5:m/2]);bins[3+h].push([i,j,b?.5:m/2]);
 }
 for(let b=0;b<5;b++){
   let cells=bins[b],total=sum(cells.map(c=>c[2]));if(!total)continue;
   function E(f){return sum(cells.map(([i,j,m])=>m*f(i,j)))/total}
   let a=[1,b===0?1:b===1?-1:0,0,b>=3?(b===3?1:-1)/root:0],d=a.slice();d[1]*=-1;
   for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     let c=i===j?(b===2&&i===3?.5:b>=3&&i===2?(b===3?.5:-.5):0):0;
     eq(E((u,v)=>phi[i][u]*phi[j][v]),a[i]*d[j]+c);
   }
 }
 const r=2/(x+1),G=[1,1-r,0,r/4],A=[1,1-r,r/4,r/2];
 for(let n=1;n<=7;n++)for(let id=0;id<4**n;id++){
   let a=1,b=1;for(let j=0;j<n;j++){let k=(id>>(2*j))&3;a*=A[k];b*=G[k]}
   le(0,a-b);le(a-b,r/4);
 }
 let table=bins.map(h=>h.map(([i,j,m])=>[i,j,m/(8+8*x)])),pairs=[];
 for(let a of table)for(let b of table){
  if(!a.length||!b.length)continue;
  let ker=a.flatMap(([i,j,p])=>b.map(([u,v,q])=>[4*i+u,4*j+v,p*q]));
  pairs.push([ker,sum(ker.map(c=>c[2]))]);
 }
 let variance=f=>sum(f.map(t=>t*t))/16-(sum(f)/16)**2;
 for(let trial=0;trial<=60;trial++){
  let bits=()=>seq(16).map(i=>trial===0?Number(i<4||i>=8&&i<12):trial%2?rand():Number(rand()<.5));
  let f=bits(),g=bits(),val=0;
  for(let [atoms,m] of pairs){
    let a=0,b=0,c=0;
    for(const [i,j,p] of atoms){a+=p*f[i];b+=p*g[j];c+=p*f[i]*g[j]}
    val+=Math.abs(c-a*b/m);
  }
  le(val,r/4*Math.sqrt(variance(f)*variance(g)));if(!trial)eq(val,r/16);cases++;
 }
 for(let trial=0;trial<100;trial++){
  let theta=seq(18).map(rand),P=seq(4).map(()=>seq(4).map(()=>0));
  for(let [i,j,z,m] of raw)P[i][j]=m*theta[z];
  let rows=P.map(sum),cols=seq(4).map(j=>sum(P.map(t=>t[j]))),mass=sum(rows);
  let dist=sum(P.map((a,i)=>sum(a.map((v,j)=>(i<2)===(j<2)?Math.abs(v-rows[i]*cols[j]/mass):0))));
  le(P[0][0]+P[0][1],dist);
 }
}
console.log(JSON.stringify({checks,cases,err}));
