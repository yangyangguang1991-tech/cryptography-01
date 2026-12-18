"use strict"
function ok(v){if(!v)throw Error("failed")}
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a
class Q{
 constructor(a,b=1n){
  if(a instanceof Q)return a
  a=BigInt(a);b=BigInt(b);ok(b!==0n)
  let d=gcd(a,b);if(b<0n)d=-d
  this.a=a/d;this.b=b/d
 }
 plus(q){q=new Q(q);return new Q(this.a*q.b+q.a*this.b,this.b*q.b)}
 times(q){q=new Q(q);return new Q(this.a*q.a,this.b*q.b)}
 minus(q){return this.plus(new Q(q).times(-1))}
 div(q){q=new Q(q);return new Q(this.a*q.b,this.b*q.a)}
 eq(q){return this.minus(q).a===0n}
}
const q=(a,b=1n)=>new Q(a,b)
const P=(s=4)=>Array.from({length:s},()=>Array.from({length:s},()=>q(0)))
function raw(x){
 let a=P()
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)
  a[i][j]=(i<2)!==(j<2)?q(x):q(i<2?1:i===j?2:0)
 return a
}
function independent(M,H){
 let sum=row=>row.reduce((a,b)=>a.plus(b),q(0))
 for(let h of H){
  let p=M.map(row=>sum(row.map((v,j)=>v.times(h[j])))),d=M.map(sum)
  for(let i=1;i<M.length;i++)
   ok(p[i].times(d[0]).eq(p[0].times(d[i])))
 }
}
function check(x,G,H){
 let a=raw(x)
 for(let M of G){
  independent(M,H)
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   ok(M[i][j].a>=0n);a[i][j]=a[i][j].minus(M[i][j])
   ok(a[i][j].a>=0n)
   if((i<2)===(j<2))ok(a[i][j].a===0n||a[i][j].eq(i<2?1:i===j?2:0))
  }
 }
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)
  if((i<2)===(j<2))ok(a[i][j].a===0n)
 return {G,H}
}
function pure(k,s,t,x,edge=false){
 let G=[]
 for(let h=0;h<2;h++){
  let M=P(),v=h?t:s
  let u=q(x).div(q(x).plus(2))
  if(edge&&!v)u=q(k).div(q(x).plus(1))
  M[h][0]=M[1-h][1]=q(1);M[2+h][2+h]=q(2)
  let vOpp=q((k-1)*v,s+t)
  M[h][3-h]=vOpp
  M[h][2+h]=q(k).div(u).minus(1).minus(vOpp)
  M[1-h][2+h]=q(1).div(u).minus(1)
  if(edge&&!v)M[2+h][0]=M[2+h][1]=u.times(2).div(q(k+1).minus(u.times(2)))
  else M[2+h][1]=u.times(2).div(q(1).minus(u))
  G.push(M)
 }
 return check(x,G,[[k,1,0,0],[0,0,s,-t],[1,1,1,1]])
}
function merged(l,a,b,r){
 let M=raw(0)
 M[0][2]=M[1][2]=q(2,r)
 M[2][0]=M[2][1]=q(r)
 M[3][0]=q(l*r-2*a);M[3][1]=q(l*r-2*b)
 ok(l+a+b===1)
 return check(Math.max(2,r,l*r-2*a,l*r-2*b),[M],
   [[1,0,0,a],[0,1,0,b],[0,0,1,l]])
}
let samples=0
for(let k=3;k<=30;k++){
 pure(k,k-2,1,k);pure(k,1,k-2,k);samples+=2
}
pure(2,0,1,2,true);pure(2,1,0,2,true);samples+=2
for(let k=4;k<=30;k++){
 pure(k,0,1,k-1,true);pure(k,1,0,k-1,true);samples+=2
}
for(let l=1;l<=9;l++)for(let a=-5;a<=5;a++){
 let b=1-l-a
 merged(l,a,b,1+2*Math.max(a,b,0));samples++
}
let A=pure(2,9,1,q(5,2)),B=merged(3,-4,2,2)
const tensor=(u,v,op)=>u.flatMap(a=>v.map(b=>op(a,b)))
let H=tensor(A.H,B.H,(u,v)=>tensor(u,v,(a,b)=>a*b))
for(let U of A.G)for(let V of B.G){
 let W=tensor(U,V,(u,v)=>tensor(u,v,(a,b)=>a.times(b)))
 independent(W,H)
}
console.log({samples,productRules:H.length})
