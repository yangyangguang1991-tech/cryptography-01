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
function mix(t,alpha,beta,z){
 let M=zero()
 for(let i of [0,1]){M[i][0]=M[i][1]=f(1);M[i][3]=f(1).div(z)}
 M[2]=[t.mul(z).sub(alpha),t.mul(z).sub(beta),f(1),f(0)]
 M[3]=[z,z,f(0),f(1)]
 return [M]}
function pure(t,g,d,l){let M=zero(),N=zero()
 let r=g.eq(0)?(d.eq(0)?l:f(0)):d.eq(0)?(l.mul(g).le(1)?l:f(1).div(g)):f(0)
 let w=d.eq(0)?(g.eq(0)?l:f(0)):g.eq(0)?(l.mul(d).le(1)?l:f(1).div(d)):f(0)
 let u=f(1).sub(g.mul(r)).div(l.add(t.mul(r))),v=f(1).sub(d.mul(w)).div(l.add(t.mul(w)))
 M[0]=[f(1),f(0),u,f(0)]
 M[1]=[f(0),f(1),g.add(t.mul(u)),d]
 M[2]=[l,r,f(1),f(0)]
 N[0]=[f(0),f(1),g,d.add(t.mul(v))]
 N[1]=[f(1),f(0),f(0),v]
 N[3]=[l,w,f(0),f(1)]
 return [M,N]}
function verify(K,h,seq){let l=f(h).div(2),left=[[1,1,h,h],[1,1,h,h],[l,l,1,0],[l,l,0,1]].map(r=>r.map(f))
 for(let M of seq){
 ok(M[0][0].eq(M[1][1])&&M[0][0].eq(M[2][2])&&M[0][1].eq(M[1][0])&&M[0][1].eq(M[3][3]),"labels")
 ok(rank1(mm(M,K)),"minor")
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 ok(f(0).le(M[i][j]),"negative");left[i][j]=left[i][j].sub(M[i][j]);ok(f(0).le(left[i][j]),"capacity")}}
 let full=seq.slice()
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(!left[i][j].eq(0)){
 ok((i<2)!==(j<2),"leftover")
 let m=zero();m[i][j]=left[i][j];full.push(m)}
 return full.map(m=>m.map((row,i)=>row.map(x=>x.mul(i<2?1:2))))}
const V=[]
for(let i=0;i<=3;i++)for(let j=0;j<=3-i;j++)V.push([i,j,3-i-j])
const counts={channels:0,line:0,crossing:0,mixed:0,pure:0,thresholds:0,composite:0}
for(let id=0;id<V.length**4;id++){
 let K=range(4).map(i=>V[Math.floor(id/V.length**i)%V.length])
 let [a,b,c,d]=range(4).map(i=>det(K.filter((_,j)=>j!==i))*(i%2?-1:1))
 counts.channels++
 if(!(a||b||c||d)){counts.line++;continue}
 if(c*d<0){
 let t=new F(-d,c),e=new F(-a,c),g=new F(-b,c),z=f(1)
 while(!e.le(t.mul(z))||!g.le(t.mul(z)))z=z.add(1)
 verify(K,f(512),mix(t,e,g,z));counts.mixed++
 if(e.n>=0n&&g.n>=0n){
 let x=f(2).mul(e.le(g)?g:e).div(t)
 if(x.mul(x).le(2))x=f(2)
 verify(K,x,mix(t,e,g,x.div(2)));counts.thresholds++}
 }else if(a*b<0){
 if(b*(c+d)<0){[a,b]=[b,a];[K[0],K[1]]=[K[1],K[0]]}
 let t=new F(-a,b),g=new F(c,b),e=new F(d,b)
 verify(K,f(512),pure(t,g,e,f(1)));counts.pure++
 for(let n=1;n<=24;n++){
 let h=new F(n,2),l=h.div(2),y=e.le(g)?g:e
 let pass=g.n&&e.n?y.add(t.div(l)).le(h):g.n||e.n?y.le(h)&&t.div(l).le(h):f(1).div(l.mul(2)).le(h)
 if(pass){verify(K,h,pure(t,g,e,l));counts.thresholds++;break}}
 }else{
 let p=f(a+b);ok(!p.eq(0),"intersection")
 for(let j=0;j<3;j++)ok(a*K[0][j]+b*K[1][j]===-c*K[2][j]-d*K[3][j],"intersection witness")
 counts.crossing++
 }}

// Two different parties supply the local certificates, so this builds the
// full accepted 2x2 table at each output pair in the original normalization.
let T=[[0,0,1,1],[0,1,1,2],[1,0,0,2],[1,1,0,3]]
let bit=m=>m.map(r=>r.map(t=>[7-2*t,1+2*t]))
let A=bit(T),B=bit(transpose(T))
let K=A.map(r=>r.flat())
let P=[[1,0,1,1],[0,1,2,0],[0,new F(1,2),1,0],[0,0,0,0]].map(r=>r.map(f))
let Q=[[0,1,1,1],[1,0,0,2],[0,0,0,0],[new F(1,2),0,0,1]].map(r=>r.map(f))
let local=verify(K,f(2),[P,Q])
for(let left of local)for(let right of local){
 let M=[[f(0),f(0)],[f(0),f(0)]]
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++){
 let x=left[k][i].mul(right[j][l]);if(x.eq(0))continue
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)M[a][b]=M[a][b].add(x.mul(A[i][j][a]*B[k][l][b]))
 }
 ok(rank1(M),"whole tensor");counts.composite++}
ok(counts.channels===counts.line+counts.crossing+counts.mixed+counts.pure,"counts")
console.log(JSON.stringify(counts))
