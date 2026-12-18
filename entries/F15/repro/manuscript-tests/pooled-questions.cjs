"use strict";
let comps=0,decodes=0,ranks=0,covers=0,glues=0,channels=0;
function ok(u){if(!u)throw Error("check failed")}
const pc=x=>x?1+pc(x&(x-1)):0;
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
for(let n=1;n<=5;n++){
 let k=1<<n;
 for(let a=0;a<k;a++)for(let b=0;b<k;b++){
 let H=x=>(pc(x&a)&1)+2*(pc(x&b)&1);
 let D=list(4,()=>null);
 for(let x=0;x<k;x++)if(D[H(x)]===null||pc(x)<pc(D[H(x)]))D[H(x)]=x;
 for(let x=0;x<k;x++){
 let d=D[H(x)];ok(pc(d)<=pc(x)&&H(d)===H(x));ranks++;
 for(let r=0;r<k;r++){ok(((r^D[H(x^r)^H(r)])===(x^r))===(x===d));decodes++}
 }
 for(let x=0;x<k;x++)for(let y=0;y<k;y++)if(x!==y&&H(x)===H(y))comps++
 }}
let exact=0;for(let n=1;n<=5;n++)exact+=(1<<n)**3*((1<<n)-1)/4;ok(comps===exact);
// Erasure and symmetric observations of a non-uniform sign.
for(let s=2;s<=42;s++)for(let h=1;h<s;h++)for(let v=0;v<=s;v++){
 let mu=(2*h-s)/s,t=v/s,post=0;
 for(let z of [-1,1]){let y=(1+mu)*(1+t*z)/4,n=(1-mu)*(1-t*z)/4;post+=(y-n)**2/(y+n)}
 ok(post-mu*mu<=t*t*(1-mu*mu)+1e-10);channels++}
// Binomial tail change by explicit convolution.
for(let n=1;n<=72;n++)for(let a=1;a<=20;a++){
 let p=.5+a/42;
 let v=[1];for(let i=1;i<n;i++)v=list(i+1,j=>(v[j]||0)*(1-p)+(v[j-1]||0)*p);
 let m=v.indexOf(Math.max(...v));
 let tail=q=>list(n+1,j=>(v[j]||0)*(1-q)+(v[j-1]||0)*q).slice(m+1).reduce((x,y)=>x+y,0);
 ok(tail(p)-tail(.5)+1e-10>=(2*p-1)/(8*Math.sqrt(n+1)));covers++}
// Couple arbitrary binary marginals to a four-outcome distribution.
for(let x=0;x<=7;x++)for(let y=0;y<=7-x;y++)for(let z=0;z<=7-x-y;z++)
for(let a=0;a<=7;a++)for(let b=0;b<=7;b++){
 let P=[x,y,z,7-x-y-z].map(x=>x/7),D=[0,0,0,0];
 let p=P[2]+P[3],q=P[1]+P[3];
 let flip=(i,p,a)=>a>=p?(i||p>=1?1:(a-p)/(1-p)):(i?a/p:0);
 for(let r=0;r<4;r++)if(P[r]){
 let l=flip(r>>1,p,a/7),t=flip(r&1,q,b/7);
 for(let s=0;s<4;s++)D[s]+=P[r]*(s>>1?l:1-l)*(s&1?t:1-t)}
 ok(Math.abs(D[2]+D[3]-a/7)+Math.abs(D[1]+D[3]-b/7)<1e-9);
 ok(D.reduce((u,d,i)=>u+Math.abs(d-P[i]),0)<=2*(Math.abs(a/7-p)+Math.abs(b/7-q))+1e-9);glues++}
console.log(JSON.stringify({decodes,ranks,comps,channels,covers,glues}));
