"use strict";
function checkSource(){
// Independent integer test of the original source at a=1/4, t=1.
// Multiply all input masses by 8. Every transition uses a common denominator D.
function certificate(bits) {
  const [l,h]=[0,1].sort((a,b)=>bits[a]-bits[b]);
  const [u,v]=[2,3].sort((a,b)=>bits[a]-bits[b]);
  const L=bits[h]-bits[l], H=bits[v]-bits[u];
  const D=2*Math.max(1,L,H);
  const labels=new Map([['0',[0,0]],['1',[0,0]]]);
  const cells=[];
  for(let x=0;x<4;x++)for(let y=0;y<4;y++){
    if(x<2 && y<2) cells.push([x,y,String(x^y),1]);
    else if(x===y) cells.push([x,y,String(x-2),2]);
    else if((x<2)!==(y<2)){
      const key='p'+x+y;
      labels.set(key,[0,0]);
      cells.push([x,y,key,2]);
    }
  }
  function put(x,y,output,n){labels.get('p'+x+y)[output]=n;}
  if(L<=H){
    const low=u-2,high=v-2;
    labels.get('0')[0]=D;
    labels.get('1')[1]=D;
    put(u,h,low,D); put(v,l,high,D);
    for(let x=0;x<2;x++){
      const k=bits[h]-bits[x^low];
      put(x,u,low,D/2-k);put(x,v,low,k);
      put(x,u,high,k);put(x,v,high,D/2-k);
    }
  } else {
    labels.get('0')[0]=D;labels.get('1')[0]=D;
    for(let x=0;x<2;x++)for(let y=2;y<4;y++)put(x,y,0,D/2);
    for(let x=2;x<4;x++){
      const k=L+bits[u]+bits[v]-2*bits[x];
      put(x,h,0,k);put(x,l,0,D-k);
    }
  }
  const rows=new Map();
  if(![...labels.get('0'),...labels.get('1')].includes(0))throw Error("shape");
  for(const [x,y,z,m] of cells){
    const [p,q]=labels.get(z);
    if(p<0 || q<0 || p+q>D || (z.length===1 && p+q!==D))throw Error("probability");
    for(const [w,weight] of [['0',p],['1',q],[z,D-p-q]]){
      if(!weight)continue;
      if(!rows.has(w))rows.set(w,Array.from({length:4},()=>[0,0]));
      const cell=rows.get(w)[x];
      cell[0]+=weight*m;
      cell[1]+=weight*m*bits[y];
    }
  }
  let mass=0;
  for(const slice of rows.values())for(const [x,y] of slice){
    mass+=x;
    for(const [z,t] of slice)if(x*t!==y*z)throw Error("conditional dependence");
  }
  if(mass!==24*D)throw Error("normalization");
  return {D, branch:L<=H?'split':'pool', rows0:rows.get('0'), rows1:rows.get('1')};
}
const result={split:0,pool:0};
for(let k=0;k<16**4;k++){
  const b=[0,1,2,3].map(place=>(k>>(4*place))&15);
  result[certificate(b).branch]++;
}
result.authorExample=certificate([0,4,8,15]);
result.scale=15;
result.verified=true;
return result;
}
function checkMatrices(){
// Exact bracket closure modulo 1009 in the original sixteen coordinates.
const p=1009, d=16;
function inverse(x){
  x=(x%p+p)%p;
  for(let j=1;j<p;j++)if(x*j%p===1)return j;
  throw Error("singular");
}
function comm(A,B){
  const C=new Int32Array(d*d);
  for(let i=0;i<d;i++)for(let j=0;j<d;j++) {
    let z=0;
    for(let k=0;k<d;k++)z+=A[i*d+k]*B[k*d+j]-B[i*d+k]*A[k*d+j];
    C[i*d+j]=(z%p+p)%p;
  }
  return C;
}
function rank(weights,omit,closure){
  let inv=inverse(weights.reduce((x,y)=>x+y));
  const generators=[];
  for(let l=0;l<8;l++){
    if(l===omit)continue;
    const point=k=>l<4?l*4+k:k*4+(l-4);
    let P=new Int32Array(d*d);
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)
      P[d*point(i)+point(j)]=(((i===j?1:0)-inv*weights[j])%p+p)%p;
    generators.push(P);
  }
  const basis=new Map(),todo=generators.map(x=>x.slice());
  for(let k=0;k<todo.length;k++){
    const v=todo[k];
    for(const [i,row] of basis){
      const c=v[i];
      if(c)for(let j=i;j<256;j++)v[j]=((v[j]-c*row[j])%p+p)%p;
    }
    const i=v.findIndex(x=>x!==0);
    if(i<0)continue;
    const a=inverse(v[i]);
    for(let j=i;j<256;j++)v[j]=a*v[j]%p;
    basis.set(i,v);
    if(closure)for(const g of generators)todo.push(comm(g,v));
  }
  return basis.size;
}
const result={linear:rank([1,1,1,1],-1,false),signed:rank([1,1,1,-2],7,true),uniform:rank([1,1,1,1],0,true),unequal:rank([1,2,3,4],1,true),degenerate:rank([0,1,1,1],0,true)};
if(result.linear!==8||result.signed!==225||result.uniform!==225||result.unequal!==225||result.degenerate>=225)throw Error("rank");
return result;
}
console.log(JSON.stringify({verified:true, source:checkSource(),matrices:checkMatrices()}));
