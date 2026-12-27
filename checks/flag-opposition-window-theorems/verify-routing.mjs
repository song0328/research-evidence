export function decode(chunks, matching=false){
  const abc="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
  const width=matching?12:13;
  const rows=[];
  for(const part of chunks){
    const raw=part.trim();
    if(raw.length%width)throw Error("Wrong chunk width");
    const bits=Array.from(raw,x=>abc.indexOf(x));
    if(bits.some(x=>x<0))throw Error("Invalid encoded character");
    for(let i=0;i<bits.length;i+=width){
      const r=[];
      for(let j=0;j<12;j+=3)r.push(4096*bits[i+j]+64*bits[i+j+1]+bits[i+j+2]);
      if(!matching)r.push(bits[i+12]);
      rows.push(r);
    }
  }
  return rows;
}
export function verify(n,s,rows=[],matching=null){
 const P=1<<n,U=P-1,T=P/2;
 function bits(v){const a=[];for(;v;v&=v-1)a.push(v&-v);return a;}
 function choose(v,k){if(k===0)return [0];const o=[];for(;v;v&=v-1)for(const a of choose(v^(v&-v),k-1))o.push(a|(v&-v));return o;}
 const flag=(a,c)=>a*P+c, rem=new Map(),keys=new Set();let bad=0, right=0,errors=0;
 for(const c of choose(U,s)){
 const C=bits(c);
 for(const a of choose(U^c,2)){
 const A=bits(a);let b=U^c,v=a;
 const top=bits(b^a).slice(2-(s));const p=bits(top.reduce((x,y)=>x|y,a));
 if(C[0]<A[0]&&C[1]<A[1]&&p.every((x,j)=>x>C[j])){
 for(let j=s-1;j>=0;j--){
 const gaps=bits(U^b).filter(x=>x<p[j]);const q=gaps.at(-1);if(q!==C[j]||!(b&p[j]))errors++;
 if(v&p[j])v^=p[j]^q;b^=p[j]^q;
 }
 if((a&b)||(v&(U^c))||(b|(U^c))!==U)errors++;
 bad++;continue;
 }
 const k=flag(a,c);keys.add(k);rem.set(k,c&T?0:1);right+=!!(c&T);
 }}
 function shift(a,c,b,d){const p=d&~c,q=c&~d;if(!p||p&(p-1)||!q||q&(q-1)||!(p>q)||(c&((p-1)&~(2*q-1))))return false;return (a&p)?(a^p^q)===b:a===b;}
 let mass=0;for(const [a,c,b,d,w] of rows){const u=flag(a,c),v=flag(b,d),l=!!(c&T),r=!!(d&T);
 if(!keys.has(u)||!keys.has(v)||!Number.isInteger(w)||w<=0||!(l===r?(l?shift(b,d,a,c):shift(a,c,b,d)):(!l&&r&&!(c&d)&&((a&d)===a)&&((b&c)===b))))errors++;
 rem.set(u,rem.get(u)-w);rem.set(v,rem.get(v)+w);
 }
 for(const [k,v] of rem){if((k%P)&T){if(v<0||v>1)errors++;mass+=v;}else if(v!==(matching?1:0))errors++;}
 let m=0,matchErrors=0;
 if(matching){const rr=matching;const seenL=new Set(),seenR=new Set();let expected=0;
 for(const k of keys)if((k%P)&1&&!((k%P)&T))expected++;
 for(const [a,c,b,d] of rr){const u=flag(a,c),v=flag(b,d);if(!keys.has(u)||!keys.has(v)||seenL.has(u)||seenR.has(v)||!(c&1)||(c&T)||!(b&1)||!(d&T)||(c&d)||(a&d)!==a||(b&c)!==b)matchErrors++;seenL.add(u);seenR.add(v);}
 m=rr.length;matchErrors+=+(expected!==m);}
 return {n,s,bad,right,rows:rows.length,errors,mass,match:m,matchErrors};
}
import fs from "node:fs";
import assert from "node:assert/strict";
const read=name=>JSON.parse(fs.readFileSync(new URL(name,import.meta.url),"utf8"));
function fraction16(){
 const n=16,P=1<<n,U=P-1,T=1<<15;
 function bits(x){const a=[];for(let i=0;x;i++,x>>>=1)if(x&1)a.push(i);return a;}
 function* choose(a,k,j=0,m=0){if(!k){yield m;return;}for(let i=j;i<=a.length-k;i++)yield*choose(a,k-1,i+1,m|(1<<a[i]));}
 const mid=Array.from({length:14},(_,i)=>i+1),loads=new Map();let left=0,edges=0;
 for(const cm of choose(mid,3)){
  const c=cm|1|T;
  for(const a of choose(bits(U^c),2)){
   left++;let out=0;
   for(const q of bits(c^1)){
    const b=1|(1<<q),w=q===15?1:3;
    for(const e of choose(bits(U^(c|a)),3)){
     const d=a|e;assert.equal(c&d,0);assert.equal(a&d,a);assert.equal(b&c,b);assert.equal(d&T,0);
     const key=b*P+d;loads.set(key,(loads.get(key)||0)+w);out+=w;edges++;
    }
   }
   assert.equal(out,840);
  }
 }
 assert.equal(left,20020);assert.equal(loads.size,20020);assert.equal(edges,6726720);
 assert([...loads.values()].every(w=>w===840));
 return {left,edges,right:loads.size,loadNumerator:840,denominator:840};
}
const a=read("small-routing-bases.json"),b=read("s5-routing-and-window.json");
const tests=[];
for(const key of Object.keys(a.small)){
 const {n,s,rows}=a.small[key];tests.push(verify(n,s,rows));
 assert(verify(n,s,rows.slice(1)).errors>0);
}
for(const key of Object.keys(a.packed)){
 const n=+key,rows=decode(a.packed[key]);tests.push(verify(n,5,rows));
 assert(verify(n,5,rows.slice(1)).errors>0);
}
const r15=decode(b.n15),m16=decode(b.n16,true);
tests.push(verify(15,5,r15),verify(16,5,[],m16));
assert(verify(15,5,r15.slice(1)).errors>0);
assert(verify(16,5,[],m16.slice(1)).matchErrors>0);
assert(tests.every(x=>x.errors===0&&x.matchErrors===0));
assert.equal(tests.find(x=>x.n===15&&x.s===5).mass,34986);
assert.equal(tests.find(x=>x.n===16).match,7133);
console.log(JSON.stringify({tests,fraction: fraction16(),negative:"all row/matching omission checks rejected"},null,2));
