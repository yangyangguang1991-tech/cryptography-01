"use strict";
// Finite tests for masked contextual allocations. Run with Node.
let seed=751;
const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/2**32);
function assert(b,msg){if(!b)throw Error(msg)}
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const parity=z=>z===0?0:1^parity(z&(z-1));
const dot=(x,y)=>parity(x&y);
let compare=0,ciphers=0,ctx=0;
for(let truth=0;truth<16;truth++)for(let i=0;i<2;i++)for(let j=0;j<2;j++){
 const u=1<<i,v=(truth>>(2*j))&3,g=(truth>>(2*j+i))&1;
 const seen=new Set();
 for(let r=0;r<4;r++)for(let s=0;s<4;s++)for(let d=0;d<2;d++)for(let w=0;w<2;w++){
   const a=u^r,b=v^s,c=dot(u,s)^d^w,f=dot(r,v)^dot(r,s)^d;
   assert((dot(a,b)^c^f)===(g^w),"private comparison");compare++;
   seen.add([a,b,c,f].join());
 }
 assert(seen.size===64,"uniformity");
}
function hash(h,x){return (x&1)^dot(h,x>>1)}
function split(v,n){return list(3,i=>(v>>(n*i))&((1<<n)-1))}
for(let beta=0;beta<3;beta++)for(let R=0;R<4;R++)for(let h=0;h<8;h++)for(let P=0;P<8;P++){
 const A=split(h,1),hist=list(8,()=>0);
 for(let x=0;x<64;x++)for(let W=0;W<4;W++){
    let X=split(x,2),Y=X[beta]^R;
    let C=X.map((k,i)=>hash(A[i],k^Y)^((W>>((P>>i)&1))&1));
    assert((C[beta]^hash(A[beta],R))===((W>>((P>>beta)&1))&1),"chosen key");
    hist[C[0]+2*C[1]+4*C[2]]++;ciphers++;
 }
 assert(hist.every(t=>t===32),"joint individual simulation");
}
for(let m=1;m<=5;m++)for(let sample=0;sample<45;sample++){
 let n=1<<m,T=list(3,()=>list(n,()=>rand())),t=list(m,()=>rand());
 function G(t){
  let p=list(n,b=>t.reduce((z,x,i)=>z*(1+x*(2*((b>>i)&1)-1))/2,1));
  let g=0;
  for(let a of T)for(let z=0;z<n;z++)g=Math.max(g,p.reduce((s,x,i)=>s+x*a[i^z],0));
  return g;
 }
 let chord=0;
 for(let I=0;I<n;I++){
   let H=0;for(let a of T)for(let z=0;z<n;z++){
    let sum=0,count=0;
    for(let b=0;b<n;b++)if(((b^z)&I)===0){sum+=a[b];count++;}
    H=Math.max(H,sum/count);
   }
   let eq=G(list(m,i=>(I>>i)&1));
   assert(Math.abs(eq-H)<1e-12,"vertex");
   chord+=t.reduce((s,x,i)=>s*(((I>>i)&1)?x:1-x),H);
   ctx++;
 }
 assert(G(t)<=chord+1e-12,"chord");
}
// Three candidate paths and Bell-pair measurements. First transcript has M=3 bits.
function bell(kind) {
 let full=list(8,()=>0),single=list(3,()=>0),n=0;
 for(let k=0;k<512;k++){
  let X=split(k,3),axis=kind===0?0:kind===1?parity(X[0]>>1):parity(k&[101,43,241][kind]);
  for(let o=0;o<2;o++){
   let Y=kind===0?(o^parity(k&73))+2*o:kind===1?(X[0]^o):o+2*parity(k&185)+4*parity(k&76);
   for(let h=0;h<64;h++){
    let H=split(h,2),D=X.map((z,i)=>hash(H[i],z^Y));
    function score(c,w){
      let bobAxis=kind===0?0:kind===1?parity(Y>>1):parity((c+Y*7+h*3)&[5,11,51][kind]);
      let guess=kind===0?(o^parity(c)):kind===1?((c&1)^o^1):o^parity((c*5+Y*3+h*7)&[3,9,35][kind]);
      return 1+(axis===bobAxis?(guess===w?1:-1):0);
    }
    for(let w=0;w<4;w++){
      let t=w>>1;
      for(let P=0;P<8;P++){
        let c=0;for(let i=0;i<3;i++)c+=(D[i]^((w>>((P>>i)&1))&1))<<i;
        full[P]+=score(c,t);
      }
      for(let i=0;i<3;i++)for(let c=0;c<8;c++)if(((c>>i)&1)===(D[i]^t))
        single[i]+=score(c,t)/4;
      n++;
    }
   }
  }
 }
 let coeff=single.map(t=>t/(2*n)-.5);
 let rem=full.map((v,P)=>v/(2*n)-.5-coeff.reduce((s,u,i)=>s+(((P>>i)&1)*u),0));
 assert(coeff.every(u=>u>=-.5),"negative coefficient");
 assert(rem.every(x=>x*x<=.5),"large support");
 return {coeff,rem};
}
let tests=list(3,bell);
assert(tests.some(z=>z.coeff.some(x=>x<0)),"negative test");
assert(tests.some(z=>z.rem.some(x=>x!==0)),"nontrivial residual");
console.log(JSON.stringify({compare,ciphers,ctx,tests}));
