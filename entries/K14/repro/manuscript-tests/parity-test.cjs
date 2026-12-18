"use strict"
const ok=(v,m)=>{if(!v)throw new Error(m)}
const letters=[0,1,2,3]
const C=[1,1,-1,-1],H=[0,0,1,-1],L=[1,-1,0,0]
const signs=[1,-1],maskvals=[0,1,-1]
const all=(n,vals)=>n?all(n-1,vals).flatMap(a=>vals.map(x=>a.concat(x))):[[]]
const tst={parity:0,pass:0,fail:0,masks:0}
function problem(n){
 const words=all(n,letters),hs=all(n,signs),N=hs.length
 let P=hs.map(h=>words.map(w=>w.reduce((a,i,j)=>a*(i<2?1:H[i]===h[j]?2:0),1)))
 let joint=hs.map(h=>words.map(u=>words.map(v=>u.reduce((m,i,k)=>{
  let j=v[k],s=h[k]
  return m*(i<2&&j<2?Number(L[i]*L[j]===s):i>=2&&j>=2?2*Number(i===j&&H[i]===s):Number(H[Math.max(i,j)]===s))
 },1))))
 return function test(g){
  const scores=P.map(p=>p.reduce((s,m,i)=>s+m*g[i],0))
  let levels=new Set(scores),direct=true
  for(let t of levels)for(let k=0;k<words.length;k++){
   let err=hs.reduce((s,h,j)=>s+(scores[j]===t?N*joint[j][k].reduce((p,m,z)=>p+m*g[z],0)-P[j][k]*t:0),0)
   if(err!==0)direct=false
  }
  let spectral=true
  for(let V=1;V<N;V++){
   let residual=new Map()
   for(let j=0;j<N;j++){
    let sig=1,u=0
    for(let i=0;i<n;i++)if(V>>i&1)sig*=hs[j][i];else if(hs[j][i]<0)u+=1<<i
    let key=u+","+scores[j]
    if(!residual.has(key))residual.set(key,{j,c:0})
    residual.get(key).c+=sig
   }
   for(let {j,c} of residual.values())if(c){
    let v=words.reduce((s,w,k)=>s+g[k]*w.reduce((m,i,r)=>m*(V>>r&1?L[i]:i<2?1:H[i]===hs[j][r]?2:0),1),0)
    if(v!==0)spectral=false
   }
  }
  ok(spectral===direct,"parity");tst.parity++;if(spectral)tst.pass++;else tst.fail++
  return direct
 }
}
let seed=741
const rand=()=>((seed=(1664525*seed+1013904223)>>>0)>>>30)
for(let n=1;n<=3;n++){
 let test=problem(n),words=all(n,letters)
 for(let i=0;i<320;i++)test(words.map(()=>rand()))
 for(let mask of all(n,maskvals)){
  let active=mask.filter(x=>x===0).length
  let check=problem(active)
  let vals=all(active,letters)
  const rules=[w=>w.reduce((r,i)=>r*H[i],1)+w.reduce((r,i,j)=>r+L[i]*w.reduce((p,t,k)=>k===j?p:p*C[t],1),0)]
  if(n===3)rules.push(w=>H[w[0]]*H[w[1]]+H[w[1]]*H[w[2]]+H[w[0]]*H[w[2]]+L[w[0]]*L[w[1]]*L[w[2]])
  for(let f of rules)if(n>=2){
   const gs=vals.map(v=>words.filter(w=>{let j=0;return w.every((a,i)=>mask[i]?C[a]===mask[i]:a===v[j++])}).reduce((s,w)=>s+f(w),0))
   ok(check(gs),"mask");tst.masks++
  }
 }
}
console.log(JSON.stringify(tst))
