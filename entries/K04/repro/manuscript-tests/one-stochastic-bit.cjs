"use strict"
const ok=(p,s)=>{if(!p)throw new Error(s)}
const det=m=>m[0]*m[3]-m[1]*m[2]
const blank=()=>[0n,0n,0n,0n]
const plus=(v,w)=>v.map((s,i)=>s+w[i])
const stats={}
let seed=751
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31}
function base(n){
 const x=32n*256n**BigInt(n),R=16n**BigInt(n),T=x**BigInt(n)/2n,t=T/(16n*R)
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
  let m=blank()
  for(let a of cells){let k=2*f[a.i],u=g[a.j];m[k]+=a.m*(1000n-u);m[k+1]+=a.m*u}
  if(!det(m))return "zero"
  if(det(m)<0n)g=g.map(x=>1000n-x)
  const priv=cells.filter(a=>!a.k)
  if(!priv.some(a=>f[a.i]===0&&priv.some(b=>b.j===a.j&&f[b.i]===1)))return "pattern"
  let L=0n,H=1000n
  for(let a of priv){let u=g[a.j];if(f[a.i]){if(u<H)H=u}else if(u>L)L=u}
  ok(H<=L,'order')
  const table=(a,b,u)=>{a[2*b]+=1000n-u;a[2*b+1]+=u}
  let P=0n,Q=0n,mc=0n,md=0n,pc=0n,qd=0n,dc=0n,cd=0n
  let ls=[]
  for(let group of groups.values()){
   if(group[0].k===0)continue
   let m=blank(),b=blank(),F=new Set()
   for(let a of group){
    let j=f[a.i],u=g[a.j],k=2*j
    F.add(j)
    m[k]+=a.m*(1000n-u);m[k+1]+=a.m*u
    if(u>L)b[k+j]+=a.m*(u-L)
    if(u<H)b[k+1-j]+=a.m*(H-u)
   }
   let [p,c,q,d]=b,mix=F.size===2
   P+=p;Q+=q
   if(mix){mc+=c;md+=d}
   if(c)pc+=p;if(d)qd+=q;if(c&&d){cd+=c;dc+=d}
   ls.push({m,p,c,q,d,mix})
  }
  ok(mc<=R*Q&&md<=R*P&&pc*x<=R*P&&qd*x<=R*Q&&cd*x<=R*Q&&dc*x<=R*P,'crossing sums')
  const fw=(j,g,w)=>{let b=blank();table(b,j,g);return b.map(x=>2n*w*x)}
  let I=plus(fw(0,L,t),fw(1,H,T)),II=plus(fw(0,L,T),fw(1,H,t))
  for(let {m,p,c,q,d,mix} of ls){
   let i=p&&!c?1:0,j=q&&!d?1:0,r=2-i-j
   if(mix){if(!c||d&&P>=Q)i+=r;else j+=r}else ok(!det(m),'constant')
   I=plus(I,m.map(x=>x*BigInt(i)));II=plus(II,m.map(x=>x*BigInt(j)))
  }
  ok(det(I)<=0n&&det(II)<=0n,'pools')
  return 'P'+Number(P>0n)+'Q'+Number(Q>0n)+(L===H?'tie':'gap')
 }
}
for(let n=1;n<=3;n++){
 const test=base(n),N=4**n,vec=f=>Array.from({length:N},(_,i)=>f(i))
 const check=(f,g)=>{let key=n+":"+test(f,g);stats[key]=(stats[key]||0)+1}
 if(n===2)for(let h=0;h<24;h++){
  let tau=BigInt(400+h)
  let vals=vec(i=>i>=8?(i%4<2?1:0):(i%4>=2?-1:0))
  check(vec(i=>i<8?(i%4<2?rnd():1):0),vals.map(v=>v>0?1000n:v<0?0n:tau+BigInt(rnd())))
 }
 if(n===1)for(let i=0;i<16;i++)for(let j=0;j<81;j++)check(vec(a=>i>>a&1),vec(a=>[0n,1n,1000n][Math.floor(j/(3**a))%3]))
 for(let h=0;h<100;h++)check(vec(rnd),vec(()=>BigInt(998*rnd()+rnd()+rnd())))
 for(let i=0;i<(n===3?8:N);i++)for(let j=0;j<(n===3?8:N);j++)check(vec(a=>+(a===i)),vec(a=>a===j?0n:1000n))
}
console.log(JSON.stringify(stats))
