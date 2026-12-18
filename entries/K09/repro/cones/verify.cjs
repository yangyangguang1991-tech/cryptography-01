function verify(data,h) {
    // data[z] = [p00,p01,p10,p11], nonnegative common scaling.
    // h is an integer linear functional on channel fractions.
    const add=(p,q)=>p.map((a,k)=>a+q[k])
    const mul=(p,c)=>p.map(a=>a*c)
    const sub=(p,q)=>add(p,mul(q,-1n))
    const product=(p,q)=>{
        if(p[2]*q[1]+p[1]*q[2]!==0n||p[2]*q[2]!==0n)throw Error("degree")
        return [p[0]*q[0],p[0]*q[1]+p[1]*q[0],p[1]*q[1]+p[2]*q[0]+p[0]*q[2]]
    }
    const zero=[0n,0n,0n],one=[1n,0n,0n]
    function roots([c,b,a]){
        if(a===0n)return b===0n?[]:[[-c,0n,0n,b]]
        const D=b*b-4n*a*c
        return D<0n?[]:[[-b,1n,D,2n*a],[-b,-1n,D,2n*a]]
    }
    const sign=x=>x===0n?0:(x>0n?1:-1)
    function at([c,b,a],[u,v,D,w]){
        // sign of the polynomial at (u+v*sqrt(D))/w.
        const E=c*w*w+b*u*w+a*(u*u+v*v*D),F=b*v*w+2n*a*u*v
        if(F===0n||D===0n)return sign(E)
        if(E===0n||sign(E)===sign(F))return sign(F)
        return sign(E)*sign(E*E-D*F*F)
    }
    const M=[0,1].map(i=>data.map(row=>{
         const x=row[2*i],y=row[2*i+1]
         return [y,-(x+y),0n]
    }))
    const stats={supports:[0,0,0],probes:0,rays:0}
    function minor(r,s){return sub(product(M[0][r],M[1][s]),product(M[1][r],M[0][s]))}
    function test(S,V){
        const H=V.reduce((p,v,k)=>add(p,mul(v,h[S[k]])),zero)
        const eq=S.length===3?[]:M.map(row=>V.reduce((p,v,k)=>add(p,product(v,row[S[k]])),zero))
        const candidates=[[0n,0n,0n,1n],[1n,0n,0n,1n],...[...V,...eq,[H[1],2n*H[2],0n]].flatMap(roots)]
        for(let s of candidates){
            stats.probes++
            if(at([0n,1n,0n],s)<0||at([1n,-1n,0n],s)<0||eq.some(p=>at(p,s)!==0))continue
            const vals=V.map(v=>at(v,s)),pos=vals.some(x=>x>0),neg=vals.some(x=>x<0)
            if(pos===neg)continue
            stats.rays++
            if((pos?1:-1)*at(H,s)>=0)throw Error("not strict on support "+S)
        }
    }
    for(let i=0;i<data.length;i++){
        stats.supports[0]++;test([i],[one])
        for(let j=i+1;j<data.length;j++){
            stats.supports[1]++
            for(let row of M)test([i,j],[row[j],mul(row[i],-1n)])
            for(let k=j+1;k<data.length;k++){
               stats.supports[2]++
               test([i,j,k],[minor(j,k),minor(k,i),minor(i,j)])
            }
        }
    }
    if(h.reduce((a,b)=>a+b,0n)<=0n)throw Error("wrong global sign")
    return stats
}
const tag=[[0,1,2,3],[1,0,4,5],[6,7,0,-1],[8,9,-1,1]]
const data=Array.from({length:10},()=>[0n,0n,0n,0n])
const k=[5n,13n,0n,32n]
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let z=tag[i][j];if(z<0)continue
   let mass=z>=2?26n:(i<2?25n:50n)
   for(let a=0;a<2;a++)for(let b=0;b<2;b++){
       data[z][2*a+b]+=mass*(a?k[i]:32n-k[i])*(b?k[j]:32n-k[j])
   }
}
const C=[21371n,152588n,205564n,101231n]
const h=[25n*432053n,25n*567947n,...[0,2,1,3,0,1,2,3].map(j=>-26n*C[j])].map(v=>v-1n)

console.log(verify(data,h))
