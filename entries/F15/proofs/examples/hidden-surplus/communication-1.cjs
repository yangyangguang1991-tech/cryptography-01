"use strict";
// Standalone Node verification for the sparse-support argument.
// Uses finite exact subset sums and full probability cubes with floating-point arithmetic.
let seed=395737;
const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/2**32);
const integer=n=>Math.floor(n*rand());
const table=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const sum=a=>a.reduce((s,x)=>s+x,0);
const len1=(x,y)=>sum(x.map((u,i)=>Math.abs(u-y[i])));
const pi=(x,w)=>x.map(row=>sum(row.map((a,i)=>a*w[i])));
const pvec=n=>{let x=table(n,()=>0.05+rand());let z=sum(x);return x.map(a=>a/z)};
function list(n,m) {
 const L=[]; for(let x=0;x<2**n;x++) {
  let B=table(n,i=>i).filter(i=>(x>>i)&1);
  if(B.length===m)L.push(B);
 }
 return L;
}
const sign=(v,j)=>((v>>j)&1)?1:-1;
const dot=(x,y)=>sum(x.map((a,i)=>a*y[i]));
const l2sq=(x,y)=>sum(x.map((a,i)=>(a-y[i])**2));
let ntests=0,maxerr=0;
function check(p,reason){if(!p)throw Error(reason);ntests++}
function eq(a,b,reason){let d=Math.abs(a-b)/(1+Math.abs(a)+Math.abs(b));maxerr=Math.max(maxerr,d);check(d<1e-9,reason)}
function weights(L,S) {return L.map(R=>S.every(j=>R.includes(j))?1:0)}
let overlapChecks=0,isometries=0,conditionings=0;
for(let rep=0;rep<200;rep++) {
 const n=8,m=1+integer(4),e=0.15+0.65*rand(),subsets=list(n,m),half=list(n,n/2);
 const count=2+integer(9), d=1+integer(4), signs=()=>table(n,()=>rand()<0.5?-1:1);
 const r=table(count,i=>{
     let J=subsets[integer(subsets.length)],b=m+integer(n/2-m+1);
     let I=J.slice();
     while(I.length<b){let k=integer(n);if(!I.includes(k))I.push(k)}
     return {J,I,u:signs(),A:pvec(d)};
 });
 const s=pvec(count), w=pvec(count);
 const identity=table(n,j=>r.map(t=>+t.J.includes(j)));
 const prob=pi(identity,s),H=table(n,j=>j).filter(j=>prob[j]>.5), D=table(n,j=>j).filter(j=>prob[j]<=.5);
 const sigma=sum(D.map(j=>prob[j]**2));
 const scores=half.map(L=>sum(D.map(j=>prob[j]*(+L.includes(j)-.5))));
 const halfPoster=table(count,i=>{let a=weights(half,r[i].J),t=sum(a);return a.map(v=>v/t)});
 let second=table(n,()=>0), first=table(n,()=>0);
 for(let i=0;i<half.length;i++){
   let mass=s.map((v,l)=>v*halfPoster[l][i]),z=sum(mass);if(z===0)continue;
   let post=pi(identity,mass).map(v=>v/z);
   for(let j=0;j<n;j++){first[j]+=z*post[j];second[j]+=z*post[j]**2;}
 }
 for(let j=0;j<n;j++){
   eq(first[j],prob[j],"posterior martingale");
   check(second[j]-prob[j]**2+1e-10>=.5*prob[j]**2*(1-prob[j]),"energy increment");
 }
 for(let t of r)for(let A of [t.I,t.J]){
    let a=weights(half,A),tot=sum(a),mu=dot(scores,a)/tot;
    let b=sum(D.filter(j=>A.includes(j)).map(j=>prob[j]));
    eq(mu, .5*b-A.length/(2*(n-A.length))*(sum(D.map(j=>prob[j]))-b),"planted mean");
    let v=dot(scores.map(y=>(y-mu)**2),a)/tot;
    check(v<=sigma/4+1e-10,"planted variance");conditionings++;
 }
 const h=H.length,g=D.length;
 function part(t,A,B,z){let result=1;for(let j=0;j<A.length;j++)if(B.includes(A[j]))result*=1+e*t.u[A[j]]*sign(z,j);return result}
 let delta=0,before=0,after=0,overlap=0,bound=0,dis=0;
 const err=table(count,()=>table(d,()=>0));
 const Agrid=[];
 for(let x=0;x<2**h;x++){
   let LH=r.map(t=>part(t,H,t.J,x)), WH=dot(s,LH);
   let Fsum=table(d,()=>0);
   let temp=table(count,()=>table(d,()=>0));
   for(let v=0;v<2**g;v++){
      let LD=r.map(t=>part(t,D,t.J,v));
      let W=dot(s,LH.map((u,l)=>u*LD[l]));
      let products=r.map(t=>part(t,H,t.I,x)*part(t,D,t.I,v));
      let F=table(d,j=>sum(r.map((t,l)=>w[l]*products[l]*t.A[j]))/WH);
      let f=pvec(d),df=len1(F,f);
      delta+=Math.abs(W-WH)/2**n;
      before+=WH*df/2**n;after+=W*df/2**n;
      dis+=(W-WH)*sum(F)/2**n;
      for(let j=0;j<d;j++)Fsum[j]+=F[j]/2**g;
      for(let i=0;i<count;i++)for(let j=0;j<d;j++)
        temp[i][j]+=(LD[i]-1)*F[j]/2**g;
   }
   Agrid.push(Fsum);
   for(let i=0;i<count;i++)overlap+=s[i]*LH[i]*sum(temp[i].map(Math.abs))/2**h;
 }
 for(let i=0;i<count;i++)bound+=w[i]*sum(D.filter(j=>r[i].I.includes(j)).map(j=>prob[j]))*(2**m+1)*2**m/(1-e)**m;
 check(Math.abs(dis)<=overlap+1e-10,"mass comparison");
 check(after<=before+2*delta+overlap+1e-10,"weighted norm comparison");
 check(overlap<=bound+1e-10,"extra sign overlap");overlapChecks++;
 if(h>5)continue;
 let rootgrid=Agrid.map(a=>a.map(Math.sqrt)),B=pvec(d).map(Math.sqrt);
 const t=r[0];
 let bs=0,be=0;
 for(let x=0;x<2**h;x++)bs+=part(t,H,t.J,x)*l2sq(rootgrid[x],B)/2**h;
 for(let z=0;z<3**h;z++){
   let c=z,Y=table(h,()=>{let a=(c%3)-1;c=Math.floor(c/3);return a});
   let weight=1;
   for(let k=0;k<h;k++)weight*=(Y[k]===0?1-e**2:e**2/2)*(t.J.includes(H[k])?1+t.u[H[k]]*Y[k]:1);
   let interp=table(d,()=>0);
   for(let x=0;x<2**h;x++){
     let L=1;for(let k=0;k<h;k++)L*=(1+Y[k]*sign(x,k)/e)/2;
     for(let j=0;j<d;j++)interp[j]+=L*rootgrid[x][j];
   }
   be+=weight*l2sq(interp,B);
 }
 eq(bs,be,"weighted isometry");isometries++;
}
console.log(JSON.stringify({ntests,overlapChecks,conditionings,isometries,maxerr}));
