"use strict";
// Integer Chebyshev certificates and combinatorial checks for the weights note.
const test=(ok,t)=>{if(!ok)throw Error(t)};
const range=n=>Array.from({length:n},(_,i)=>i);
const result={weights:0,norms:0,intersections:0,one:0,graphs:0,nonzero:0};
function prepare(J){
 const j=BigInt(J),d=j-2n,r=Math.ceil(Math.sqrt(J)*Math.log(4*J));
 const P=z=>{
   const x=j+2n-2n*BigInt(z);
   let a=1n,b=x;
   for(let k=1;k<r;k++)[a,b]=[b,2n*x*b-d*d*a];
   return b;
 };
 const den=P(1)**2n;
 test(den>=4n*j*j*d**BigInt(2*r),'denominator');
 let c=1n,b=j+2n+2n*j*j;
 for(let k=1;k<r;k++){
   [c,b]=[b,2n*(j+2n+2n*j*j)*b+d*d*c];
   test(b<=((11n*j*d)**BigInt(k+1)),'factorization bound');
   result.norms++;
 }
 for(let z=0;z<=J;z++){
   const num=P(z)**2n;
   test(BigInt(z)*num<=den,'weighted mass');
   if(z>=2)test(4n*j*j*num<=den,'multiple intersections');
   result.weights++;
 }
 return {den,num:z=>P(z)**2n};
}
const {den,num}=prepare(4);
for(const J of [8,16,32,64,128,256,512,1024])prepare(J);
function enumerate(xs,ys,n){
 if(n===0){
    const pairs=[];
    for(let i=0;i<xs.length;i++)for(let j=0;j<4;j++)if(xs[i]===j)pairs.push([i,j]);
    const z=pairs.length;let total=0n;
    for(const [i,j] of pairs)total+=num(z);
    test(total<=den,'weights pointwise');
    if(z===1){test(total===den,'unique pair');result.one++}
    result.intersections++;return;
 }
 for(const y of ys)enumerate([...xs,y],ys.filter(z=>z!==y),n-1);
}
enumerate([],range(8),4);
test(result.one===4*4*4*3*2,'intersection count');
// Event used in the noncommuting moment. A graph with no isolated edge
// has at most 3q distinct endpoints in a list of 2q pairs.
function graph(T,q){
 const E=range(T).flatMap(a=>range(T).filter(b=>a!==b).map(b=>[a,b]));
 const recursive=lst=>{
   if(lst.length===2*q){
     result.graphs++;
     for(let i=0;i<lst.length;i++)if(lst.every(([a,b],j)=>
       i===j||(!lst[i].includes(a)&&!lst[i].includes(b))))return;
     test(new Set(lst.flat()).size<=3*q,'component count');
     result.nonzero++;return;
   }
   for(const e of E)recursive([...lst,e]);
 };
 recursive([]);
}
graph(7,1);graph(5,2);
console.log(JSON.stringify(result));
