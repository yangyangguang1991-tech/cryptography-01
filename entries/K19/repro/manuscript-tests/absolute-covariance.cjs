"use strict";
const seq=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0);
let checks=0,cases=0,masks=0,worst=0;
function eq(x,y){checks++;worst=Math.max(worst,Math.abs(x-y));if(Math.abs(x-y)>2e-9)throw Error([x,y])}
function le(x,y){checks++;if(x>y+2e-9)throw Error([x,y])}
function run(x,P){
 let n=P.length,q=(x-1)/(2*(x+1)),rho=1/(x-1);
 const C=[1,1,-1,-1],L=[1,-1,0,0],H=[0,0,1,-1];
 // Larger test frequencies keep the finite covariances visible.
 const S=[.72,.43,.38,.16],J=[L,L,H,H];
 const B=(i,j,p)=>(1+Math.sqrt(1+S[i]**2)+rho*p*S[i]*S[j])/Math.sqrt((2+S[i]**2)*(2+S[j]**2));
 const F=seq(4**n).map(w=>S.map((s,i)=>{
   let a=1,b=1;
   for(let k=0;k<n;k++){
      let z=(w>>(2*k))&3;
      [a,b]=[a*C[z]-b*s*J[i][z],b*C[z]+a*s*J[i][z]];
   }
   return a/Math.sqrt(2*(q*(2+s*s))**n);
 }));
 function site(p){
   let cells=seq(7).map(()=>[]);
   function put(i,j,r,m){if(m>0)cells[r].push([i,j,m/(8*(1+x))])}
   for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     if(i>=2&&j>=2&&i!==j)continue;
     let same=(i<2)===(j<2),h=i<2&&j<2?i^j:Math.max(i,j)-2;
     let a=i===j&&i>=2?2:1;
     put(i,j,h,p*a);put(i,j,2,(1-p)*a);
     if(!same)put(i,j,3+i,x-1);
   }
   return cells;
 }
 const sites=P.map(site),Z=()=>seq(4).map(()=>0),ZZ=()=>seq(4).map(Z);
 let ab=ZZ(),means=ZZ(),cov=ZZ(),ED=0,M=0,Va=0,Vb=0;
 let cells=Array(n);
 function inspect(depth){
   if(depth<n){
     for(let c of sites[depth])if(c.length){cells[depth]=c;inspect(depth+1)}
     return;
   }
   let p=0,a=Z(),b=Z(),joint=ZZ();
   function raw(k,u,v,w){
    if(k<n){for(let [i,j,m] of cells[k])raw(k+1,4*u+i,4*v+j,m*w);return}
    p+=w;
    for(let i=0;i<4;i++){
      a[i]+=w*F[u][i];b[i]+=w*F[v][i];
      for(let j=0;j<4;j++)joint[i][j]+=w*F[u][i]*F[v][j];
    }
   }
   raw(0,0,0,1);masks++;M+=p;
   Va+=sum(a)**2/p;Vb+=sum(b)**2/p;
   let D=[0,0];
   for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     let c=joint[i][j]-a[i]*b[j]/p;
     if((i>>1)!==(j>>1))eq(c,0);
     D[i>>1]+=c;
     ab[i][j]+=joint[i][j];means[i][j]+=a[i]*b[j]/p;cov[i][j]+=Math.abs(c);
   }
   eq(D[0]*D[1],0);ED+=sum(D);
 }
 inspect(0);eq(M,1);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let h=i>=2&&j>=2,m=Math.sqrt((2+S[i]**2)*(2+S[j]**2));
   let prod=p=>(-2+(h?rho*p*S[i]*S[j]:0))/m;
   eq(ab[i][j],.5*prod(1)**n);eq(means[i][j],.5*P.reduce((s,p)=>s*prod(p),1));
   if((i>>1)===(j>>1)){
     let A=P.reduce((s,p)=>s*B(i,j,p),1);
     let W=h?B(i,j,1)**n-A:A-B(i,j,0)**n;
     le(.25*W,cov[i][j]);le(cov[i][j],W);
   }
 }
 let R=1+rho*(sum(P)/n)*S[2]**2/(2+S[2]**2);
 le(Va,16*R**n);le(Vb,16*R**n);le(Math.abs(ED),16);
 eq(ED,sum(ab.map(sum))-sum(means.map(sum)));cases++;
}
for(let x of [3,4,9])for(let p of [[0,0],[1,1],[0,1],[.2,.9],[.4,.6,.7,.9]])run(x,p);
for(let x of [3,4,5,8]){
 let r=1/(x-1),p=r/8,sL=r*p,sH=sL**2/4;
 let b=(s,t,y)=>(1+Math.sqrt(1+s*s)+r*y*s*t)/Math.sqrt((2+s*s)*(2+t*t));
 let A=b(sL,r*p*sL,0)**(1-p)*b(sL,r*p*sL,1)**p;
 let B=b(sH,r*sH,1),R=y=>1+r*y*sH*sH/(2+sH*sH);
 if(!(A>R(1)**2&&B>R(p)**2))throw Error([x,A,B,R(1),R(p)]);
}
console.log(JSON.stringify({cases,checks,masks,worst}));
