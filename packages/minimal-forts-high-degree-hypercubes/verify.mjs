// Standalone finite controls. No claim to enumerate all high-dimensional forts.
// Run: node verify.mjs
function check_small(){
  const results=[];
  for(let d=1;d<=4;d++){
    const N=1<<d,M=1<<N,mins=[];let fortCount=0;
    const deg=(u,S)=>{let c=0;for(let j=0;j<d;j++)c+=(S>>(u^(1<<j)))&1;return c};
    for(let S=1;S<M;S++){
      let good=true;for(let u=0;u<N;u++)if(!(S>>u&1)&&deg(u,S)===1){good=false;break}
      if(good){fortCount++;if(!mins.some(T=>(S&T)===T))mins.push(S)}
    }
    let checks=0;
    for(const S of mins){
      let size=0;for(let v=0;v<N;v++)size+=(S>>v)&1;
      for(let B=1;B<=N;B++){
        let L=0;for(let u=0;u<N;u++)L+=+(deg(u,S)<=B+1);
        if((B+1)*(L+1)<B*size)throw Error("deletion bound");
        checks++;
      }
    }
    results.push({d,minimal:mins.length,forts:fortCount,checks});
  }
  return results;
}
function check_cut(){
  const d=9,N=1<<d,H=[0,3,12,15];
  function forces(white){
    const blue=new Uint8Array(N).fill(1);
    for(const v of white)blue[v]=0;
    let left=white.length;
    const rem=new Uint8Array(N),q=[];
    for(let u=0;u<N;u++){
      for(let i=0;i<d;i++)rem[u]+=1-blue[u^(1<<i)];
      if(blue[u]&&rem[u]===1)q.push(u);
    }
    for(let k=0;k<q.length;k++){
      const u=q[k];if(!blue[u]||rem[u]!==1)continue;
      let v=-1;for(let i=0;i<d;i++)if(!blue[u^(1<<i)]){v=u^(1<<i);break}
      if(v<0)throw Error("queue");
      blue[v]=1;left--;if(rem[v]===1)q.push(v);
      for(let i=0;i<d;i++){const w=v^(1<<i);rem[w]--;if(blue[w]&&rem[w]===1)q.push(w)}
    }
    return left===0;
  }
  const sizes=[],seen=new Set();
  for(let J=0;J<16;J++){
    const A=[...H];for(let j=0;j<4;j++)if(J>>j&1)A.push(H[j]+48);
    const arr=new Uint8Array(256);for(const x of A)arr[x]=1;
    const B=[];for(let u=0;u<256;u++){
      let deg=0;for(let j=0;j<8;j++)deg+=arr[u^(1<<j)];
      if(deg===1)B.push(u+256);
    }
    const F=[...A,...B],key=F.slice().sort((a,b)=>a-b).join(",");
    if(seen.has(key))throw Error("duplicate");seen.add(key);
    const membership=new Set(F);
    for(let u=0;u<N;u++)if(!membership.has(u)){
      let cnt=0;for(let j=0;j<d;j++)cnt+=+membership.has(u^(1<<j));
      if(cnt===1)throw Error("singleton");
    }
    if(forces(F))throw Error("not fort");
    for(const z of F)if(!forces(F.filter(x=>x!==z)))throw Error("not minimal");
    sizes.push(F.length);
  }
  return {d,subsets:16,sizes,deletionChecks:sizes.reduce((a,b)=>a+b,0)};
}
const result={deletionLemma:check_small(),cutLift:check_cut()};
console.log(JSON.stringify(result,null,2));
