"use strict";
const ok=(x)=>{if(!x)throw Error("identity")};
function bin(m,u,d){
 let a=[1n];for(let i=0;i<m;i++)a=add(a,u,d);return a
}
const add=(a,u,d)=>Array.from({length:a.length+1},(_,i)=>(a[i]||0n)*(d-u)+(a[i-1]||0n)*u);
let cuts=0,records=0,events=0;
for(let m=1;m<=12;m++)for(let v=6n;v<=9n;v++){
 let Q=bin(m,v,10n),M=10n**BigInt(m);
 for(let j=0;j<=m;j++)for(let k=0;k<=m-j;k++){
   let R=bin(m-j-k,v,10n);
   for(let l=0;l<j;l++)R=add(R,10n-v,10n);
   for(let l=0;l<k;l++)R=add(R,5n,10n);
   let acc=0n;for(let i=0;i<=m;i++){acc+=R[i]-Q[i];ok(acc>=0n)}
   ok(acc===0n);records++
 }
 for(let w=5n;w<v;w++){
   let P=bin(m,w,10n);
   for(let j=0;j<=m;j++){
     let beta=0n,alpha=0n,dual=0n;
     for(let i=0;i<=m;i++){
       beta+=Q[i]*BigInt(i<j?7:i===j?4:0);
       alpha+=P[i]*BigInt(i>j?7:i===j?3:0);
       let u=Q[i]*P[j],z=P[i]*Q[j];
       dual+=u<z?u:z;
     }
     ok(beta*P[j]===7n*dual-alpha*Q[j]);cuts++
   }
   if(m<=9)for(let mask=0;mask<2**(m+1);mask++){
     let c=0n,s=0n;
     for(let i=0;i<=m;i++)if(mask>>i&1){c+=Q[i];s+=P[i]}
     let tq=0n,ap=0n,aq=0n;
     for(let j=0;j<=m;j++){
       tq+=Q[j];if(mask>>j&1){aq+=Q[j];ap+=P[j]}
       let D=P[j]*tq+Q[j]*(M-P.slice(0,j+1).reduce((a,b)=>a+b,0n));
       let left=c*D-M*s*Q[j],right=c*D-M*(P[j]*aq+Q[j]*(s-ap));
       ok(left<=right);events++
     }
   }
 }
}
console.log(JSON.stringify({cuts,records,events}));
