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
 const grids=source(x,n),N=4**n,q=(x-1)/(2*(x+1)),r=2/(x+1);
 for(let j=0;j<trials;j++){
 const f=range(N).map(()=>uniform()),g=range(N).map(()=>uniform());
 const w=t=>1-0.3*t*(1-t),dw=t=>0.6*t-0.3,T=t=>t+0.35*t*(1-t),dT=t=>1.35-0.7*t;
 const M=1.35,m=0.65,w0=.925,kap=w0*m/(4*M),c=w0*kap*m/M;
 const B=.6+2*1.35+.6*(1+1.35)+.7;
 const eps=Math.min(kap/(2*M),c/(2*B));
 let scoreX=0,scoreY=0,testX=0,testY=0;let Et=0,Er=0,Ed=0,Eabs=0,Evar=0,Eshort=0,Eval=0,Ev=0,Ef=0,Eg=0,Eh=0,Ez=0;
 let meanZ=new Map();
 for(let grid of grids)for(let l of grid){
   let a=meanZ.get(l.z)||[0,0];a[0]+=l.m;a[1]+=l.m*(f[l.i]+g[l.j]);meanZ.set(l.z,a)
 }
 for(let k=0;k<N;k++){
   let cells=grids[k],p=sum(cells.map(l=>l.m));if(!p)continue;masks++;
   const E=b=>sum(cells.map(l=>l.m*b(l.i,l.j,l.z)/p));
   let a=E(i=>f[i]),b=E((i,j)=>g[j]),d=E((i,j)=>f[i]*g[j])-a*b;
   Et+=p;Ed+=p*d;Eabs+=p*Math.abs(d);
   let I=0,J=0,A=0;
   for(let i=0;i<n;i++){let v=pos(k,i);if(v===2)I|=1<<i;else if(v===3)J|=1<<i;else A|=1<<i}
   function light(x,U){let s=1;for(let i=0;i<n;i++)if((U>>i)&1)s*=coins(pos(x,i));return s}
   function tensor(h,y){
     return range(1<<n).map(U=>sum(range(N).map(x=>{
       let m=h[x];
       for(let i=0;i<n;i++){
        let t=pos(k,i),a=pos(x,i);
        if((U>>i)&1)m*=L[a]/2;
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
   let uf=sum(subs(I).map(U=>F[U]**2)),ug=sum(subs(J).map(U=>G[U]**2));
   let du=i=>sum(subs(I).map(U=>light(i,U)*F[U])),dv=j=>sum(subs(J).map(U=>light(j,U)*G[U]));
   let dlt=(i,j)=>du(i)+dv(j);
   eq(0,E(dlt));eq(uf+ug,E((i,j)=>dlt(i,j)**2));
   eq(uf,E((i,j)=>dlt(i,j)*f[i]));eq(ug,E((i,j)=>dlt(i,j)*g[j]));
   let bf=sum(subs(I).map(V=>sum(subs(A).map(S=>F[V]*4**(-pop(S))*sign(S)*F[V|S]*G[S]))));
   let bg=sum(subs(J).map(V=>sum(subs(A).map(S=>G[V]*4**(-pop(S))*sign(S)*G[V|S]*F[S]))));
   eq(b*uf+a*ug+bf+bg,E((i,j)=>dlt(i,j)*f[i]*g[j]));
   let pz=z=>meanZ.get(z)[1]/meanZ.get(z)[0];
   let variance=E((i,j,z)=>(pz(z)-a-b)**2);
   Evar+=p*variance;
   Eshort+=p*E((i,j,z)=>(f[i]-pz(z)/2)*(g[j]-pz(z)/2));
   Ev+=p*(a-b)**2;
   Ez+=p*sum(range((1<<n)-1).map(V=>((x*r/4)**pop(V+1))*(F[V+1]**2+G[V+1]**2)));
   Ef+=p*uf;Eg+=p*ug;Eh+=p*(Math.abs(bf)+Math.abs(bg));
   if(x>=2){
    let root=(1.35-Math.sqrt(1.35**2-1.4*b))/.7;
    eq(T(root),b);
    let xt=i=>(a+du(i)+root)/2, yt=j=>a+(b+dv(j)-T(a))/(2*M);
    let bX=i=>sum(subs(I).map(V=>sum(subs(A).map(S=>light(i,V)*4**(-pop(S))*sign(S)*F[V|S]*G[S]))));
    let bY=j=>sum(subs(J).map(V=>sum(subs(A).map(S=>light(j,V)*4**(-pop(S))*sign(S)*G[V|S]*F[S]))));
    let sx=E((i,j)=>w(xt(i))*(f[i]-xt(i))*(g[j]-T(xt(i))));
    let sy=E((i,j)=>w(yt(j))*(f[i]-yt(j))*(g[j]-T(yt(j))));
    eq(sx,E(i=>w(xt(i))*((a+du(i)-xt(i))*(b-T(xt(i)))+d+bX(i))));
    eq(sy,E((i,j)=>w(yt(j))*((a-yt(j))*(b+dv(j)-T(yt(j)))+d+bY(j))));
    scoreX+=p*sx;scoreY+=p*sy;testX+=p*E(i=>bX(i)**2);testY+=p*E((i,j)=>bY(j)**2);
    let t=0,s=1;
    for(let j=0;j<75;j++){
     let u=(t+s)/2,v=dw(u)*(a-u)*(b-T(u))-w(u)*(b-T(u)+dT(u)*(a-u));
     if(v>0)s=u;else t=u;
    }
    let df=w(t)*dT(t)-dw(t)*(b-T(t)),dg=w(t)-dw(t)*(a-t);
    le(c,df);le(c,dg);
    eq(df*uf+dg*ug-dw(t)*(bf+bg),E((i,j)=>-dlt(i,j)*(dw(t)*(f[i]-t)*(g[j]-T(t))-w(t)*(g[j]-T(t)+dT(t)*(f[i]-t)))));
    Eval+=p*E((i,j)=>{let u=t+eps*dlt(i,j);le(0,u);le(u,1);return w(u)*(f[i]-u)*(g[j]-T(u))})
   }
 }
 eq(Et,1);eq(Ed,0);le(2*x*Eabs,Ez);le(Ez,Evar);eq(Eshort,-(Ev+Evar)/4);
 if(x>=2){
   let rho=1/(x-1),E=Ef+Eg;
   le(testX,rho*Eg/2);le(testY,rho*Ef/2);le((scoreX+scoreY)/2,-w0*(m*Ef+Eg/M)/8+(1-w0)*rho*E/4+.3*(1+1/M)*Math.sqrt(rho*Ef*Eg/2)/4);
   le(Eabs,rho*E/2);le(Eh,Math.sqrt(rho/2)*E);
   le(Eval,((1-w0)*rho/4-eps*(c-.3*Math.sqrt(rho/2))+B*eps**2/2)*E);
   if(x>=1+512*(1/m)**14){assert(Eval<0,"high noise");sharp++}
 }
 }
}
for(let x of [1,2,3,8,1e6])for(let n of [1,2,3])run(x,n,3);
console.log(JSON.stringify({checks,masks,sharp,worst}));
