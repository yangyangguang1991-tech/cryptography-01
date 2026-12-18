"use strict";
let tests=0,annihilation=0;
const ok=(x,s)=>{if(!x)throw Error(s)},I=[0,1,2,3];
function parallel(a,b){return I.every(i=>I.every(j=>a[i]*b[j]===a[j]*b[i]))}
function diff(a,b){return a.map((x,i)=>x-b[i])}
function project(K,i){
 return K.map((row,u)=>row.map((v,w)=>i===0?(u>=2?2*v:K[0][w]+K[1][w]):(w>=2?2*v:row[0]+row[1])))}
function local(K,i,m){
 if(i===1)K=I.map(a=>I.map(b=>K[b][a]))
 let a=diff(K[2],K[0]),b=diff(K[3],K[0]);
 if(!parallel(a,b))return false
 return a.every((v,j)=>v===0?b[j]===0:v*b[j]>0&&Math.abs(v)<=m*Math.abs(b[j])&&Math.abs(b[j])<=m*Math.abs(v))}
let hist=[0,0,0,0];
for(let k=0;k<65536;k++){
 let K=I.map(i=>I.map(j=>(k>>(4*i+j))&1))
 let [A,B,U,V]=K;
 let direct=parallel(diff(A,B),diff(U,V))
 let d=new Set(K.map(a=>a.join(""))).size,criterion=d<=2
 if(d===3)criterion=A.join("")===B.join("")||U.join("")===V.join("")
 if(d===4)criterion=I.every(i=>A[i]+U[i]===B[i]+V[i])||I.every(i=>A[i]+V[i]===B[i]+U[i])
 ok(criterion===direct,"Boolean")
 let valid=[]
 for(let s=0;s<4;s++){
 let P=K;for(let i=0;i<2;i++)if(s>>i&1)P=project(P,i)
 if([0,1].every(i=>!(s>>i&1)||local(P,i,3)))valid.push(s)}
 for(let ord of [[0,1],[1,0]]){
 let s=3
 while(true){
 let P=K;for(let i of ord)if(s>>i&1)P=project(P,i)
 let i=ord.find(i=>(s>>i&1)&&!local(P,i,3))
 if(i===undefined)break
 s^=1<<i}
 ok(valid.includes(s)&&valid.every(t=>(s&t)===t),"greatest")
 if(ord[0]===0)hist[s]++}
 tests++}
for(let x=2;x<=40;x++)for(let den=1;den<=50;den++)for(let num=1;num<=den;num++){
 if(num*(1+x)<den)continue
 // z=2*den/((den+num)*(x+1)-2den)
 let p=2*den,q=(den+num)*(x+1)-2*den
 ok(p<=x*q&&num*(x+1)-den<=x*den,'capacity')
 ok(p*(den+num)*(1+x)===den*(2*q+2*p),'light')
 ok(num*(1+x)===den+num*(x+1)-den,'heavy')
 annihilation++}
console.log(JSON.stringify({tests,hist,annihilation}));
