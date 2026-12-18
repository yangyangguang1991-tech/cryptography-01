"use strict"
const D=100000n
const F=[91689n,62866n,D,-D],G=[37925n,-24907n,D,-D]
const w=[10678785279n,15406963667n,2333873724n,952224610n,13466360205n,17378869742n,25567893518n,19354299766n,7202661012n,13743817431n]
const priv=["20","02","21","12","30","03","31","13"]
const z=Array.from({length:10},()=>[0n,0n,0n,0n])
function add(U,P,k){return U.map((u,i)=>u+k*P[i])}
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  if(i>=2&&j>=2&&i!==j)continue
  let p=(i<2)!==(j<2), id=p?2+priv.indexOf(""+i+j):i<2?i^j:i-2
  let m=p?4n:i<2?1n:2n
  let t=[]
  for(let a of [-1n,1n])for(let b of [-1n,1n])
    t.push((D+a*F[i])*(D+b*G[j]))
  z[id]=add(z[id],t,m)
}
function det([a,b,c,d]){return a*d-b*c}
function check(ok){if(!ok)throw Error("failed")}
for(let M of z)check(M.reduce((a,b)=>a+b)===16n*D*D)
const zero=[0n,0n,0n,0n],R=z.slice(0,2)
for(let i=0;i<2;i++)for(let j=2;j<10;j++)
  R.push(add(add(zero,z[i],w[j]),z[j],w[i]))
let tests=0,negative=0
for(let i=0;i<R.length;i++){
  let A=det(R[i]);check(A>0n)
  for(let j=0;j<i;j++){
    let B=det(R[j]),h=det(add(R[i],R[j],1n))-A-B
    tests++
    if(h<0n){negative++;check(h*h<4n*A*B)}
  }
}
let N=4n*(w[0]+w[1]),P=w.slice(2).reduce((a,b)=>a+b)
check(N===104342995784n&&P===100000000008n)
check(N*10000000000n>10434299577n*P)
const K=100000000000n
const groups=[
 [0,3,2,100000000000n,72607369370n,24785486868n],
 [0,5,2,9801864801n,27392630630n,21938475798n],
 [0,5,4,90198135199n,100000000000n,272894115431n],
 [0,7,6,21519045767n,10329555183n,63733000670n],
 [1,7,6,78480954233n,69836289385n,214481632837n],
 [1,9,6,26743943869n,19834155432n,56771825702n],
 [1,9,8,73256056131n,100000000000n,112097620230n]
]
let used=Array(10).fill(0n)
for(let [i,j,k,m,n,q] of groups){
  let V=add(add(add(zero,z[j],m),z[k],n),z[i],q)
  check(det(V)<0n)
  used[i]+=q;used[j]+=m;used[k]+=n
}
check(used[0]===383351078767n&&used[1]===383351078769n)
check(used.slice(2).every(v=>v===K))
let S=used[0],T=4n*K
let M=z.reduce((A,B,i)=>add(A,B,i<2?4n*S:T),zero)
check(det(M)>0n)
check(T*10000000000n<10434299580n*S)
check((T*P-N*S)*4000000000n<P*S)
console.log({rays:R.length,tests,negative,groups:groups.length,
  lower:N+"/"+P,upper:T+"/"+S})
