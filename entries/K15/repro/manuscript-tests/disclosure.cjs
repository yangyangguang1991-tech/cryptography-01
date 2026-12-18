"use strict";
const checks={matrices:0,labels:0,moments:0,powers:0};
let worst=0;
function eq(a,b){worst=Math.max(worst,Math.abs(a-b));if(Math.abs(a-b)>1e-9)throw Error([a,b])}
const pow=(t,n)=>t**n;
const plus=(a,b)=>a+b,total=a=>a.reduce(plus,0);
const pop=a=>a?pop(a>>1)+(a&1):0;
const seq=n=>Array.from({length:n},(_,i)=>i);
function check(x,n){
 const c=1/(x+1),p=(x-1)/(2*x),a=x/(2*(x+1)),b=c/2,N=2**n;
 const M=(i,j)=>pow(a,n-pop(i^j))*pow(b,pop(i^j));
 // Solve M y = e_0 directly, with elimination independent of the tensor inverse.
 if(x>1){
   let A=seq(N).map(i=>[...seq(N).map(j=>M(i,j)),+(i===0)]);
   for(let k=0;k<N;k++){
     let d=A[k][k];for(let j=0;j<=N;j++)A[k][j]/=d;
     for(let i=0;i<N;i++)if(i!==k){
       let r=A[i][k];for(let j=0;j<=N;j++)A[i][j]-=r*A[k][j];
     }
   }
   eq(1/A[0][N],p**n);checks.matrices++;
 }
 // Generate physical cells including dummy coins directly from the source.
 let atoms=[{x:0,y:0,w:1,z:0,s:1}];
 for(let k=0;k<n;k++){
   let next=[];
   for(let u of atoms)for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     let ii=+(i<2),jj=+(j>=2);
     let m=(i<2&&j<2)?1:i===j?2:(i<2)!==(j<2)?x:0;
     if(!m)continue;
     function add(t,v){
       if(!v)return;
       next.push({x:u.x*2+ii,y:u.y*2+jj,w:u.w*v/(8+8*x),z:u.z*4+t,s:u.s*(i===0?1:i===1?-1:0)})
     }
     if(ii&&jj){add(2+i,m*(1-1/(x*x)));add(i,m/(x*x))}
     else{add(0,m/2);add(1,m/2)}
   }
   atoms=next;
 }
 let rows=new Map();
 for(let e of atoms){
   let r=rows.get(e.z)||{w:0,s:0,Y:seq(N*N).map(()=>0)};
   r.w+=e.w;r.s+=e.w*e.s;r.Y[e.x*N+e.y]+=e.w;rows.set(e.z,r);
 }
 let prob=0,ener=0;
 for(let [z,r] of rows){
   let P=seq(N).map(i=>total(r.Y.slice(i*N,(i+1)*N))/r.w);
   for(let i=0;i<N;i++)for(let j=0;j<N;j++)eq(P[i]*P[j],r.Y[i*N+j]/r.w);
   eq(Math.abs(r.s)/r.w,P[N-1]**2);
   if(P[N-1]>.9999999)prob+=r.w;
   checks.labels++;
 }
 eq(prob,p**n);
 for(let d of [1,1.25,1.5,2,3]){
    let U=total(Array.from(rows.values()).map(r=>r.w*Math.abs(r.s/r.w)**d));
    eq(U,(p+(1-p)*c**(2*d))**n);checks.moments++;
    let deriv=2*d*c**(2*d-1),q=(1-c**(2*d)-deriv*(1-c))/(1-c)**2;
    for(let i=0;i<=250;i++){
     let t=i/250;
     if(t**(2*d)>c**(2*d)+deriv*(t-c)+q*(t-c)**2+1e-12)throw Error("majorant");
     checks.powers++;
    }
 }
}
for(let x of [1,1.25,2,3,20])for(let n of [1,2,3])check(x,n);
console.log(JSON.stringify({checks,worst}));
