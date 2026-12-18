"use strict"
const ok=(x,s)=>{if(!x)throw Error(s)}
const P=1000003
const F=x=>(x%P+P)%P
function inv(x){ok(F(x)!==0,"denominator");let r=1
 for(let n=P-2;n;n>>=1){if(n&1)r=F(r*x);x=F(x*x)}
 return r}
const div=(a,b)=>F(a*inv(F(b)))
const sum=v=>v.reduce((x,y)=>x+y,0),seq=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function rank(rows){
 let piv=new Map()
 for(let r of rows){
  r=r.map(F)
  for(let i=0;i<r.length;i++)if(r[i]){
   if(!piv.has(i)){let d=inv(r[i]);piv.set(i,r.map(x=>F(x*d)));break}
   let t=r[i],u=piv.get(i)
   for(let j=i;j<r.length;j++)r[j]=F(r[j]-t*u[j])
  }
 }
 return piv.size
}
const C=[1,1,-1,-1],L=[1,-1,0,0],H=[0,0,1,-1]
const g=seq(16,j=>6+H[j>>2]*H[j&3]+C[j>>2]*L[j&3]+L[j>>2]*C[j&3])
let seed=743
const rnd=()=>((seed=(1664525*seed+1013904223)>>>0)>>>18)%8
function channel(x,typ){
 let q=seq(10,i=>typ===0?4:typ===1?7*(i%2):typ===2?7*(i===0):rnd())
 let m=[seq(4,()=>[0,0,0,0]),seq(4,()=>[0,0,0,0])],k=2
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  if(i>=2&&j>=2&&i!==j)continue
  let z=C[i]!==C[j]?k++:i<2?i^j:i-2,t=z>=2?x:i>=2?2:1
  m[0][i][j]=t*q[z];m[1][i][j]=t*(7-q[z])
 }
 return m
}
const center=w=>w.map(z=>F(div(z,sum(w))-inv(16)))
function reduceMarg(w,s){return seq(4,i=>sum(seq(4,j=>w[s?i+4*j:4*i+j])))}
let stats={blocks:0,constant:0,variable:0,pairs:0,triples:0}
function block(x,type1,type2){
 let U=channel(x,type1),V=channel(x,type2),A=[],B=[],aw=[],bw=[]
 for(let u of U)for(let v of V){
  let raw=seq(16,i=>seq(16,j=>u[i>>2][j>>2]*v[i&3][j&3]))
  let a=raw.map(r=>sum(r.map((v,j)=>v*g[j]))),b=raw.map(sum)
  ok(sum(a)>0&&sum(b)>0,"support")
  A.push(center(a));B.push(center(b));aw.push(a);bw.push(b)
 }
 for(let i=0;i<16;i++){
  let m=sum(aw.map(a=>a[i])),z=sum(aw.map(sum)),q=H[i>>2]*H[i&3]
  ok(F(div(m,z)-inv(16)-div(q,96*(1+x)**2))===0,"raw tilt")
 }
 for(let s=0;s<2;s++)for(let i=0;i<2;i++){
   let j=s?i:2*i,k=s?i+2:2*i+1
   let a=aw[j].map((v,r)=>v+aw[k][r]),b=bw[j]
   let h=reduceMarg(a,s),q=reduceMarg(b,s)
   for(let r=0;r<4;r++)ok(h[r]*sum(q)===q[r]*sum(h),"marginal")
 }
 stats.blocks++
 if(rank(B)===0){stats.constant++;return null}
 ok(rank(A)>=2&&rank([A.flat(),B.flat()])===2,"separation")
 stats.variable++
 return [A,B]
}
function tensor(v,w){return v.flatMap(x=>w.map(y=>F(x*y)))}
function kron(A,B){return A.flatMap(a=>B.map(b=>tensor(a,b)))}
for(let x of [2,3,5,9]){
 let ts=[]
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){let b=block(x,i,j);if(b)ts.push(b)}
 for(let i=0;i<8;i++){
  let u=ts[rnd()],v=ts[rnd()],a=kron(u[0],v[0]),b=kron(u[1],v[1])
  ok(rank(a.map((r,t)=>r.map((v,k)=>F(v-b[t][k]))))>=2,"pair");stats.pairs++
  if(i<2){
   let w=ts[rnd()];a=kron(a,w[0]);b=kron(b,w[1])
   ok(rank(a.map((r,t)=>r.map((v,k)=>F(v-b[t][k]))))>=4,"triple");stats.triples++
  }
 }
}
ok(2**12>200*13+1,"dimension")
console.log(JSON.stringify(stats))
