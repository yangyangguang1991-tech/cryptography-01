"use strict";
let cases=0,checks=0,worst=0,records=0;
const sum=a=>a.reduce((x,y)=>x+y,0),seq=n=>Array.from({length:n},(_,i)=>i);
function eq(a,b){worst=Math.max(worst,Math.abs(a-b));checks++;if(Math.abs(a-b)>1e-9)throw Error([a,b])}
const C=(n,k)=>k?C(n-1,k-1)*n/k:1;
const bit=(i,k)=>(i>>k)&1,pop=i=>i?pop(i>>1)+(i&1):0;
function run(k,l,target){
 let p=1,N=1<<k,m=seq(k+1).map(i=>+(i===k)),stops=m.map(()=>0);
 let final=m.map(()=>0);
 for(let h=k;h>=1;h--){
   let r=(1-l)/(1-l**(2*k/h));
   let next=m.map(()=>0);
   for(let j=0;j<=h;j++)for(let i=0;i<=j;i++)
      next[i]+=m[j]*C(j,i)*(r/p)**i*(1-r/p)**(j-i);
   p=r;stops[h]=next[h];next[h]=0;m=next;
 }
 stops[0]=m[0];
 eq(sum(stops),1);eq(stops[0],l**k/(1+l**k));
 let mat=seq(N).map(()=>seq(N).map(()=>0));
 for(let h=0;h<=k;h++){
   let a=h?l**(k/h):1;
   for(let j=0;j<=h;j++)final[j]+=stops[h]*C(h,j)*(1-a*a)**j*a**(2*(h-j));
   for(let H=0;H<N;H++)if(pop(H)===h)for(let S=0;S<N;S++){
     if((-1)**pop(S)!==(h?-target:target))continue;
     records++;
     let w=stops[h]/(C(k,h)*N/2);
     let P=seq(N).map(v=>{
       let z=1;
       for(let i=0;i<k;i++)z*=(1+(bit(v,i)===bit(S,i)?1:-1)*(bit(H,i)?a:1))/2;
       return z;
     });
     for(let u=0;u<N;u++)for(let v=0;v<N;v++)mat[u][v]+=w*P[u]*P[v];
   }
 }
 for(let j=0;j<=k;j++)eq(final[j],C(k,j)*(1-l)**j*l**(k-j));
 for(let u=0;u<N;u++)for(let v=0;v<N;v++)
   eq(mat[u][v],((1-l)/4)**pop(u^v)*((1+l)/4)**(k-pop(u^v)));
 cases++;
}
for(let l of [.1,.5,.7,.9])for(let k=1;k<=5;k++)for(let target of [-1,1])run(k,l,target);

let tails=0,lifts=0,mixed=0,blocks=0;
function weights(v,y){
 if(v===0)return [[0,1]];
 if(y<=-v)return [[-v,1/(1+v)],[1,v/(1+v)]];
 if(y>=v)return [[y,v/(v+y*y)],[-v/y,y*y/(v+y*y)]];
 const r=(v-y*y)/(1-y*y),s=1-r;
 return [[y,s],[-1,(r+y*s)/2],[1,(r-y*s)/2]];
}
function momentLaw(k,l,a,b){
 const v=l**k;
 let expect=seq(1<<k).map(()=>0);
 let p=1,m=seq(k+1).map(i=>+(i===k)),stops=m.map(()=>0);
 let theta=l/a**(1/k);
 for(let h=k;h>=1;h--){
   let r=(1-theta)/(1-(b/a)**(1/h)),next=m.map(()=>0);
   for(let j=0;j<=h;j++)for(let i=0;i<=j;i++)
     next[i]+=m[j]*C(j,i)*(r/p)**i*(1-r/p)**(j-i);
   p=r;stops[h]=next[h];next[h]=0;m=next;
 }
 stops[0]=m[0];
 eq(stops[0],(v-b)/(a-b));eq(sum(stops),1);
 for(let H=0;H<1<<k;H++){
   let h=pop(H),w=stops[h]/C(k,h);
   for(let U=0;U<1<<k;U++){
     let prod=a**(pop(U)/k)*(h?(b/a)**(pop(U&H)/h):1);
     expect[U]+=w*prod;
     if(U===(1<<k)-1)eq(prod,h?b:a);
   }
 }
 for(let U=0;U<1<<k;U++)eq(expect[U],l**pop(U));
 lifts++;
}
function upper(v,y,t){
 if(v===0)return y<=0?1:(t/y)**2;
 if(y<=-v)return 1;
 return y>=v?((t+v/y)/(y+v/y))**2:1-(t-y)*(t-1)/(2*(1+y));
}
function probability(v,y){
 return v===0?+(y<=0):y<=-v?1:y>=v?v/(v+y*y):1-(v+y)/(2*(1+y));
}
for(let k=1;k<=6;k++)for(let l of [0,.25,.5,.9]){
 let v=l**k;
 for(let y of [-1,-(1+v)/2,-v,-v/2,0,v/2,v,Math.sqrt(v),(1+v)/2,1]){
   let law=weights(v,y);
   eq(sum(law.map(([t,p])=>p)),1);
   eq(sum(law.map(([t,p])=>t*p)),0);eq(sum(law.map(([t,p])=>t*t*p)),v);
   eq(sum(law.map(([t,p])=>+(t>=y)*p)),probability(v,y));
   for(let i=-125;i<=125;i++)if(upper(v,y,i/125)+1e-10<+(i/125>=y))throw Error("tail");
   tails++;
 }
 if(!l)continue;
 for(let b of [0,v/3,v*.9])for(let a of [v+(1-v)/4,(1+v)/2,1])momentLaw(k,l,a,b);
 let mu=[[0,.25*(1-v)],[v,.75],[1,.25*v]];
 // Add two further support points with mean v.
 mu=mu.map(([t,p])=>[t,.5*p]).concat([[v/2,(1-v)/(2-v)], [1,v/(2*(2-v))]]);
 let mass=seq(mu.length).map(()=>0),M=sum(mu.map(([q,p])=>p*Math.max(q-v,0)));
 for(let i=0;i<mu.length;i++)for(let j=0;j<mu.length;j++){
    let [b,p]=mu[i],[a,r]=mu[j];
    if(!(b<v&&a>v))continue;
    let w=(a-b)*p*r/M;
    mass[i]+=w*(a-v)/(a-b);mass[j]+=w*(v-b)/(a-b);
 }
 mu.forEach(([q,p],i)=>{if(q===v)mass[i]=p;eq(mass[i],p)});mixed++;
}
for(let l of [.25,.5,.9])for(let x of [-.5,0,.2,.8,1])for(let y of [-.3,0,.3,.9,1]){
 let a=l**2,b=l**3,p=0,q=0;
 for(let [t,u] of weights(a,x))for(let [z,w] of weights(b,y)){
   p+=u*w*+(t>=x)*+(z>=y);q+=u*w*upper(a,x,t)*upper(b,y,z);
 }
 eq(p,probability(a,x)*probability(b,y));eq(q,p);blocks++;
}
console.log(JSON.stringify({cases,checks,records,tails,lifts,mixed,blocks,worst}));
