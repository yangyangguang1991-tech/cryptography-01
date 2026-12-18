"use strict";
// Exact finite checks. No numerical packages are needed.
const check=(p,s)=>{if(!p)throw Error(s)};
const range=n=>Array.from({length:n},(_,i)=>i);
const bits=x=>{let n=0;for(;x;x=x&(x-1))n++;return n};
const pop=x=>bits(x)&1;
const chi=(x,y)=>pop(x&y)?-1:1;
const cube=n=>range(1<<n).filter(i=>pop(i)===0);
const report={pairs:0,masks:0,orbits:0,krawtchouk:0,mixed:0,large:0};
function key(x,l,j,side){
 if(j===l)return 'E'+x;
 const a=((x>>(l-1-j))&1)^side;
 return j+'|'+(x>>(l-j))+'|'+a;
}
for(let l=1;l<=8;l++){
 const words=range(1<<l),indices=range(l+1);
 for(const x of words)for(const y of words){
   const common=indices.filter(j=>key(x,l,j,0)===key(y,l,j,1));
   const diff=x===y?l:l-(32-Math.clz32(x^y));
   check(common.length===1&&common[0]===diff,'unique key');
   if(diff<l)check((x>y)===!!((x>>(l-1-diff))&1),'direction');
   const r=Math.ceil(Math.log2(l+1));
   for(let a=0;a<r;a++){
     let dot=0;
     for(const j of indices){
       const h=x>>(l-j),g=y>>(l-j);
       const z=j===l?0:(x>>(l-j-1))&1;
       const k=j===l?0:(y>>(l-j-1))&1;
       dot^=(h===g&&(j===l||k!==z))?((j>>a)&1):0;
     }
     check(dot===((diff>>a)&1),'prefix inner product');
   }
   report.pairs++;
 }
}
for(let n=1;n<=3;n++){
 const S=range(1<<n);
 for(const u of S)for(const v of S){
   const hist=new Uint32Array(4*S.length*S.length);
   for(const r of S)for(const s of S)for(let h=0;h<2;h++)for(let w=0;w<2;w++){
      const x=u^r,y=v^s;
      const a=pop(u&s)^h^w,b=pop(r&v)^pop(r&s)^h;
      check((pop(x&y)^a^b)===(pop(u&v)^w),'wrong encoded bit');
      hist[4*(x*S.length+y)+2*a+b]++;report.masks++;
   }
   check(hist.every(c=>c===1),'not uniform');
 }
}
function perms(a){return a.length?a.flatMap(x=>perms(a.filter(y=>y!==x)).map(t=>[x,...t])):[[]]}
{
 const v=cube(4),all=perms(range(4));
 const shuffle=(p,x)=>p.reduce((z,i,j)=>z+(((x>>i)&1)<<j),0);
 for(const x of v)for(const y of v){
   const hist=new Map();
   for(const p of all)for(const w of v){
     const a=shuffle(p,x)^w,b=shuffle(p,y)^w;
     check(bits(x^y)===bits(a^b),'layer');
     const k=16*a+b;hist.set(k,(hist.get(k)||0)+1);report.orbits++;
   }
   const support=v.length*v.filter(z=>bits(z)===bits(x^y)).length;
   check(hist.size===support&&[...hist.values()].every(v=>v*support===all.length*8),'uniform orbit');
 }
}
const pascal=[[1n]];
for(let n=1;n<=128;n++)pascal.push(range(n+1).map(k=>k===0||k===n?1n:pascal[n-1][k-1]+pascal[n-1][k]));
const choose=(n,k)=>k<0||k>n?0n:pascal[n][k];
function coefficient(n,w,j){
 let s=0n;
 for(let h=0;h<=j;h++)s+=(h%2?-1n:1n)*choose(w,h)*choose(n-w,j-h);
 return s;
}
const abs=x=>x<0n?-x:x;
for(let n=4;n<=128;n+=4){
 for(let w=0;w<=n;w+=2){
   const v=range(n+1).map(j=>coefficient(n,w,j));
   for(let j=0;j<=n;j++){
     check(v[j]===v[n-j],'complement');
     if(j>0&&j<n)check(BigInt(j+1)*v[j+1]===BigInt(n-2*w)*v[j]-BigInt(n-j+1)*v[j-1],'recurrence');
     check(v[j]===(j%2?-1n:1n)*coefficient(n,n-w,j),'parity');
     if(j<=n/2){
       let bound=0n;
       for(let i=0;i<=j/2;i++)bound+=choose(Math.min(w,n-w),i)*choose(Math.abs(n-2*w),j-2*i);
       check(abs(v[j])<=bound,'unsplit pairs');
     }
     report.krawtchouk++;
   }
 }
}
for(const A of [3n,4n,8n,12n,16n,32n,64n]){
 const n=64n*A**11n,den=A**5n;
 for(const m of [0n,n/den,-n/den]){
   check((n-m)%4n===0n,'even layer');
   let s=1n,t=m,c=n;
   for(let j=1n;j<16n*A;j++){
       check(abs(t)*den**j<=c*(2n**j),'small-degree bound');
       check((m*t-(n-j+1n)*s)%(j+1n)===0n,'integral recurrence');
       [s,t]=[t,(m*t-(n-j+1n)*s)/(j+1n)];c=c*(n-j)/(j+1n);
       report.large++;
   }
 }
}
// T=2, N=1, n=4. For weights 0 and 4 the coupled sign arrays are
// identical or opposite. Odd characters on the parity cube all have
// representative degree one, so the off-diagonal moment is exact here.
{
 const v=cube(4),X=v.flatMap(x=>v.map(y=>[x,y]));
 const bit=(x,j)=>((x>>j)&1)?-1:1;
 let nonzero=0;for(let seed=0;seed<20;seed++){
    const a=x=>pop((x[0]^x[1])&(1+seed%7));
    const b=x=>pop(x[1]&(1+seed%7));
    const f=(x,i,j)=>chi(x[0],1<<((seed+i+2*j)%4))*chi(x[1],1<<((seed+j)%4));
    const g=(x,i,j)=>seed%2?f(x,i,j):chi(x[0],1<<((seed+j+1)%4))*chi(x[1],1<<((seed+i)%4));
    let direct=0,projection=0;
    for(const x of X)for(const c of [0,15])for(const d of [0,15]){
       const y=[x[0]^c,x[1]^d],i=a(x),j=b(y);
       direct+=(c===d?1:-1)*f(x,i,j)*g(y,i,j);
    }
    for(const i of [0,1])for(const j of [0,1])for(let p=0;p<4;p++)for(let q=0;q<4;q++){
       let A=0,B=0;
       for(const x of X){
          const term=bit(x[0],p)*bit(x[1],q);
          if(a(x)===i)A+=term*f(x,i,j);
          if(b(x)===j)B+=term*g(x,i,j);
       }
       projection+=A*B;
    }
    check(direct*X.length===4*projection,'adaptive mixed moment');if(projection)nonzero++;report.mixed++;
 }
 check(nonzero>0,'non-vacuous');report.nonzero=nonzero;
}
console.log(JSON.stringify(report));
