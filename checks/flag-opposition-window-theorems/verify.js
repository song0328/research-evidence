'use strict';
// Rebuild each flag universe and verify exact certificates with integer arithmetic.
function verifyFlagPacket(data){
 function assert(x,msg){if(!x)throw new Error(msg)}
 function make(n,s){let all=(1<<n)-1;
  function bits(m){return Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i))}
  function comb(seq,k){let out=[];function r(i,k,m){if(k===0){out.push(m);return}for(let j=i;j<=seq.length-k;j++)r(j+1,k-1,m|(1<<seq[j]))}r(0,k,0);return out}
  let F=[];for(let b of comb(bits(all),n-s))for(let a of comb(bits(b),2))F.push({a,b,c:all^b});
  let idx=new Map(F.map((f,i)=>[`${f.a},${f.c}`,i]));
  function opp(f,g){return !(f.c&g.c)&&(f.a&g.c)===f.a&&(g.a&f.c)===g.a}
  let succ=F.map(f=>{let out=[];for(let p of bits(f.b)){let q=bits(f.c).filter(t=>t<p).at(-1);if(q===undefined)continue;let pm=1<<p,qm=1<<q;let a=(f.a&pm)?((f.a^pm)|qm):f.a,c=(f.c^qm)|pm,j=idx.get(`${a},${c}`);assert(j!==undefined,"absent cover");out.push(j)}return out});
  let seen=new Int32Array(F.length),bad=new Set();
  for(let i=0;i<F.length;i++){let stack=[i];seen[i]=i+1;while(stack.length){let j=stack.pop();if(opp(F[i],F[j])){bad.add(i);break}for(let k of succ[j])if(seen[k]!==i+1){seen[k]=i+1;stack.push(k)}}}
  return {n,s,F,idx,opp,succ,bad}
 }
 function dbl(s){let [a,b="1"]=s.split("/");let v=2*Number(a)/Number(b);assert(Number.isInteger(v)&&v>=0,"bad rational");return v}
 const result=[];
 for(let C of data.cases){let {n,s,dual,primal}=C,{F,idx,opp,succ,bad}=make(n,s);let db=new Set(dual.bad);assert(db.size===bad.size&&[...bad].every(i=>db.has(i)),"bad set mismatch");let coeff=new Int32Array(F.length),objective=0;
  for(let [i,j,w]of dual.edge_rows){assert(F[i]&&F[j]&&opp(F[i],F[j]),"edge dual invalid");let v=dbl(w);coeff[i]+=v;coeff[j]+=v;objective+=v}
  for(let [i,j,w]of dual.shift_rows){assert(succ[i]?.includes(j),"shift dual invalid");let v=dbl(w);coeff[i]+=v;coeff[j]-=v}
  for(let [i,w]of dual.bound){assert(F[i],"upper bound index");let v=dbl(w);coeff[i]+=v;objective+=v}
  assert(F.every((_,i)=>bad.has(i)||coeff[i]>=2),"dual not covering variable");assert(objective===dbl(dual.dual),"dual objective inconsistent");
  let indicator=F.filter(f=>f.c&(1<<(n-1)));assert(indicator.length===dual.opt,"independent lower size mismatch");for(let i=0;i<indicator.length;i++)for(let j=0;j<i;j++)assert(!opp(indicator[i],indicator[j]),"lower pair conflict");
  if(primal){let w=new Int32Array(F.length),used=new Set();for(let p of primal){let a=p.A.reduce((m,i)=>m|(1<<i),0),c=p.C.reduce((m,i)=>m|(1<<i),0),j=idx.get(`${a},${c}`);assert(j!==undefined&&!used.has(j)&&Number.isInteger(p.x2)&&p.x2>=0&&p.x2<=2,"bad primal input");used.add(j);w[j]=p.x2}
   for(let i=0;i<F.length;i++){assert(!bad.has(i)||w[i]===0,"primal bad not zero");for(let j of succ[i])assert(w[i]<=w[j],"primal shift");for(let j=0;j<i;j++)if(opp(F[i],F[j]))assert(w[i]+w[j]<=2,"primal edge")}
   assert(w.reduce((a,b)=>a+b,0)===objective,"primal objective")
  }else assert(2*indicator.length===objective,"base equality");
  result.push({base:n,s,flags:F.length,bad:bad.size,objectiveTwice:objective,integerLower:indicator.length});
 }
 for(let M of data.matchings){let {n,s,pairs}=M,{F,idx,opp,bad}=make(n,s);
  let left=F.flatMap((f,i)=>!bad.has(i)&&(f.c&1)?[i]:[]),right=F.flatMap((f,i)=>f.a&1?[i]:[]),L=new Set(),R=new Set();
  for(let [a,c,aa,cc]of pairs){let i=idx.get(`${a},${c}`),j=idx.get(`${aa},${cc}`);assert(i!==undefined&&j!==undefined&&!bad.has(i)&&c&1&&aa&1&&opp(F[i],F[j])&&!L.has(i)&&!R.has(j),"matching invalid");L.add(i);R.add(j)}
  assert(left.length===L.size&&left.every(i=>L.has(i)),"matching incomplete");let edges=0;for(let i of left)for(let j of right)if(opp(F[i],F[j]))edges++;
  result.push({window:n,s,flags:F.length,bad:bad.size,left:left.length,right:right.length,matching:L.size,edges})
 }
 return result;
}
if (require.main === module) {
  const fs = require('node:fs');
  const path = require('node:path');
  const input = JSON.parse(fs.readFileSync(path.join(__dirname, 'certificates.json'), 'utf8'));
  console.log(JSON.stringify(verifyFlagPacket(input), null, 2));
}
module.exports = verifyFlagPacket;
