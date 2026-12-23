"""Bounded certificate producer. Its numerical LPs are NOT trusted by the checker."""
import json
import math
import sys
import time
from pathlib import Path
import networkx as nx
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from proofcheck import load_words,conflict_graph,symmetry_orbits,orbit_graph,check_upper

def certify(adj,bound):
    started=time.monotonic();n=len(adj);graph=nx.Graph();graph.add_nodes_from(range(n))
    graph.add_edges_from((i,j) for i in range(n) for j in range(i) if adj[i]>>j&1)
    cliques=sorted((sorted(c) for c in nx.find_cliques(graph)),key=lambda c:(len(c),c))+[[i] for i in range(n)]
    matrix=lil_matrix((n,len(cliques)))
    for j,clique in enumerate(cliques):matrix[clique,j]=1
    matrix=matrix.tocsr();nodes=0;leaves=0;D=1_000_000_000
    def visit(active,allowance):
        nonlocal nodes,leaves
        nodes+=1
        if nodes>20000 or time.monotonic()-started>180:raise RuntimeError('Certificate production budget exceeded')
        if not active:return {'denominator':1,'cover':[]}
        vertices=[i for i in range(n) if active>>i&1]
        sol=linprog(np.ones(len(cliques)),A_ub=-matrix[vertices],b_ub=-np.ones(len(vertices)),bounds=(0,None),method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        weights={i:int(math.ceil(float(w)*D)) for i,w in enumerate(sol.x) if w>1e-12}
        coverage=[0]*n
        for j,w in weights.items():
            for v in cliques[j]:coverage[v]+=w
        for v in vertices:
            if coverage[v]<D:
                singleton=len(cliques)-n+v
                weights[singleton]=weights.get(singleton,0)+D-coverage[v]
        upper=sum(weights.values())//D
        if upper<=allowance:
            leaves+=1
            return {'denominator':D,'cover':[[i,w] for i,w in sorted(weights.items())]}
        scores=[(min(float(x),1-float(x))*(1+(adj[v]&active).bit_count()),v)
                for v,x in zip(vertices,-sol.ineqlin.marginals) if 1e-7<x<1-1e-7]
        if not scores:raise RuntimeError('An integral LP solution exceeds the proposed bound')
        v=max(scores)[1];rest=active&~(1<<v)
        return {'vertex':v,'exclude':visit(rest,allowance),'include':visit(rest&~adj[v],allowance-1)}
    tree=visit((1<<n)-1,bound)
    cert={'format':'conflict-clique-cover-branch-v1','cliques':cliques,'tree':tree}
    exact=check_upper(adj,cert,bound)
    return cert,{'nodes':nodes,'leaves':leaves,'bound':exact,'seconds':round(time.monotonic()-started,4)}

if __name__=='__main__':
    output=Path.cwd()/'generated-certificates';output.mkdir(exist_ok=True)
    candidates=load_words(ROOT/'data/candidates240.hex')
    permutation=json.loads((ROOT/'definition.json').read_text())['permutation']
    good,bad=symmetry_orbits(candidates,permutation)
    for name,adj,bound in [('extension99',conflict_graph(candidates),99),('orbits19',orbit_graph(good),19)]:
        cert,report=certify(adj,bound)
        (output/f'{name}.json').write_text(json.dumps(cert,separators=(',',':'))+'\n')
        print(name,json.dumps(report),flush=True)
