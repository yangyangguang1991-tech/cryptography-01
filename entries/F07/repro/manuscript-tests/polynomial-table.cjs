"use strict";
// Direct finite checks. Vectors of bits are represented by little-endian integers.
let seed=709913;
function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed>>>8)%n}
function ok(b,s){if(!b)throw Error(s)}
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const pop=t=>t===0?0:1+pop(t&(t-1));
let cases=0,chains=0,hashes=0;
function group(m){
 // use two-bit tokens (values 0 to 3)
 let shift=(a,s)=>list(m,j=>a[(j-s+m)%m]);
 let add=(a,b)=>a.map((z,i)=>z^b[i]);
 let dot=(a,b)=>a.reduce((t,z,i)=>t^(z?b[i]:0),0);
 let zero=list(m,()=>0),I=[0,zero,zero,0],random=()=>[rnd(m),list(m,()=>rnd(2)),list(m,()=>rnd(4)),rnd(4)];
 let mul=([a,u,v,z],[b,r,t,w])=>[(a+b)%m,add(u,shift(r,a)),add(v,shift(t,a)),z^w^dot(u,shift(t,a))];
 let inv=([a,u,v,z])=>[(m-a)%m,shift(u,-a),shift(v,-a),z^dot(u,v)];
 let eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 let prod=L=>L.reduce(mul,I);
 return {zero,I,mul,inv,eq,random,prod}}
for(let n=1;n<=5;n++){
 let m=2**Math.ceil(Math.log2(n+1)),{zero,I,mul,inv,eq,random,prod}=group(m);
 let U=[0,list(m,i=>+(i===0)),zero,0];
 for(let i=0;i<101;i++){
 let a=random(),b=random(),c=random();
 ok(eq(mul(a,inv(a)),I)&&eq(mul(inv(a),a),I)&&eq(mul(a,mul(b,c)),mul(mul(a,b),c)),"group")}
 for(let target=0;target<1<<n;target++)for(let cutoff=0;cutoff<=n+1;cutoff++){
 let z0=rnd(4),z1=z0^(1+rnd(3)),V=[0,zero,list(m,i=>i>=cutoff?z1:z0),0];
 let P=list(n,i=>[i,...list(2,c=>[+((target>>i&1)===c),zero,zero,0])]);
 let back=P.slice().reverse().map(([i,p,q])=>[i,inv(p),inv(q)]);
 let instructions=[...P,[0,U,U],...back,[0,V,V],...P,[0,inv(U),inv(U)],...back,[0,inv(V),inv(V)]];
 let R=[I,...list(instructions.length-1,random),I];
 let enc=instructions.map(([i,p,q],t)=>[i,...[p,q].map(x=>prod([inv(R[t]),x,R[t+1]]))]);
 for(let w=0;w<1<<n;w++){
 let path=enc.map(row=>row[1+(w>>row[0]&1)]),pass=n-pop(w^target)>=cutoff;
 ok(eq(prod(path),[0,zero,zero,pass?z1:z0]),"product");cases++;
 let last=I;
 for(let t=0;t<path.length;t++){
 let row=instructions[t];last=prod([inv(row[1+(w>>row[0]&1)]),last,path[t]]);
 ok(eq(last,R[t+1]),"prefix inverse");chains++}
 }}}
function toe(D,L,seed,x){let z=x&((1<<D)-1);
 for(let r=0;r<D;r++)for(let s=0;s<L-D;s++)z^=(((seed>>(s-r+D-1))&(x>>(D+s)))&1)<<r;return z}
for(let D=1;D<=4;D++)for(let L=D+1;L<=D+4;L++)for(let a=1;a<1<<D;a++){
 let seen=list(1<<L,()=>0);for(let seed=0;seed<1<<(L-1);seed++){
 let y=0;for(let i=0;i<L;i++)y|=(pop(a&toe(D,L,seed,1<<i))&1)<<i;
 seen[y]++;hashes++}
 for(let y=0;y<seen.length;y++)ok(seen[y]===((y&((1<<D)-1))===a?1<<(D-1):0),"transpose")}
// One position, two one-bit entries and four-bit raw keys.
// m contains an outcome on a Bell pair as well as bits of K.
// Bob measures X or Z. Nimue is even given m. Each probability
// is accumulated with denominator 4 before averaging the classical data.
const L=4,SM=1<<(L-1),N=1<<L;
function bell(kind){
 let hist=list(4,()=>list(N,()=>[0,0,0])),base=list(N,()=>0);
 for(let k=0;k<N;k++)for(let t=0;t<N;t++)for(let o of [0,1]){
 let axis=(k>>1)&1, m=o|(axis<<1)|((k^t)&8)|((([k^t,k,t,k^t][kind])&1)<<2);
 base[m]++;
 for(let h=0;h<SM;h++)for(let g=0;g<SM;g++){
 let y=toe(1,L,h,k^m),v=toe(1,L,g,t^m);
 for(let z0=0;z0<2;z0++)for(let z1=0;z1<2;z1++)for(let d=0;d<4;d++){
 let c0=y^((d&1)?z1:z0),c1=v^((d&2)?z1:z0)^(d?0:z1);
 function mass(a,b){
 let axis2=(m>>1&1)^(kind===3?(a&b):0);
 // guess is the final output for the matching-axis outcome o
 let guess=(m>>2&1)^([a^b,a^o,b^o^1,a&b][kind]);
 return 1+(axis===axis2?(guess===z1?1:-1):0)}
 let row=hist[d][m];row[0]+=2*mass(c0,c1);
 row[1]+=mass(c0,0)+mass(c0,1);row[2]+=mass(0,c1)+mass(1,c1);
 } }}
 let den=N*N*SM*SM*4*4*2;
 let sums=[0,0,0,0],rem=[0,0,0,0],neg=0;
 for(let m=0;m<N;m++){
 let b=base[m]*SM*SM*4*2;
 let u=hist[3][m][1]-b,v=hist[3][m][2]-b;
 ok(u>=-b&&v>=-b,"negative mass");
 if(u<0||v<0)neg++;
 for(let d=0;d<4;d++){
 let [full,left,right]=hist[d][m];
 ok(left===b+((d&1)?u:0)&&right===b+((d&2)?v:0),"support");
 sums[d]+=full;rem[d]+=full-left-right+b;
 }}
 for(let d=0;d<4;d++)ok((rem[d]/den)**2<=2**(L-2*(L-1)),"tail");
 return {value:sums.map(x=>x/den),tail:rem.map(x=>x/den),negative:neg}}
let tests=list(4,bell);
ok(tests.some(t=>t.negative>0)&&tests.some(t=>t.tail.some(x=>x!==0)),"degenerate");
console.log(JSON.stringify({cases,chains,hashes,tests}));
