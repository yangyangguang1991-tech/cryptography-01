"use strict"
const ok=(p,s)=>{if(!p)throw new Error(s)}
const det=m=>m[0]*m[3]-m[1]*m[2]
const blank=()=>[0n,0n,0n,0n]
const plus=(v,w)=>v.map((s,i)=>s+w[i])
const stats={}
let seed=751
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31}
function base(n){
 const R=16n**BigInt(n),x=8n*R**3n*1000n**2n,B=2n*R**2n*1000n**2n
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
 let ls=Array.from(groups.values())
 const count=k=>stats[n+":"+k]=(stats[n+":"+k]||0)+1
 const code=(f,g)=>Number(f*1001n+g)
 return function test(f,g){
  const table=(a,b)=>[(1000n-a)*(1000n-b),(1000n-a)*b,a*(1000n-b),a*b]
  const entries=(u,v,m=1n)=>table(u,v).map(z=>z*m)
  const E=(a,w=a.m)=>entries(f[a.i],g[a.j],w)
  const full=cells.reduce((v,a)=>plus(v,E(a)),blank())
  if(!det(full))return count("zero")
  if(det(full)<0n)g=g.map(z=>1000n-z)
  let P=new Set(),A=new Map(),D=new Map(),mino=1001n,maxo=-1n
  for(let a of cells)if(!a.k){
   let u=f[a.i],v=g[a.j]
   P.add(code(u,v))
   if(!A.has(u)||v<A.get(u))A.set(u,v)
   if(!D.has(u)||v>D.get(u))D.set(u,v)
  }
  let u0=null
  for(let u of [...A.keys()].sort((a,b)=>Number(a-b))){
   if(maxo>A.get(u)){
    let m=plus(entries(u0,maxo,x**BigInt(n)),entries(u,A.get(u),x**BigInt(n)))
    for(let a of cells)if(a.k)m=plus(m,E(a))
    ok(det(m)<0n,"private");return count("private")
   }
   if(D.get(u)>maxo){maxo=D.get(u);u0=u}
  }
  let simple=v=>v.every(a=>f[a.i]===f[v[0].i])||v.every(a=>g[a.j]===g[v[0].j])
  let k=n+1
  for(let v of ls)if(!simple(v))k=Math.min(k,v[0].k)
  for(let a of cells)if(a.k<k)ok(P.has(code(f[a.i],g[a.j])),"point induction")
  if(k>n)return count("simple")
  count("level"+k)
  let faces=new Map(),strict=null,used=0n
  for(let v of ls)if(v[0].k===k){
   let key=v[0].z.replace(/[01]/g,"*")
   if(!faces.has(key))faces.set(key,[])
   faces.get(key).push(v)
  }
  let unit=x**BigInt(n-k)
  for(let face of faces.values()){
   if(face.every(simple))continue
   let all=face.flat(),light=all.filter(a=>{
    let j=a.i
    for(let r=n-1;r>=0;r--,j>>=2)if(a.z[r]<"A"&&j%4>=2)return false
    return true
   })
   let F=new Set(light.map(a=>f[a.i])),G=new Set(light.map(a=>g[a.j]))
   let u=f[light[0].i],v=g[light[0].j]
   let agg=vs=>vs.reduce((m,a)=>plus(m,E(a)),blank())
   if(F.size>1&&G.size>1){
    strict=agg(all);ok(det(strict)<0n,"two");count("two")
   }else if(F.size===1&&G.size===1&&P.has(code(u,v))){
    used+=B
    strict=plus(agg(all),entries(u,v,B*unit));ok(det(strict)<0n,"anchor");count("anchor")
   }else{
    for(let one of face){
     let m=agg(one)
     ok(det(m)<=0n,"face")
     if(!simple(one)){ok(det(m)<0n,"strict");strict=m}
    }
    count(F.size===1&&G.size===1?"constant":"one")
   }
  }
  ok(used<=x**BigInt(k),"supply")
  for(let a of cells)if(a.k>k)strict=plus(strict,E(a))
  ok(det(strict)<0n,"absorption")
 }
}
for(let n=1;n<=3;n++){
 const test=base(n),N=4**n,vec=f=>Array.from({length:N},(_,i)=>f(i))
 const bits=a=>Array.from({length:n},(_,i)=>a>>(i*2)&3)
 if(n===1)for(let i=0;i<81;i++)for(let j=0;j<81;j++){
   let vals=k=>vec(a=>[0n,1n,1000n][Math.floor(k/(3**a))%3]);test(vals(i),vals(j))
 }
 for(let h=0;h<25;h++)test(vec(()=>BigInt(998*rnd()+rnd()+rnd())),vec(()=>BigInt(998*rnd()+rnd()+rnd())))
 for(let p=0;p<Math.min(2**n,5);p++){
  const marks=i=>bits(i).every((x,j)=>x>>1===(p>>j&1))
  const unmarked=i=>bits(i).every((x,j)=>x>>1!==(p>>j&1))
  for(let h=0;h<7;h++){
    let f=vec(i=>marks(i)?BigInt(600+200*rnd()+rnd()):100n)
    let g=vec(i=>marks(i)?BigInt(300-200*rnd()-rnd()):800n)
    test(f,g)
    test(f,vec(i=>unmarked(i)?800n:100n))
  }
 }
}
console.log(JSON.stringify(stats))
