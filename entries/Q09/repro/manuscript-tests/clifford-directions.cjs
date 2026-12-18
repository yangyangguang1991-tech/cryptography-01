const N=100000000n, F=(a,b)=>a*b/N, C=(a,b)=> (a*b+N-1n)/N,
      R=(a,b)=>(a*N+b-1n)/b;
function sq(x){
 let i=0n,j=N+1n;
 while(j-i>1n){let k=(i+j)/2n;if(k*k<=x*N)i=k;else j=k;}
 return i;
}
let count=0,depth=0;
function box(A,B,T,U,P,Q,k){
 count++;depth=Math.max(depth,k);
 let d2=N-C(B,B),D2=N-F(A,A);
 if(2n*Q*D2<N*N||P*(N+2n*A)>N*N)return;
 let t2=F(T,T),u2=C(U,U),
     h=N-2n*t2+R(C(t2,t2),d2),g=N-2n*u2+F(u2,u2)*N/D2;
 if(h<N/4n)return;
 let D=sq(D2)+1n,v=sq(N-t2)+1n,x=C(B,v)+C(D,U);if(x>N)x=N;
 if(P*(2n*N-x)>N*N)return;
 let M=D+C(C(B,U),v)-F(F(A,A),t2)*N/D,
     L=C(U,M),L2=C(L,L),c=R(2n*(N-P),N-C(P,x)),den=N-C(C(Q,Q),L2);
 let first=g>N/2n||C(c,h<N/2n?h:N/2n)+C(Q,L2)<=N;
 let second=h<N/2n||(den>0n&&c<=2n*N&&
     F(2n*N-c,2n*N-R(u2,d2))>=
     C(C(Q,C(M,M)),N+R(2n*h-N,den)));
 if(first&&second)return;
 if(k>=50)throw Error([A,B,T,U,P,Q,h,g,x,M,c,first,second].join());
 let a=(A+B)/2n,t=(T+U)/2n,p=(P+Q)/2n;
 if(2n*(U-T)>=B-A&&2n*(U-T)>=Q-P){box(A,B,T,t,P,Q,k+1);box(A,B,t,U,P,Q,k+1)}
 else if(B-A>=Q-P){box(A,a,T,U,P,Q,k+1);box(a,B,T,U,P,Q,k+1)}
 else {box(A,B,T,U,P,p,k+1);box(A,B,T,U,p,Q,k+1)}
}
box(0n,35400000n,0n,80000000n,N/2n,N,0);
console.log([count,depth]);
