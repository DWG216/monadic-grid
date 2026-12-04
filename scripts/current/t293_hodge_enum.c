/* enumerate pairless Hodge k-words (multisets, letters 1..m-1) for the Fermat variety of degree m: sum <t a> = m k/2 for all units t */
#include <stdio.h>
#include <stdlib.h>
int m,k,U[200],nu=0,a[16];
int gcd(int x,int y){while(y){int r=x%y;x=y;y=r;}return x;}
void check(void){
  for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(a[i]+a[j]==m)return;
  for(int q=0;q<nu;q++){int t=U[q],s=0;for(int i=0;i<k;i++)s+=(t*a[i])%m; if(2*s!=m*k)return;}
  for(int i=0;i<k;i++)printf("%d ",a[i]); printf("\n");
}
void rec(int pos,int lo,int rem){
  if(pos==k-1){ if(rem>=lo && rem<=m-1){a[pos]=rem;check();} return; }
  int left=k-pos;
  for(int v=lo; v*left<=rem && v<=m-1; v++){ if(rem-v > (m-1)*(left-1)) continue; a[pos]=v; rec(pos+1,v,rem-v); }
}
int main(int c,char**v){ m=atoi(v[1]); k=atoi(v[2]); for(int t=1;t<m;t++)if(gcd(t,m)==1)U[nu++]=t; rec(0,1,m*k/2); return 0;}
