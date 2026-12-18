function verifyComparison(d){
 let n=1<<d,ct=0
 for(let p=0;p<n;p++)for(let q=0;q<n;q++){
   let match=[]
   for(let j=1;j<=d;j++){
       let x=p>>(d-j),y=(q>>(d-j))^1
       if(x===y)match.push(1-(x&1))
   }
   if(p===q)match.push(0)
   if(match.length!==1||match[0]!==Number(p<q))throw Error("comparator")
   ct++
 }
 return ct
}
function verifyFourier(t=1){
 // One hidden bit. Each query is a table of two bits.
 // Enumerate all local response functions and the two possible labels.
 let best=0,ct=0
 for(let f=0;f<16;f++)for(let g=0;g<16;g++){
   let w=0
   for(let b=0;b<=1;b++)for(let T=0;T<4;T++)for(let U=0;U<=1;U++)for(let rnd=0;rnd<=1;rnd++){
      let S=((U^((T>>b)&1))<<b)|(rnd<<(1-b))
      if((((f>>T)^(g>>S))&1)===U)w+=b===0?3:2
   }
   if(w>64)throw Error("soundness")
   best=Math.max(w,best);ct++
 }
 if(best!==64)throw Error("not tight")
 return {strategies:ct,best,total:80}
}
function verifyIntersection(){
 let ct=0
 for(let w=0;w<2;w++)for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let T=0;T<4;T++)for(let S=0;S<4;S++){
  let hist=Array(16).fill(0)
  for(let p=0;p<16;p++){
    let vec=0
    for(let j=0;j<2;j++)vec+=(((T>>(a^j^w))^(p>>(2*a+j)))&1)<<j
    for(let i=0;i<2;i++)vec+=(((S>>(i^b^w))^(p>>(2*i+b)))&1)<<(2+i)
    hist[vec]++
  }
  for(let s=0;s<16;s++){
    let good=(((s>>b)^(s>>(2+a))^((T^S)>>(a^b^w)))&1)===0
    if(hist[s]!==2*Number(good))throw Error("wrong masking")
  }
  ct++
 }
 return ct
}
console.log(verifyComparison(9),verifyFourier(),verifyIntersection())
