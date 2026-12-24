# Gordon game: fixed affine replies fail on every prime p>5 — independent root audit

Date: 2026-12-24. Scope: all primes p>5, Black commits to a single affine map of the most recent White step. This is not a result for arbitrary Black strategies and does not settle Isbell's conjecture. Historical priority not established.

## Source check
Tong Niu (2026-12-01), arXiv:2612.15582, §5.2, https://arxiv.org/abs/2612.15582, confirms finite exhaustive ruling out of affine reply rules for n=6..13 (756 rules across sizes). It explicitly restricts these to the computed range; the current proof extends the prime Black-reply part to all primes and gives failure within two Black turns. Isbell 1992 https://doi.org/10.1080/00029890.1992.11995894 and survey https://ftp.gwdg.de/pub/misc/EMIS/journals/EJC/Surveys/ds10.pdf §3.4 give the rule and conjecture. A targeted search located no identical infinite obstruction; not world-first assurance.

## Independent root review
Define legal play from original rules by replay of steps with sets of previously visited positions and used steps, treating revisiting identity as illegal. Independent literal enumeration through prime 101: 26 primes including 2,3,5; 72516 legal-first affine parameters, all rejected after at most second Black turn, and nine legal replies of the composite control Z14 verified. For p=2,3 no first-valid replies; p=5 all ten first-valid replies defeated. Exact polynomial generation from the four inverse-root labels e0,e1, and five prohibited expressions used independent BigInt operations and a fraction-free determinant. All 54 resultant entries in nine nontrivial cases agree; three directly excluded cases checked. The row with e0=-r,e1=r factors P=(r-1)(2r+1), and r≠1. The legal White domain is nonempty since p>5; u=0 repeats the first Black move. The necessary conditions follow from genuine unique roots as slopes are nonzero, with d=±1 handled separately. Integer resultants vanish modulo p for a shared finite root even on degree drop. Remaining gcds have factors only 2 and 3 (or none); root audit accepted.

Independent generated rows (indices 0,1,2,3 = 0,r,-r,-1-r):
```json
{
  "table": [
    {
      "i": 0,
      "j": 1,
      "P": [
        "-1",
        "0",
        "1"
      ],
      "R": [
        "0",
        "0",
        "0",
        "0",
        "27",
        "0"
      ],
      "gcd": "27"
    },
    {
      "i": 0,
      "j": 2,
      "P": [
        "-1",
        "0",
        "-1"
      ],
      "R": [
        "-2",
        "-2",
        "0",
        "512",
        "25",
        "0"
      ],
      "gcd": "1"
    },
    {
      "i": 0,
      "j": 3,
      "P": [
        "-1",
        "-1",
        "-1"
      ],
      "R": [
        "-3",
        "-1",
        "0",
        "12",
        "0",
        "0"
      ],
      "gcd": "12"
    },
    {
      "i": 1,
      "j": 0,
      "P": [
        "-1",
        "1",
        "-1"
      ],
      "R": [
        "-3",
        "-1",
        "-112",
        "37044",
        "1008",
        "-36"
      ],
      "gcd": "4"
    },
    {
      "i": 1,
      "j": 2,
      "P": [
        "-1",
        "1",
        "-2"
      ],
      "R": [
        "-8",
        "-4",
        "12800",
        "29360128",
        "131072",
        "3584"
      ],
      "gcd": "512"
    },
    {
      "i": 1,
      "j": 3,
      "P": [
        "-1",
        "0",
        "-2"
      ],
      "R": [
        "-12",
        "-4",
        "64152",
        "35831808",
        "0",
        "1944"
      ],
      "gcd": "1944"
    },
    {
      "i": 2,
      "j": 0,
      "P": [
        "-1",
        "-1",
        "1"
      ],
      "R": [
        "-1",
        "1",
        "-4",
        "220",
        "0",
        "-20"
      ],
      "gcd": "4"
    },
    {
      "i": 2,
      "j": 1,
      "P": [
        "1",
        "2"
      ],
      "R": [
        "-4",
        "0",
        "-216",
        "-1024",
        "0",
        "-8"
      ],
      "gcd": "8"
    },
    {
      "i": 2,
      "j": 3,
      "P": [
        "-1",
        "-2"
      ],
      "R": [
        "-2",
        "0",
        "27",
        "32",
        "0",
        "1"
      ],
      "gcd": "1"
    },
    {
      "i": 3,
      "j": 0,
      "P": [
        "-2",
        "0",
        "1"
      ],
      "R": [
        "-2",
        "2",
        "7",
        "0",
        "49",
        "-9"
      ],
      "gcd": "1"
    },
    {
      "i": 3,
      "j": 1,
      "P": [
        "-2",
        "0",
        "2"
      ],
      "R": [
        "-8",
        "0",
        "0",
        "0",
        "-1244160",
        "0"
      ],
      "gcd": "1244160"
    },
    {
      "i": 3,
      "j": 2,
      "P": [
        "-2"
      ],
      "R": [
        "0",
        "1",
        "-32",
        "0",
        "-8",
        "-32"
      ],
      "gcd": "8"
    }
  ],
  "checks": [
    [
      2,
      0,
      0
    ],
    [
      3,
      0,
      0
    ],
    [
      5,
      10,
      10
    ],
    [
      7,
      28,
      28
    ],
    [
      11,
      88,
      88
    ],
    [
      13,
      130,
      130
    ],
    [
      17,
      238,
      238
    ],
    [
      19,
      304,
      304
    ],
    [
      23,
      460,
      460
    ],
    [
      29,
      754,
      754
    ],
    [
      31,
      868,
      868
    ],
    [
      37,
      1258,
      1258
    ],
    [
      41,
      1558,
      1558
    ],
    [
      43,
      1720,
      1720
    ],
    [
      47,
      2068,
      2068
    ],
    [
      53,
      2650,
      2650
    ],
    [
      59,
      3304,
      3304
    ],
    [
      61,
      3538,
      3538
    ],
    [
      67,
      4288,
      4288
    ],
    [
      71,
      4828,
      4828
    ],
    [
      73,
      5110,
      5110
    ],
    [
      79,
      6004,
      6004
    ],
    [
      83,
      6640,
      6640
    ],
    [
      89,
      7654,
      7654
    ],
    [
      97,
      9118,
      9118
    ],
    [
      101,
      9898,
      9898
    ]
  ],
  "control": [
    [
      2,
      true
    ],
    [
      5,
      true
    ],
    [
      6,
      true
    ],
    [
      7,
      true
    ],
    [
      8,
      true
    ],
    [
      9,
      true
    ],
    [
      11,
      true
    ],
    [
      12,
      true
    ],
    [
      13,
      true
    ]
  ]
}
```

Scope: exact infinite extension of a finite obstruction. Historical priority and arbitrary winning strategies are unestablished.

## Proof derivation and author checks
# P07 puzzle02 — all-prime affine reply obstruction, author exact (root audit completed above)
Primary: John Isbell, The Gordon Game of a Finite Group, Amer Math Monthly 99 (1992) 567–569, https://doi.org/10.1080/00029890.1992.11995894 . Survey DS10 §3.5 https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS10/pdf/ . Tong Niu, arXiv:2612.15582v1 (2026-12-01), https://arxiv.org/html/2612.15582v1 lines52–65 rules and Isbell conjecture, lines192–207 exact finite work §5.2. It rules out affine replies in n6–13 only, 756 tested, and reports p23 Black via two solvers but no winning witness for p23. No statement of our infinite family identified in targeted search (Isbell + Gordon + affine, AI archives aiXiv/Zenodo/EvidencePress/AIRR/TrureTuring/Luminary/isitsolved); priority unconfirmed. No contact, remote write or paid DREX.

**Theorem.** For every prime p>5, if Black commits to replying to each White step x by the same affine f(x)=ux+c modulo p, White can force that prescribed reply to be illegal on the first or second Black turn. This is a no-fixed-affine-rule theorem, NOT a White winning strategy against arbitrary Black, NOT Black winning conjecture solution, and does not exclude a fallback or state-dependent affine coefficients. Since White opening 1 is legal and prime field scaling normalizes each nonzero opening, even if coefficients are selected after the first opening, the theorem still excludes committing to one pair (u,c) for all subsequent replies.

Proof. Work in F_p. White first step 1. If r=f(1) lies in {0,1,-1}, first reply illegal (stay, repeat step, or return to initial 0). Otherwise visited positions after first pair are 0,1,s=1+r, used nonzero steps 1,r. Second White step x is legal iff
x∉E={0,1,r,-r,-1-r}.
This includes both forbidden repeated steps and repeated positions; duplicates in E harmless. As p>5, E has at most5 elements and there is legal x. If u=0, Black repeats r, fails on any such x. Suppose u≠0 and all legal x have legal Black reply. Since f^{-1}(0), f^{-1}(1) are prohibited replies, each must be in E. Neither equals 1 because f(1)=r∉{0,1}. Choose e0=f^{-1}(0), e1=f^{-1}(1), distinct among four expressions {0,r,-r,-1-r}; if expressions coincide at r, any chosen representative still yields e0≠e1. d=e1−e0≠0; subtract equations, ud=1. With c=r-u, f(e0)=0 gives P(r)=r d+e0−1=0. Thus 12 ordered symbolic pairs exhaust all putative survivors.

If d≠1, f(x)=x has one root, and must be in E because it repeats the just-used White step. With u=1/d and P(r)=0, this condition is
Qfix=∏_{e∈E_sym}[(1−d)e−e0]=0,
where E_sym is the five expressions and repeated values can appear twice. If d≠−1, each equation g(x)=t for t=0,1,s has one root, with g(x)=s+x+f(x) the endpoint after the second prescribed reply. Repeating any visited position is illegal. Thus
Qt=∏_{e∈E_sym}[(d+1)e+d(1+2r−t)−1]=0, t=0,1,1+r.
The collision with the just reached position s+x is already covered by f(x)=0. These are necessary conditions, not asserted sufficient.

Exact algebra table. Each row gives e0→e1; P (after removing r−1 factor in row -r→r, since r≠1); Res(P,d−1), Res(P,d+1), Res(P,Qfix), Res(P,Q0), Res(P,Q1), Res(P,Qs). A common root over F_p implies p divides the integer Sylvester resultant, even if reduction lowers degree. The row signs follow displayed P. Cases 0→r P=r²−1, -1-r→r P=2(r²−1), -1-r→-r P=-2 are excluded directly.
```
0→-r       -1-r²       -2   -2        0        512         25      0
0→-1-r     -1-r-r²    -3   -1        0         12          0      0
r→0        -1+r-r²    -3   -1     -112      37044       1008    -36
r→-r       -1+r-2r²   -8   -4    12800   29360128     131072   3584
r→-1-r     -1-2r²    -12   -4    64152   35831808          0   1944
-r→0       -1-r+r²    -1    1       -4        220          0    -20
-r→r        1+2r       -4    0     -216      -1024          0     -8
-r→-1-r    -1-2r       -2    0       27         32          0      1
-1-r→0     -2+r²       -2    2        7          0         49     -9
```
All first resultant values Res(P,d−1) have prime factors at most3: hence d≠1 for p>5, explicitly handling slope u=1. All Res(P,d+1) nonzero except rows -r→r and -r→-1-r, again only factors≤3; in those two exceptional rows Qfix suffices (−216,27), even when d=−1 and endpoint map slope zero. In remaining rows d≠±1, the gcd of four collision resultants (Qfix,Q0,Q1,Qs) respectively 1,12,4,512,1944,4,1 (last row). No prime>5 can divide. In exceptional rows fixed point alone excludes. Thus no survivor in any case, proof complete.

Independent algebra implementation: original exact BigInt Sylvester determinant via Bareiss; separate closed-form low-degree resultant products, not same determinant implementation. For P=A r²+B r+C and linear q=a r+b, Res=A b²−B ab+C a². For quadratic q=q2 r²+q1 r+q0, set L=Aq1−Bq2,K=Aq0−Cq2; Res=(A K²−B L K+C L²)/A, exact divisibility. Constant q gives q^degP. For linear P, direct homogeneous root evaluation. Multiplicativity over five factors. All54 row-resultant entries (9×6) exactly agree. Full factors, exact polynomial coefficients in algebra JSON.

Prospective literal verifier: 12 primes p7,11,13,17,19,23,29,31,37,41,43,47. 10,428 parameter pairs; 9,474 legal first replies, all have explicit second White witness rejecting prescribed Black reply. Source controls p7/11/13; 9 larger prime controls outside source affine sweep. Modular collision generator tests 11,346 equations vs strong direct literal legal steps53,792; inversion and polynomial preprocessing separate, operation counts not runtime. Both exact finite decision routes agree. Graph F07 adversarial legality+F08 modular collision adapter selected manually before outcomes; typed connection enabled symbolic proof, removing algebra adapter leaves finite direct sweep, removing legality leaves no certified witness; flat same facts can construct same proof and ties, no causal graph superiority. No DREX call.

Small primes p2/3 no legal first Black reply; p5 all10 legal first pairs excluded by literal second-step check (not part of general resultant proof). Composite negative control: in Z14, u=9,c=1,r=10 survives all nine second White legal steps x=2,5,6,7,8,9,11,12,13. Corresponding replies 5,4,13,8,3,12,2,11,6 all legal. This shows proof cannot be transferred to arbitrary cyclic modulus; u+1=10 nonunit in Z14. Not claiming this affine rule wins whole n14 game. Literal control n2..20 confirms only n14 survivor at second reply among these. Explicit extra checks available.


The standalone independent checker is included below.


## Standalone exact independent checker
```js
// Standalone independent exact Gordon-game audit. Run: node gordon-affine-root-check.js
const assert=require('node:assert/strict');
const F=[[0n],[0n,1n],[0n,-1n],[-1n,-1n]], E=[[0n],[1n],...F.slice(1)];
const norm=a=>{while(a.length>1&&a.at(-1)===0n)a.pop();return a}, add=(a,b)=>norm(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n))), neg=a=>a.map(x=>-x), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>{let t=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)t[i+j]+=a[i]*b[j];return norm(t)}, prod=a=>a.reduce(mul,[1n]);
const det=M=>{const n=M.length;let D=1n,sg=1n,A=M.map(r=>r.slice());if(n===0)return 1n;for(let i=0;i<n-1;i++){if(A[i][i]===0n){let k=i+1;while(k<n&&A[k][i]===0n)k++;if(k===n)return 0n;[A[i],A[k]]=[A[k],A[i]];sg=-sg}let p=A[i][i];for(let j=i+1;j<n;j++)for(let k=i+1;k<n;k++){let z=A[j][k]*p-A[j][i]*A[i][k];assert.equal(z%D,0n);A[j][k]=z/D}for(let j=i+1;j<n;j++)A[j][i]=0n;D=p}return sg*A[n-1][n-1]};
const res=(p,q)=>{if(q.length===1&&q[0]===0n)return 0n;let m=p.length-1,n=q.length-1,R=[];for(let i=0;i<n;i++)R.push([...Array(i).fill(0n),...p.slice().reverse(),...Array(n-i-1).fill(0n)]);for(let i=0;i<m;i++)R.push([...Array(i).fill(0n),...q.slice().reverse(),...Array(m-i-1).fill(0n)]);return det(R)};
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a), smooth=x=>{x=abs(x);if(!x)return false;for(let q of [2n,3n,5n])while(x%q===0n)x/=q;return x===1n};
let table=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){let d=sub(F[j],F[i]),P=add(mul(F[1],d),sub(F[i],[1n]));if(i===2&&j===1){assert.deepEqual(P,mul([-1n,1n],[1n,2n]));P=[1n,2n]}let dm=sub(d,[1n]),dp=add(d,[1n]);let Qf=prod(E.map(e=>sub(mul(sub([1n],d),e),F[i])));let Q=[F[0],[1n],[1n,1n]].map(t=>prod(E.map(e=>sub(add(mul(dp,e),mul(d,sub([1n,2n],t))),[1n]))));let R=[dm,dp,Qf,...Q].map(q=>res(P,q));if(i===0&&j===1)assert.deepEqual(P,[-1n,0n,1n]);else if(i===3&&j===1)assert.deepEqual(P,[-2n,0n,2n]);else if(i===3&&j===2)assert.deepEqual(P,[-2n]);else {assert(smooth(R[0]));if(R[1]===0n){assert(smooth(R[2]))}else{assert(smooth(R[1]));assert(smooth(R.slice(2).reduce(gcd,0n)))}}table.push({i,j,P:P.map(String),R:R.map(String),gcd:R.slice(2).reduce(gcd,0n).toString()})}
const mod=(a,p)=>((a%p)+p)%p, legal=(p,steps,n)=>{let pos=0,seen=new Set([0]),used=new Set;for(let d of [...steps,n]){d=mod(d,p);if(used.has(d))return false;let t=mod(pos+d,p);if(seen.has(t))return false;used.add(d);seen.add(t);pos=t}return true};
let checks=[];for(let p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]){let valid=0,success=0;for(let u=0;u<p;u++)for(let c=0;c<p;c++){let r=mod(u+c,p);if(!legal(p,[1],r))continue;valid++;for(let x=0;x<p;x++)if(legal(p,[1,r],x)&&!legal(p,[1,r,x],mod(u*x+c,p))){success++;break}}assert.equal(valid,success);checks.push([p,valid,success])}
let control=[];for(let x=0;x<14;x++)if(legal(14,[1,10],x))control.push([x,legal(14,[1,10,x],mod(9*x+1,14))]);assert.equal(control.length,9);assert(control.every(x=>x[1]));console.log(JSON.stringify({table,checks,control},null,2));

```
