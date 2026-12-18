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
const f=x=>x instanceof F?x:new F(x)
let D=new F(2)
class S{
 constructor(a,b=0){this.a=f(a);this.b=f(b)}
 add(x){x=s(x);return new S(this.a.add(x.a),this.b.add(x.b))}
 sub(x){return this.add(s(x).mul(-1))}
 mul(x){x=s(x);return new S(this.a.mul(x.a).add(D.mul(this.b).mul(x.b)),this.a.mul(x.b).add(this.b.mul(x.a)))}
 div(x){x=s(x);let v=x.a.mul(x.a).sub(D.mul(x.b).mul(x.b));return this.mul(new S(x.a.div(v),x.b.mul(-1).div(v)))}
 eq(x){let y=this.sub(x);return y.a.eq(0)&&y.b.eq(0)}
 pos(){let a=this.a,b=this.b;if(a.n>=0n&&b.n>=0n)return true
  if(a.n<=0n&&b.n<=0n)return false
  return a.mul(a).sub(D.mul(b).mul(b)).n*a.n>=0n}
}
const s=x=>x instanceof S?x:new S(x)
let stats={small:0,middle:0,large:0,rows:0}
for(let i=1;i<=500;i++){
 let r=s(new F(i,100)),x,rows=[]
 D=f(2)
 let rt=new S(0,1)
 if(rt.sub(r).pos()){
  let p=r.mul(r).mul(2).div(r.mul(r).add(2))
  x=r.mul(4).div(r.mul(r).add(2))
  rows=[[p,s(2).div(r),false]]
  ok(r.mul(s(1).sub(p)).add(p.mul(r).div(2)).eq(x.div(2)),"merged")
  ok(s(4).div(r).div(s(1).add(s(2).div(r.mul(r)))).eq(x),"dual I")
  stats.small++
 }else if(rt.div(2).add(1).sub(r).pos()){
  x=rt;rows=[[s(1),rt,false]];stats.middle++
 }else{
  let m=r.sub(new F(1,2)),za=r.sub(1).div(m.mul(m)).a,zb=r.mul(r).sub(1).div(m.mul(m)).a
  D=za.mul(za).add(zb.mul(4))
  x=new S(za.div(2),new F(1,2))
  let a=r.sub(1).div(r.add(1)),b=s(2).div(r.add(1))
  let u=r.add(1).add(x.div(2)).div(r.mul(x))
  let v=r.sub(1).sub(x.div(2)).div(r.mul(x))
  ok(v.pos()&&v.eq(a.mul(u).sub(b.div(2))),"V")
  ok(x.mul(x).eq(x.mul(za).add(zb)),"root")
  ok(x.mul(u.add(v)).eq(2),"weights")
  ok(x.mul(s(1).add(u.mul(u).add(v.mul(v).div(a)).div(2))).eq(u.mul(2)),"dual III")
  rows=[[x.mul(u).div(2),u,false],[x.mul(v).div(2),v.add(b).div(a),true]]
  stats.large++
 }
 let light=s(0),h=s(0),v=s(0)
 for(let [p,u,alt] of rows){
  let y=r.mul(u).sub(1).div(u.add(1))
  ok(y.pos()&&p.pos(),"nonnegative")
  let above=y.sub(1).pos(),t=above?y.sub(1).div(r.sub(y)):s(1).sub(y).div(r.add(y))
  ok(t.pos()&&u.sub(t).pos(),"light costs")
  ok(u.mul(r).sub(1).eq(y.mul(u.add(1))),"first row")
  ok(s(1).add(t.mul(above?r:r.mul(-1))).eq(y.mul(t.add(1))),"second row")
  let z=alt?r.sub(y).div(y.sub(1)):s(1).div(u)
  ok(z.pos()&&r.add(z.mul(alt?1:-1)).eq(y.mul(z.add(1))),"heavy row")
  light=light.add(p.mul(u))
  if(alt)v=v.add(p.mul(z));else h=h.add(p.mul(z))
  stats.rows++
 }
 ok(light.eq(x)&&x.div(2).sub(h).pos()&&x.div(2).sub(v).pos(),"capacities")
}
console.log(JSON.stringify(stats))
