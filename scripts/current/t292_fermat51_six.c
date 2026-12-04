/* t292: exhaustive 8-letter Hodge characters of the Fermat sixfold of degree 51.
   Multisets a1<=...<=a8 in 1..50 with sum 204 (t=1), then sum <t a> = 204 for all 32 units t.
   Prints pairless ones (no a+b=51). */
#include <stdio.h>
int U[32], nu=0; int a[8]; long long nh=0, npl=0;
int gcd(int x,int y){while(y){int r=x%y;x=y;y=r;}return x;}
void check(void){
  for(int k=0;k<nu;k++){int t=U[k],s=0;for(int i=0;i<8;i++)s+=(t*a[i])%51; if(s!=204)return;}
  nh++;
  for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)if(a[i]+a[j]==51)return;
  npl++; for(int i=0;i<8;i++)printf("%d ",a[i]); printf("\n");
}
void rec(int pos,int lo,int rem){
  if(pos==7){ if(rem>=lo && rem<=50){a[7]=rem;check();} return; }
  int left=8-pos;
  for(int v=lo; v*left<=rem && v<=50; v++){ if(rem-v > 50*(left-1)) continue; a[pos]=v; rec(pos+1,v,rem-v); }
}
int main(){ for(int t=1;t<51;t++)if(gcd(t,51)==1)U[nu++]=t; rec(0,1,204);
  fprintf(stderr,"hodge multisets %lld pairless %lld\n",nh,npl); return 0;}
