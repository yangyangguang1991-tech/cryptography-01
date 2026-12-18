"use strict"
const ok=(v,s)=>{if(!v)throw Error(s)}
const signs=[-1n,1n]
function delta(h,l,e,K,W){
 let z=453n+245n*l,A=4n*K+W,B=-4n*K*(453n+1000n*e)-W*(1000n*h+z)
 let D=2n*K*(453n**2n+1000n**2n+e*245n**2n)+1000n*W*h*z
 return 4n*A*D-B*B
}
const ks=[250359651n,497160405n,353076401n,48562289n],ds=[]
let i=0
for(let h of signs)for(let l of signs){
 for(let e of signs)ds.push(delta(h,l,e,ks[i],e===1n?1000000000n:1390404248n))
 i++
}
const minimum=ds.reduce((x,y)=>x<y?x:y)
ok(minimum===1038955607279024n,"minimum")
const num=2390404248n,den=2n*ks.reduce((x,y)=>x+y)
ok(den===2298317492n&&num*100000000n>den*104006703n,"lower")
const M=208013408n,W=10000000000n
// Each list entry gives heavy sign, light sign, shared sign,
// private allocation in units 10^-8 and capacity bound in units 10^-10.
let plan=[[-1,-1,-1,M,1800624893n],[-1,1,-1,174917916n,3575653662n],
 [-1,1,1,33095492n,4971604042n],[1,-1,1,M,3530764003n],[1,1,1,M,485622885n]]
let caps=[0n,0n],used=[0n,0n,0n,0n]
for(let [h,l,e,m,k] of plan){
 ok(delta(BigInt(h),BigInt(l),BigInt(e),k,W)<0n,"capacity lower bound")
 used[(h+1)+(l+1)/2]+=m;caps[(e+1)/2]+=m*k
}
ok(used.every(m=>m<=M)&&caps.every(v=>v>=W*100000000n),"allocation")
console.log(JSON.stringify({minimum:String(minimum),lower:num+"/"+den,upper:"1.04006704",margins:caps.map(v=>String(v-W*100000000n))}))
