# Exact divisible additive code generator on the h=j−1 diagonal — dual/quotient spread construction
Independent root audit, 2026-12-24. Primary Sascha Kurz arXiv:2611.41770v2 https://arxiv.org/html/2611.41770v2, Lemmas4.2,5.3 and section5.3 Theorem5.17. Source theorem range h≥j+2 (plus special case), not this h=j−1. Scoped result: every prime power q≥h+1, h≥3, Δ=q^(2h+1), length n=q(q+1)(q^(2h)+q^h+1)−1 is actual faithful Δ-divisible additive-code base length. No all h<j taxonomy, historic priority unconfirmed. q7 h5 n=15,819,555,191.
 
## Root mathematical audit
H=q^h. Flags F0,F2,C vector dims3h+1,3h−1,2h+1, point multiset (q−1)χ_F0+q²χ_F2+Hχ_C is q^(3h)-divisible by hyperplane deficit and contains [h]_q n points by geometric sum. Lemma4.2 turns actual h-partition into faithful Δ code.
Pencil q+1 hyperplanes through F2: incidence χ_F0+qχ_F2; dimension3h hspread exists. Remove q−1 copies, leaves qχ_F2+Hχ_C. F2=B⊕E, dimB=2h, dimE=h−1, B⊂C,C=B⊕e0. Identify B=F_(q^(2h)), B0 degree-h subfield, E independent copy of complement of Fq in B0. For every b outside B0, S_b={(b(x+t),x):x∈E,t∈Fq} is h-dimensional (projection reveals x, t independent). At x≠0 every y outside B0 occurs q times, each nonzero x+t yields unique b, no B0 point; at x=0,y outside B0 q−1 occurrences. Residual Hχ_C+qχ_W0+χ_B−χ_B0 where W0=B0⊕E. Ordinary B hspread containing B0 removes χ_B−χ_B0. W0 dim2h−1 choose any line L in C∩W0. 
New step: quotient W0/L dim2h−2 admits (h−1)-spread. Preimages are hspaces with every point outside L once, L H/q+1 times. Equivalently dual spread annihilator. q repeats give qχ_W0+Hχ_L, leaving H(χ_C−χ_L). Quotient C/L dim2h has hspread. For each member choose linear section, all H graph maps from hspace to L give hspaces; each nonzero quotient x and fixed L value occurs H/q times by linear evaluation. q repeats give H(χ_C−χ_L). Complete actual construction; previous rank obstruction does not apply, no rank extension.
Irreducibility independent of earlier Apéry: source necessary (N1) section5.3: [h]n must have nonnegative leading canonical coefficient in S_q(3h)-adic expansion, digits 0..q−1 except leading. Target digits d0=q−1,d2=1,dh=1, leading zero. q s_i=s_(i+1)+q s_(3h), so in sum of two nonnegative leading expansions any nonleading carry adds positive leading mass, impossible. Summands split digits componentwise. Mod [h], s0,s_h≡1, s2≡−q. Multiple of [h] requires d0+dh−q d2=0 modulo [h]; since in [-q,q] and [h]>q, equality forces all-zero or all three full. Thus irreducible already N1, real code base length. Also minimum congruent residue since Δ itself is real positive length; smaller congruent real length would decompose. No full A>0 claim.
 
## Independent execution
C++ independently chooses irreducible polynomials by trial factor rejection. q5,h3 actual S_b incidence all390,624 nonzero vectors B⊕E, exact q/q−1 exterior, zero mismatches. Quotient graph spreads q5 degree2/3 cover624 and15624 nonzero each exactly once. q7 degree4 independently selected x^4+x+1, 5,764,800 quotient vectors exactly once, no mismatch. All620 q5 h3 graph-map fiber counts over all nonzero x and each L value exact. Original separate q7 tower checker also agrees; general proof supplies all parameters. No claimed complete huge coordinate enumeration.

## Original proof sections
# ALL Aq+1 diagonal actual: dual spread closure, bypasses rank-extension failures

## Length and irreducibility (preserved prior)
H=q^h,Q=qH,Δ=qH²,j=h+1. A=q+1,d=0,u=b+a q² with b=q−1,a1, length
n=(q+1)Δ+(q²+q)H+(q²+q−1)=q(q+1)(H²+H+1)−1.

## Pencil and subfield-reserved graph reduction (prior valid, rest new)
In F0, the q+1 hyperplanes through F2 have dimensions3h; sum incidence χ_F0+qχ_F2. Each hyperplane has hspread by F_{q^h} field reduction. Remove q−1 copies of all these spread partitions, leaves qχ_F2+Hχ_C.
Write F2=B⊕E, B dim2h⊂C, E dimh−1, C=B⊕e0 for a line e0⊂E. Identify B=F_{q^{2h}}, B0=F_{q^h} subfield, E with a complement to Fq in B0. This identification of E is independent external coordinate copy. For each b∈B\B0, take hspace S_b={(b(x+t),x):x∈E,t∈Fq}. Rank h because b≠0 and projection x, kernel line bFq. At fixed x≠0, every x+t in B0*, multiplication bijects B\B0, hence each y∉B0 occurs q times, y∈B0 zero. At x0,y∉B0, q−1 incidences (t≠0), y∈B0 zero. Thus subtracting exact S_b leaves Hχ_C+qχ_W0+χ_B−χ_B0, W0=B0⊕E dim2h−1. Desarguesian hspread of B includes B0; remove all other subspaces, leaving **Hχ_C+qχ_W0**. T=C∩W0=B0⊕e0 dimh+1. Earlier solution of this residual used rank-deficient nonuniform M+X; new approach below avoids it.

## NEW dual spread closure
Choose ANY line L⊂T. In W0* choose hyperplane Y=L⊥ dim2h−2, which admits (h−1)-spread via F_{q^{h−1}} field reduction. The annihilators D⊥ in W0 of all spread members D are hspaces containing L. Each nonzero point of L is in all H/q+1 spread annihilators. For nonzero x∉L, evaluation on Y is nonzero, hence Y∩x⊥ hyperplane (dim2h−3); each such hyperplane contains exactly one spread member. Proof: a spread h'=h−1 member either wholly in hyperplane or intersects in dimh'−1. If t wholly contained, [2h'−1]=t[h']+(q^{h'}+1−t)[h'−1] gives t=1; trivial h'=1 works too. Therefore annihilated hspace incidence χ_W0+(H/q)χ_L. Equivalently their quotients by L form an (h−1)-spread of W0/L, via dual spread annihilation.
Take q repeats: exactly qχ_W0+Hχ_L. Subtract from residual leaves **H(χ_C−χ_L)**.
Quotient C/L dimension2h admits ordinary hspread. For each hspace D of quotient, choose a linear complement lift D0 of L in preimage; all q^h=H graph maps D0→L yield hspaces avoiding L, actual point outside L in that preimage belongs to exactly q^{h−1}=H/q graph subspaces (linear evaluation at nonzero x has q^{h−1} solutions). Since quotient spread partitions nonzero vectors, all these graph subspaces incidence (H/q)(χ_C−χ_L). Repeat q times yields exactly H(χ_C−χ_L). Thus residual partitions completely, restore above exterior pencils and subfield layers. Entire point multiset h-partitionable; source Lemmas4.2,5.3 imply faithful Δ-divisible code. This is elementary all-q general theorem, no M rank/ratio condition. h≥3 scope ensures u=b+q²<H, actual statement prior diagonal families.
 
## Why not contradict earlier obstructions
Dual spread hspaces in W0 have differing projected ranks and cover W0 uniformly except L; they are not the ordinary per-projected-subspace graph packets whose fixed local normal capacity was previously insufficient. More importantly, the overlap C∩W0 is exploited by leaving a *single high line* deficit then dissolving it by quotient spread in C, rather than local hyperplane repair in T. All rank-extension negative results are correct as scoped but no longer needed for actual diagonal existence. The initial S_b construction is nonuniform across B0 reserve (same valid prior step), but final closure is new and much simpler.
 
## Fresh h5 q7 actual check
H=7^5=16807, n=7·8·(16807²+16807+1)−1=15819555191. W0/L dimension8, use F_{7^4}² graph spread with F49=F7[θ], θ²=3, F2401=F49[α], α²=1+θ (nonsquare norm5). For each a∈F2401 and x≠0 count graph pair (x,a x); then vertical pairs (0,y), y≠0. Direct integer count all **5,764,800** nonzero quotient vectors, exactly1, mismatch0. This independently checks actual annihilated-spread quotient incidence (choose dual spread annihilators corresponding to tested quotient spread). In W0, q times quotient spread lift gives hspaces count16814, incidence at L16814=H+q, outside L q as proven. 
For final C/L hspread (Desarguesian ordinary field), graph evaluation check in lift D0⊕L dim6 for six distinct nonzero x coefficient vectors in F7⁵: [1,0,0,0,0],[0,0,0,0,1],[1,2,3,4,5],[6,6,6,6,6],[0,3,0,1,0],[2,0,4,0,3]; enumerate all16807 linear coefficient maps, each of7 values count2401, 42 fiber counts all exact. General linear evaluation proof for all vectors. Initial pencil/subfield layers and C quotient spread restored by exact incidence identities, not full original massive enumeration.
 


## Independent C++ verifier
```cpp
#include<bits/stdc++.h>
using namespace std;
struct Field{int q,h,N;vector<int> f;Field(int q,int h,vector<int> f):q(q),h(h),f(f){N=1;for(int i=0;i<h;i++)N*=q;}
 int mul(int a,int b){int A[8]={},B[8]={},C[16]={};for(int i=0;i<h;i++){A[i]=a%q;a/=q;B[i]=b%q;b/=q;}for(int i=0;i<h;i++)for(int j=0;j<h;j++)C[i+j]=(C[i+j]+A[i]*B[j])%q;for(int i=2*h-2;i>=h;i--)for(int j=0;j<h;j++)C[i-h+j]=(C[i-h+j]-C[i]*f[j]%q+q)%q;int x=0,p=1;for(int i=0;i<h;i++){x+=p*C[i];p*=q;}return x;}
 int pow(int a,int b){int z=1;while(b){if(b&1)z=mul(z,a);a=mul(a,a);b>>=1;}return z;}
};
vector<int> poly(int q,int h){ // irreducible by divisibility by every monic smaller factor up to h/2
 int N=1;for(int i=0;i<h;i++)N*=q;for(int k=1;k<N;k++){vector<int> f(h+1);int z=k;for(int i=0;i<h;i++){f[i]=z%q;z/=q;}f[h]=1;if(!f[0])continue;bool ok=true;for(int d=1;d<=h/2&&ok;d++){int M=1;for(int i=0;i<d;i++)M*=q;for(int v=0;v<M;v++){vector<int> g(d+1);int z=v;for(int j=0;j<d;j++){g[j]=z%q;z/=q;}g[d]=1;vector<int> r=f;for(int j=h;j>=d;j--){int c=r[j];for(int i=0;i<=d;i++)r[j-d+i]=(r[j-d+i]-c*g[i]%q+q)%q;}if(count(r.begin(),r.end(),0)==h+1){ok=false;break;}}}if(ok){f.pop_back();return f;}}throw 1;}
long long spread(int q,int h){Field F(q,h,poly(q,h));int N=F.N;vector<unsigned char>C((long long)N*N);for(int a=0;a<N;a++)for(int x=1;x<N;x++)C[x+N*F.mul(a,x)]++;for(int y=1;y<N;y++)C[N*y]++;long long bad=0;for(size_t x=1;x<C.size();x++)bad+=C[x]!=1;assert(!bad);cerr<<"spread q"<<q<<" h"<<h<<" fieldpoly ";for(int x:F.f)cerr<<x<<",";cerr<<" points "<<C.size()-1<<" bad "<<bad<<"\n";return C.size()-1;}
int main(){int q=5,h=3;Field F(q,h,poly(q,h));int H=F.N,B=H*H,E=H/q;vector<unsigned char> C(B*E);
for(int by=1;by<H;by++)for(int bx=0;bx<H;bx++)for(int x=0;x<E;x++)for(int t=0;t<q;t++){int z=q*x+t, yx=F.mul(bx,z),yy=F.mul(by,z);C[(yx+H*yy)+B*x]++;}
long long cases=0;for(int x=0;x<E;x++)for(int y=0;y<B;y++){if(x==0&&y==0)continue;int yy=y/H;int expected=yy?(x? q:q-1):0;assert(C[y+B*x]==expected);cases++;}
cout<<"outer S_b actual incidence "<<cases<<"\n";spread(5,2);spread(5,3);spread(7,4);
long long ntests=0;for(int x=1;x<H;x++){vector<int>c(q);for(int a=0;a<H;a++){int z=x,w=a,sum=0;for(int i=0;i<h;i++){sum+=(z%q)*(w%q);z/=q;w/=q;}c[sum%q]++;}for(int k:c){assert(k==H/q);ntests++;}}
cout<<"all q5 h3 final graph-map fibers "<<ntests<<"\n"; }
```
