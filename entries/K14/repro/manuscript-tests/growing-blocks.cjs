"use strict"
const ok=(x,m)=>{if(!x)throw Error(m)}
const C=[1,1,-1,-1],L=[1,-1,0,0],H=[0,0,1,-1]
const arr=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const words=(n,v)=>n?words(n-1,v).flatMap(u=>v.map(x=>u.concat(x))):[[]]
const prod=(u,F)=>u.reduce((m,a)=>m*F[a],1)
const rule=y=>prod(y,H)+y.reduce((s,i,k)=>s+L[i]*C[y[(k+1)%y.length]],0)
const cells=[]
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let p=C[i]!==C[j],m=p?1:i<2?1:i===j?2:0
 if(m)cells.push({i,j,p,m,h:i<2&&j<2?L[i]*L[j]:H[Math.max(i,j)]})
}
const local=[cells.filter(a=>a.p&&a.i<2),cells.filter(a=>a.p&&a.i>=2),cells,
 cells.filter(a=>a.h===1),cells.filter(a=>a.h===-1)]
let counts={records:0,boundaries:0,blocks:0,sizes:0}
for(let n=2;n<=4;n++){
 let records=words(n,[0,1,2]).filter(u=>u.some(a=>a<2)).concat(words(n,[3,4]))
 for(let r of records){
  const tab=new Map()
  function walk(i,x,y,m){
   if(i===n){
    let [s,t]=tab.get(x)||[0,0]
    tab.set(x,[s+m*rule(y),t+m]);return
   }
   for(let a of local[r[i]])walk(i+1,4*x+a.i,y.concat(a.j),m*a.m)
  }
  walk(0,0,[],1)
  let [p,q]=tab.values().next().value
  for(let [s,t] of tab.values())ok(s*q===t*p,"full erasure")
  counts.records++
 }
}
for(let n=2;n<=5;n++)for(let mask=1;mask<2**n-1;mask++){
 const inside=i=>!!((mask>>i)&1),B=arr(n,i=>i).filter(inside),O=arr(n,i=>i).filter(i=>!inside(i))
 const bd=B.filter(i=>!inside((i+1)%n))
 ok(bd.length!==0,"boundary");counts.blocks++
 for(let i of bd){
  for(let z of words(B.length,[0,1])){
   let a=prod(z.map(j=>j+2),H)
   let b=prod(z.map((j,k)=>B[k]===i?3-j:j+2),H)
   ok(a===-b&&a!==0,"opposite parity")
  }
  counts.boundaries++
 }
 // Average over outside letters at x=2, contracting against H on all
 // outside Alice letters, or C at the first boundary's successor.
 if(n<=4){
  const j=(bd[0]+1)%n
  for(let v of words(B.length,[0,1,2,3])){
   let a=0,b=0,y=arr(n,i=>v[B.indexOf(i)])
   function walk(d,hh,cc,w){
    if(d===O.length){let z=rule(y);a+=w*hh*z;b+=w*cc*z;return}
    for(let r of cells){
     y[O[d]]=r.j
     walk(d+1,hh*H[r.i],cc*(O[d]===j?C[r.i]:1),w*(r.p?2:r.m))
    }
   }
   walk(0,1,1,1)
   ok(a===4**O.length*prod(v,H),"heavy extraction")
   ok(b===-8*24**(O.length-1)*L[v[B.indexOf(bd[0])]],"light extraction")
  }
 }
}
for(let t=1n;t<=100n;t++)for(let k=10n*t+8n;k<10n*t+38n;k++){
 ok(2n**(k-2n*t-5n)>k*100n**t+1n,"dimension");counts.sizes++
}
console.log(JSON.stringify(counts))
