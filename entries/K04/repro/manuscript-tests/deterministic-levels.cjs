"use strict"
const ok=(p,s)=>{if(!p)throw new Error(s)}
const det=m=>m[0]*m[3]-m[1]*m[2]
const blank=()=>[0n,0n,0n,0n]
const plus=(v,w)=>v.map((s,i)=>s+w[i])
const stats={}
let seed=751
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31}
function base(n){
 const x=256n**BigInt(n)
 let cells=[{i:0,j:0,m:1n,k:0,z:""}]
 for(let l=0;l<n;l++){
  let next=[]
  for(let a of cells)for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let pr=(i<2)!=(j<2)
   if(!pr&&i>=2&&i!==j)continue
   let z=pr?String.fromCharCode(65+4*i+j):String(i>=2?i-2:i^j)
   next.push({i:4*a.i+i,j:4*a.j+j,m:a.m*(pr?x:i>=2?2n:1n),k:a.k+(pr?0:1),z:a.z+z})
  }
  cells=next
 }
 let groups=new Map()
 for(let a of cells){if(!groups.has(a.z))groups.set(a.z,[]);groups.get(a.z).push(a)}
 let level=new Map(cells.map(a=>[a.i*4**n+a.j,a.k]))
 for(let g of groups.values())for(let a of g)for(let b of g)ok(level.get(a.i*4**n+b.j)<=a.k,"cross")
 return function test(f,g){
  let list=Array.from(groups.values(),group=>{
   let m=blank()
   for(let a of group)m[2*f[a.i]+g[a.j]]+=a.m
   return {m,k:group[0].k}
  })
  let d=det(list.reduce((v,a)=>plus(v,a.m),blank()))
  if(d===0n)return "zero"
  if(d<0n)for(let a of list){let [u,v,w,z]=a.m;a.m=[v,u,z,w]}
  let priv=list.filter(a=>!a.k)
  if(!priv.some(a=>a.m[1]||a.m[2]))return "pattern"
  if(!priv.some(a=>a.m[1]))for(let a of list)[a.m[1],a.m[2]]=[a.m[2],a.m[1]]
  let r=list.reduce((r,a)=>a.m[2]?Math.min(r,a.k):r,Infinity)
  let q=priv.find(a=>a.m[1]),w=r===0?priv.find(a=>a.m[2]):null
  let M=blank()
  for(let a of list){
   if(a===q||a===w||a.k>=Math.max(1,r))M=plus(M,a.m)
   else ok(!det(a.m),"singleton")
  }
  ok(det(M)<=0n,"pool")
  return "r"+r
 }
}
for(let n=1;n<=3;n++){
 const test=base(n),N=4**n,vec=f=>Array.from({length:N},(_,i)=>f(i))
 const check=(f,g)=>{let key=n+":"+test(f,g);stats[key]=(stats[key]||0)+1}
 if(n===1)for(let i=0;i<16;i++)for(let j=0;j<16;j++)check(vec(a=>i>>a&1),vec(a=>j>>a&1))
 for(let h=0;h<100;h++)check(vec(rnd),vec(rnd))
 for(let i=0;i<(n===3?8:N);i++)for(let j=0;j<(n===3?8:N);j++)check(vec(a=>+(a===i)),vec(a=>+(a!==j)))
}
console.log(JSON.stringify(stats))
