"use strict";
// Exact rational arithmetic for all tests. No packages are needed.
const range=n=>Array.from({length:n},(_,i)=>i)
const ok=(x,s)=>{if(!x)throw new Error(s)}
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
class F{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);ok(d!==0n,"zero denominator");let g=gcd(n,d);if(d<0n)g=-g;this.n=n/g;this.d=d/g}
 add(b){b=f(b);return new F(this.n*b.d+b.n*this.d,this.d*b.d)}
 mul(b){b=f(b);return new F(this.n*b.n,this.d*b.d)}
 div(b){b=f(b);return new F(this.n*b.d,this.d*b.n)}
 sub(b){return this.add(f(b).mul(-1))}
 le(b){return this.sub(b).n<=0n}
 eq(b){return this.sub(b).n===0n}
}
const f=x=>x instanceof F?x:new F(x),sum=a=>a.reduce((s,x)=>s.add(x),f(0)),zero=()=>range(4).map(()=>range(4).map(()=>f(0)))
const det=([a,b,c])=>a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])
const transpose=m=>m[0].map((x,i)=>m.map(r=>r[i]))
const mm=(A,B)=>A.map(r=>transpose(B).map(c=>sum(c.map((y,i)=>f(y).mul(r[i])))))
function rank1(M){let r=M.find(x=>x.some(y=>!f(y).eq(0)))
 if(!r)return true
 let j=r.findIndex(x=>!f(x).eq(0))
 return M.every(t=>t.every((x,i)=>f(x).mul(r[j]).eq(f(t[j]).mul(r[i]))))}
const one=f(1),min=(x,y)=>x.le(y)?x:y,max=(x,y)=>x.le(y)?y:x
let out={mixed:0,pure:0,split:0}
for(let j=1;j<=14;j++)for(let h=1;h<=10;h++){
 const b=new F(j,10),c=f(5*h),t=one.add(c).div(one.add(b)),a=b.mul(t),r=a.div(c)
 const K=[[1,2,0],[1,0,-1],[1,0,c],[1,b.mul(-2),0]]
 // K rows are expressed in the independent (P, F/2, E) basis.
 function make(p,q,e,w){
   p=f(p);q=f(q);e=f(e);w=f(w)
   let k=one.sub(e).sub(w),L=p.div(a).add(q.div(c)),R=q.div(a).add(p.div(c))
   let M=[[p,q,q.div(c).sub(w.mul(L)),p.div(a).sub(e.mul(L)).mul(t)],
          [q,p,p.div(c).sub(w.mul(R)),q.div(a).sub(e.mul(R)).mul(t)],
          [a.mul(p).mul(e).div(k),c.mul(p).mul(one.add(w.div(k))),p,0],
          [b.mul(q).mul(one.add(e.div(k))),c.mul(q).mul(w).div(t.mul(k)),0,q]]
   ok(M.flat().every(x=>f(0).le(x))&&rank1(mm(M,K)),'rank')
   if(!p.eq(0)&&!q.eq(0)){
    ok(w.mul(p.add(r.mul(q))).le(p),'saving')
    ok(c.mul(p).le(M[2][1]),'r2')
    out.mixed++
   }
   return M
 }
 for(let p of [one,new F(1,2),new F(1,4)])for(let q of [one,new F(1,2),new F(1,4)]){
  let L=p.div(a).add(q.div(c)),R=q.div(a).add(p.div(c))
  let u=min(p.div(a.mul(L)),q.div(a.mul(R))),v=min(q.div(c.mul(L)),p.div(c.mul(R)))
  for(let i=0;i<=3;i++)for(let z=0;z<=3;z++){
   let e=u.mul(i).div(3),w=v.mul(z).div(3)
   if(e.add(w).le(new F(999999,1000000)))make(p,q,e,w)
  }
 }
 function bounds(ms,U,V,S,T,X,Y,Z,W){
   for(let [i,j,y] of [[0,2,U],[1,2,V],[0,3,S],[1,3,T],[2,0,X],[2,1,Y],[3,0,Z],[3,1,W]])
    ok(sum(ms.map(M=>M[i][j])).eq(y),'cost')
 }
 for(let x of [f(2),f(3),f(4)]){
   let l=x.div(2),k=c.div(l),kp=max(one,b.div(l))
   bounds([make(1,0,0,one.sub(k)),make(0,1,one.sub(kp),0)],
     one.div(c).add(k.sub(1).div(a)),k.div(c),one.div(b).add(kp.sub(1).mul(t).div(c)),kp.div(b),0,l,b.div(kp),0)
   out.pure++
   let D=l.div(c),m=D.div(2),n=one.sub(m),d=n.div(D.sub(m))
   bounds([make(m,m,c.div(a.add(c)),0),make(n,0,0,one.sub(d)),make(0,n,0,0)],
    one.div(c).add(n.mul(d.sub(1)).div(a)),one.div(c).add(n.mul(d.sub(1)).div(c)),
    n.div(b),n.div(b),m.mul(c),l,b.mul(one.add(m.div(r))),0)
   out.split++
 }
}
console.log(JSON.stringify(out))
