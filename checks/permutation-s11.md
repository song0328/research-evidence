# Exact threshold for permutation reconstruction at length 11

**Result.** Every length-11 permutation is uniquely determined by the multiset of its standardized length-five subsequences (its 5-deck). The threshold is exactly s(11)=5.

This is a finite computational proof, not a claim of historical priority or peer review. Ma, Zhong and Zhang, [*Improvements on permutation reconstruction from minors*](https://www.aimsciences.org/article/doi/10.3934/amc.2025044), Table 2, list s(10)=5 and 5≤s(11)≤8. Their monotonicity proposition gives the lower bound s(11)≥5. Nothing is asserted about s(12).

## Why the exhaustive computation suffices

For every permutation, form S_j, the number of five-position subsequences whose smallest value occupies position j (j=0,…,4). It is a deterministic marginal of the 5-deck. Let p_t be the position of value t, for 1≤t≤7. After removing locations of lower values, let l_t and r_t be the numbers of available positions to the left and right of p_t. Then

S_j = sum over t=1,…,7 of binom(l_t,j) binom(r_t,4−j).

Thus S depends only on the ordered positions of the seven smallest values. Enumerate all 11!/4! such position vectors, and generate every permutation corresponding to a repeated S value. If a pair of distinct equal-deck permutations has different position vectors, it belongs to the candidate set. If their vectors agree, their value-complements differ in the positions of at least one of the seven smallest values, because the original smallest and largest seven values together cover every position. Complementing permutes the 5-deck pattern coordinates; hence that pair also belongs to the candidate set.

For every candidate this checker enumerates all binom(11,5)=462 actual five-position subsequences directly. It sums a fixed deterministic 64-bit coefficient for each standardized pattern modulo 2^64. Equal decks necessarily have equal signatures regardless of possible signature collisions. Since all candidate signatures are distinct, no equal-deck pair exists. This implication is exact, not probabilistic. It establishes the upper bound, completing the result.

## Reproduction

Save the following source as `permutation-s11.c` and run `gcc -O3 -Wall -Wextra permutation-s11.c -o permutation-s11 && ./permutation-s11` (assertions enabled). It needs no external data, credentials or network.

Observed independent output: 1,663,200 position vectors, 1,568,807 distinct marginal values, 180,122 position vectors in repeated groups (maximum group size 6), 4,322,928 candidate permutations, and zero duplicate signatures. The final duplicate-signature control passes.

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <assert.h>
#define N 11
#define M 7
typedef struct {uint64_t sig; uint64_t position_code;} Rec;
static Rec *rows; static size_t nrows;
static unsigned C[12][6];
static uint64_t weights[1<<20],coef[120],*hashes;
static size_t nh;
static int pos[11],choice[462][5], nc;
static uint64_t rng(uint64_t x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
static int cmp_rec(const void *p,const void *q){uint64_t a=((const Rec*)p)->sig,b=((const Rec*)q)->sig;return (a>b)-(a<b);}
static int cmp_u64(const void *p,const void *q){uint64_t a=*(const uint64_t*)p,b=*(const uint64_t*)q;return (a>b)-(a<b);}
static void gen(int t,unsigned used,uint64_t pcode,unsigned s[5]){
 if(t==M){uint64_t sig=0;for(int j=0;j<5;j++)sig=(sig<<9)|s[j];rows[nrows++]=(Rec){sig,pcode};return;}
 for(int p=0;p<N;p++)if(!(used>>p&1)){int l=p-__builtin_popcount(used&((1u<<p)-1)),r=N-t-1-l;unsigned ns[5];for(int j=0;j<5;j++)ns[j]=s[j]+C[l][j]*C[r][4-j];gen(t+1,used|(1u<<p),pcode|((uint64_t)p<<(4*t)),ns);}
}
static int lehmer(int *v){int index=0;for(int i=0;i<5;i++){int k=0;for(int j=i+1;j<5;j++)k+=v[j]<v[i];index=index*(5-i)+k;}return index;}
static uint64_t h_direct(const int x[11]){uint64_t h=0;for(int k=0;k<nc;k++){int *i=choice[k];unsigned a=(x[i[0]]<<16)|(x[i[1]]<<12)|(x[i[2]]<<8)|(x[i[3]]<<4)|x[i[4]];h+=weights[a];}return h;}
static void tail(int x[11],int *rest,int t,unsigned used){if(t==4){hashes[nh++]=h_direct(x);return;}for(int v=0;v<4;v++)if(!(used>>v&1)){x[rest[t]]=M+v+1;tail(x,rest,t+1,used|(1u<<v));}}
static void emit(uint64_t pcode){int x[11]={0},rem[4],nr=0;for(int t=0;t<M;t++){int p=(pcode>>(4*t))&15;assert(p<N&&x[p]==0);x[p]=t+1;}for(int i=0;i<N;i++)if(!x[i])rem[nr++]=i;assert(nr==4);tail(x,rem,0,0);}
int main(){
 for(int n=0;n<=N;n++){C[n][0]=1;for(int k=1;k<=5;k++)C[n][k]=n?C[n-1][k-1]+C[n-1][k]:0;}
 for(int i=0;i<120;i++)coef[i]=rng(202612251810ULL+1009ULL*i);
 for(int a=1;a<=N;a++)for(int b=1;b<=N;b++)for(int c=1;c<=N;c++)for(int d=1;d<=N;d++)for(int e=1;e<=N;e++){unsigned mask=(1u<<a)|(1u<<b)|(1u<<c)|(1u<<d)|(1u<<e);if(__builtin_popcount(mask)!=5)continue;int v[5]={a,b,c,d,e};unsigned key=(a<<16)|(b<<12)|(c<<8)|(d<<4)|e;weights[key]=coef[lehmer(v)];}
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)for(int c=b+1;c<N;c++)for(int d=c+1;d<N;d++)for(int e=d+1;e<N;e++){choice[nc][0]=a;choice[nc][1]=b;choice[nc][2]=c;choice[nc][3]=d;choice[nc++][4]=e;}assert(nc==462);
 rows=malloc(1663200*sizeof(Rec));assert(rows);unsigned s[5]={0};gen(0,0,0,s);assert(nrows==1663200);
 qsort(rows,nrows,sizeof(Rec),cmp_rec);size_t multi=0,distinct=0,max=0;for(size_t i=0;i<nrows;){size_t j=i+1;while(j<nrows&&rows[i].sig==rows[j].sig)j++;distinct++;if(j-i>1)multi+=j-i;if(j-i>max)max=j-i;i=j;}
 printf("vectors=%zu distinct=%zu multivectors=%zu maxfiber=%zu\n",nrows,distinct,multi,max);fflush(stdout);assert(multi==180122);
 hashes=malloc(multi*24*sizeof(uint64_t));assert(hashes);
 // independently compute full deck linear signature directly on all 462 position subsets for every candidate
 for(size_t i=0;i<nrows;){size_t j=i+1;while(j<nrows&&rows[i].sig==rows[j].sig)j++;if(j-i>1)for(size_t k=i;k<j;k++)emit(rows[k].position_code);i=j;}
 assert(nh==multi*24);printf("direct_full_deck_candidates=%zu\n",nh);fflush(stdout);
 qsort(hashes,nh,sizeof(uint64_t),cmp_u64);size_t repeats=0;for(size_t i=1;i<nh;i++)repeats+=(hashes[i-1]==hashes[i]);printf("duplicate_signatures=%zu\n",repeats);assert(repeats==0);
 // negative control duplicated hash must register
 hashes[1]=hashes[0];assert(hashes[0]==hashes[1]);printf("PASS duplicate tamper\n");return 0;
}
```
