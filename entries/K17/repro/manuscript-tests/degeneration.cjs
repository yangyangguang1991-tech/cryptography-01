"use strict";
// All raw cells are built here, independently of the tensor formulas.
function assert(x,s){if(!x)throw Error(s)}
let seed=98281,checks=0,masks=0,worst=0,sharp=0;
function uniform(){seed=(Math.imul(seed,1103515245)+12345)>>>0;return seed/4294967296}
function eq(x,y){checks++;worst=Math.max(worst,Math.abs(x-y));assert(Math.abs(x-y)<1e-9,"identity "+x+" vs "+y)}
function le(x,y){checks++;assert(x<y+1e-9,"inequality "+x+" vs "+y)}
const range=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((x,y)=>x+y,0),zero=n=>range(n).map(()=>0);
const L=[1,-1,0,0],pos=(v,i)=>Math.floor(v/4**i)%4;
const pop=n=>n?n%2+pop(n>>1):0;
function subs(M){let a=[];for(let u=M;u;u=(u-1)&M)a.push(u);return a}
const coins=t=>t===0?1:t===1?-1:0;
function source(x,n){
 let list=[{i:0,j:0,r:0,z:0,m:1}];
 for(let k=0;k<n;k++){
   let out=[];
   function ins(p,i,j,r,z,m){if(m>0)out.push({i:p.i*4+i,j:p.j*4+j,r:p.r*4+r,z:p.z*20+z,m:p.m*m/(8+8*x)})}
   for(let p of list)for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     if(i<2&&j<2)ins(p,i,j,i^j,i^j,1);
     else if(i===j)ins(p,i,j,i-2,i-2,2);
     else if((i<2)!==(j<2)){
       ins(p,i,j,Math.max(i,j)-2,4+i*4+j,1);
       ins(p,i,j,i<2?2:3,4+i*4+j,x-1);
     }
   }
   list=out;
 }
 const grids=range(4**n).map(()=>[]);for(let z of list)grids[z.r].push(z);
 return grids;
}

function run(x,n,trials){
 const L0=[1,-1,0,0],grids=source(x,n),N=4**n,q=(x-1)/(2*(x+1)),r=2/(x+1),rho=1/(x-1);
 const u=[.25,.5,1][trials%3],v=[1,.7,.5][trials%3],z=u+rho*rho/v;
 const f=range(N).map(()=>uniform()),g=range(N).map(()=>uniform());
 // Piecewise linear increasing curve and highly oscillating continuous weight.
 const T=t=>t<.25?2*t:(1+2*t)/3,S=b=>b<.5?b/2:(3*b-1)/2,w=t=>.55+.45*Math.cos(20000*t);
 let wp=0;
 let P=[zero(n+1),zero(n+1)];
 let L=[0,0],F2=[0,0],G2=[0,0],W=[0,0],B=[0,0],D=[0,0],R=[0,0];
 for(let k=0;k<N;k++){
   let cells=grids[k],p=sum(cells.map(l=>l.m));if(!p)continue;masks++;wp+=p;
   const E=b=>sum(cells.map(l=>l.m*b(l.i,l.j)/p));
   let a=E(i=>f[i]),b=E((i,j)=>g[j]),d=E((i,j)=>f[i]*g[j])-a*b;
   let I=0,J=0,A=0;
   for(let i=0;i<n;i++){let v=pos(k,i);if(v===2)I|=1<<i;else if(v===3)J|=1<<i;else A|=1<<i}
   function tensor(h,y){
     return range(1<<n).map(U=>sum(range(N).map(x=>{
       let m=h[x];
       for(let i=0;i<n;i++){
        let t=pos(k,i),a=pos(x,i);
        if((U>>i)&1)m*=L0[a]/2;
        else if(t<2)m*=a<2?1/4:a===t+2?1/2:0;
        else m*=((t===2)!==y)===(a<2)?1/2:0;
       }
       return m;
     })));
   }
   let F=tensor(f,false),G=tensor(g,true);
   eq(a,F[0]);eq(b,G[0]);
   function sign(U){let s=1;for(let i=0;i<n;i++)if((U>>i)&1)s*=pos(k,i)===1?-1:1;return s}
   eq(d,sum(subs(A).map(U=>sign(U)*4**(-pop(U))*F[U]*G[U])));
   for(let side of [0,1]){
     let M=side?J:I,H=side?G:F,K=side?F:G;
     for(let U=1;U<1<<n;U++)P[side][pop(U)]+=p*q**pop(U)*H[U]**2;
     for(let C of subs(A)){
       F2[side]+=p*(r/(16*q*v))**pop(C)*sum([0,...subs(M)].map(V=>u**pop(V)*H[C|V]**2));
       G2[side]+=p*(q*v/r)**pop(C)*K[C]**2;
     }
     for(let sig of [0,...subs(M)]){
       function weight(i,j){
         let w=1;
         for(let k=0;k<n;k++)if((M>>k)&1)
           w*=1+Math.sqrt(u)*coins(pos(side?j:i,k))*(((sig>>k)&1)?1:-1);
         return w;
       }
       function mod(U){return (-1)**pop(U&~sig)*u**(pop(U)/2)}
       let p0=p/2**pop(M);
       let ha=E((i,j)=>weight(i,j)*f[i]);
       let hb=E((i,j)=>weight(i,j)*g[j]);
       let hd=E((i,j)=>weight(i,j)*f[i]*g[j])-ha*hb;
       eq(1,E(weight));eq(side?ha:hb,side?a:b);
       eq((side?hb-b:ha-a),sum(subs(M).map(V=>H[V]*mod(V))));
       let c=sum(subs(A).map(C=>sign(C)*4**(-pop(C))*K[C]*
           sum([0,...subs(M)].map(V=>mod(V)*H[C|V]))));
       eq(hd,c);
       let t=side?S((T(ha)+hb)/2):(ha+S(hb))/2;
       let dist=(side?hb-T(ha):ha-S(hb))**2;
       let gain=w(t)*(ha-t)*(T(t)-hb);
       le(.1*.5*dist/4,gain);
       let score=E((i,j)=>weight(i,j)*w(t)*(f[i]-t)*(g[j]-T(t)));
       eq(score,w(t)*c-gain);
       L[side]+=p0*Math.abs(hd);
       W[side]+=p0*((side?hb-b:ha-a)**2);
       B[side]+=p0*score;D[side]+=p0*gain;R[side]+=p0*dist;
     }
   }
 }
 eq(1,wp);
 let evalP=(s,y)=>sum(P[s].map((a,i)=>a*y**i));
 for(let s of [0,1]){
   eq(evalP(s,z)-evalP(s,u),F2[s]);eq(evalP(1-s,v),G2[s]);
   eq(evalP(s,u),W[s]);le(W[s],R[s]);le(L[s]**2,F2[s]*G2[s]);
   le(B[s],L[s]-D[s]);le(.1*.5*W[s]/4,D[s]);
 }
 le(sum(L)**2,sum(F2)*sum(G2));
}
for(let x of [1.5,2,3,8,1000])for(let n of [1,2,3])for(let trial=0;trial<3;trial++)run(x,n,trial);
for(let t0 of [1,.5,.25,.125]){
 let rho=t0*t0,beta=t0/8,eta=rho/1024,d0=rho*eta*eta/8;
 assert(d0/8>4*eta**4/beta**2,"gap");
 assert(beta*eta>rho*eta*eta,"finite difference fails");
 for(let h of [-1,1])for(let s of [-1,1])for(let j of [-1,1]){
  let b=.5+h/4,w=h===1?.5:.25,C=h*(d0+beta*eta*(s+j));
  let A=b+s*eta,B=b+j*eta;
  le(.05,Math.min(A,1-A)*Math.min(B,1-B)-Math.abs(C));
  for(let k=-128;k<=128;k++){
    let v=beta*k/128,z=b+v;
    let Q=(A-z)*(B-z)+C;
    let lb=w*(h*beta*eta*(s+j)+h*d0+eta*eta*s*j)-4*eta**4/beta**2;
    if(Math.abs(v)<=beta/2)le(lb,w*Q/(1-h*v/beta));
    else le(lb,Q/6);
  }
 }
}
console.log(JSON.stringify({checks,masks,worst}));
