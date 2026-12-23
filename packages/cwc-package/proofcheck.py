"""Small exact checker. No solver or third-party package is imported here."""
import hashlib
import itertools
import json
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

def load_words(path):
    lines=Path(path).read_text(encoding='utf-8-sig').splitlines()
    require(lines and lines[0]=='$BASE=16', 'Expected an explicit hexadecimal input')
    return [int(line,16) for line in lines[1:] if line.strip()]

def valid_code(words,n,weight,distance):
    return (len(words)==len(set(words)) and
            all(type(x) is int and 0<=x<1<<n and x.bit_count()==weight for x in words) and
            all((x^y).bit_count()>=distance for x,y in itertools.combinations(words,2)))

def permute_word(word,permutation):
    return sum(1<<permutation[i] for i in range(len(permutation)) if word>>i&1)

def conflict_graph(words,distance=12):
    adj=[0]*len(words)
    for i,j in itertools.combinations(range(len(words)),2):
        if (words[i]^words[j]).bit_count()<distance:
            adj[i]|=1<<j;adj[j]|=1<<i
    return adj

def symmetry_orbits(words,permutation):
    universe=set(words);seen=set();good=[];bad=[]
    for x in sorted(words):
        if x in seen:continue
        orbit=set();y=x
        for _ in range(5):
            orbit.add(y);y=permute_word(y,permutation)
        require(y==x and orbit<=universe,'Symmetry does not close on the candidate set')
        seen|=orbit
        (good if valid_code(list(orbit),32,15,12) else bad).append(sorted(orbit))
    return good,bad

def orbit_graph(orbits):
    adj=[0]*len(orbits)
    for i,j in itertools.combinations(range(len(orbits)),2):
        if any((x^y).bit_count()<12 for x in orbits[i] for y in orbits[j]):
            adj[i]|=1<<j;adj[j]|=1<<i
    return adj

def check_upper(adj,certificate,claimed_bound):
    """Check a case-split / fractional-clique-cover certificate using integers.

    Each clique in the CONFLICT graph contains at most one independent vertex.
    A nonnegative rational cover of all remaining vertices bounds its size by
    the floor of the cover's total weight. A branch covers v absent/present.
    """
    n=len(adj);full=(1<<n)-1
    require(all(type(a) is int and 0<=a<=full and not a>>i&1 for i,a in enumerate(adj)), 'Invalid adjacency')
    require(all(bool(adj[i]>>j&1)==bool(adj[j]>>i&1) for i in range(n) for j in range(n)), 'Asymmetric adjacency')
    masks=[]
    for clique in certificate['cliques']:
        require(clique and len(clique)==len(set(clique)), 'Empty or duplicate clique')
        require(all(type(v) is int and 0<=v<n for v in clique), 'Clique vertex outside the graph')
        require(all(adj[a]>>b&1 for a,b in itertools.combinations(clique,2)), 'Cover set is not a conflict clique')
        masks.append(sum(1<<v for v in clique))
    def visit(node,active):
        if 'vertex' in node:
            v=node['vertex']
            require(type(v) is int and 0<=v<n and active>>v&1,'Branch vertex is not active')
            rest=active&~(1<<v)
            absent=visit(node['exclude'],rest)
            present=1+visit(node['include'],rest&~adj[v])
            return max(absent,present)
        denominator=node['denominator']
        require(type(denominator) is int and denominator>0,'Invalid denominator')
        coverage=[0]*n;total=0
        for index,numerator in node['cover']:
            require(type(index) is int and 0<=index<len(masks),'Invalid clique reference')
            require(type(numerator) is int and numerator>=0,'Invalid cover weight')
            total+=numerator;mask=masks[index]&active
            while mask:
                bit=mask&-mask;coverage[bit.bit_length()-1]+=numerator;mask^=bit
        require(all(coverage[i]>=denominator for i in range(n) if active>>i&1),'A vertex is not fully covered')
        return total//denominator
    result=visit(certificate['tree'],full)
    require(result<=claimed_bound,'Certificate does not prove the claimed upper bound')
    return result

def check_manifest(root):
    root=Path(root).resolve();manifest=json.loads((root/'manifest.json').read_text())
    for name,digest in manifest['sha256'].items():
        path=(root/name).resolve()
        require(path.is_relative_to(root) and path.is_file(),'Invalid manifest path')
        require(hashlib.sha256(path.read_bytes()).hexdigest()==digest,'Checksum mismatch: '+name)

def verify_package(root,full=False,max_seconds=300):
    root=Path(root);check_manifest(root)
    definition=json.loads((root/'definition.json').read_text())
    require((definition['length'],definition['weight'],definition['distance'])==(32,15,12),'Unexpected code parameters')
    core=load_words(root/'data/core547.hex');candidates=load_words(root/'data/candidates240.hex')
    witness=load_words(root/'data/completion646.hex');symmetric=load_words(root/'data/completion642.hex')
    permutation=definition['permutation']
    require(len(core)==547 and valid_code(core,32,15,12),'Invalid core')
    require(len(candidates)==240 and candidates==sorted(set(candidates)),'Candidate list must be ordered and unique')
    require(not set(core)&set(candidates),'Core and extension overlap')
    require(all(0<=x<1<<32 and x.bit_count()==15 for x in candidates),'Invalid candidate parameters')
    require(all((x^y).bit_count()>=12 for x in candidates for y in core),'A candidate conflicts with the core')
    require(len(permutation)==32 and sorted(permutation)==list(range(32)),'Invalid coordinate permutation')
    power=list(range(32))
    for _ in range(5):power=[permutation[x] for x in power]
    require(power==list(range(32)) and permutation!=power,'Permutation does not have order five')
    require({permute_word(x,permutation) for x in core}==set(core),'Core is not invariant')
    require({permute_word(x,permutation) for x in candidates}==set(candidates),'Candidates are not invariant')
    for words,count in [(witness,646),(symmetric,642)]:
        require(len(words)==count and valid_code(words,32,15,12),'Invalid completion witness')
        require(set(core)<=set(words) and set(words)-set(core)<=set(candidates),'Completion does not extend the specified core')
    require({permute_word(x,permutation) for x in symmetric}==set(symmetric),'642 witness is not invariant')
    adj=conflict_graph(candidates)
    require(sum(a.bit_count() for a in adj)//2==680,'Unexpected conflict graph')
    cert=json.loads((root/'certificates/extension99.json').read_text())
    require(check_upper(adj,cert,99)==99,'Unrestricted certificate/witness disagree')
    good,bad=symmetry_orbits(candidates,permutation)
    require((len(good),len(bad))==(46,2) and all(len(o)==5 for o in good+bad),'Unexpected orbit decomposition')
    orbit_adj=orbit_graph(good)
    require(sum(a.bit_count() for a in orbit_adj)//2==107,'Unexpected orbit graph')
    cert=json.loads((root/'certificates/orbits19.json').read_text())
    require(check_upper(orbit_adj,cert,19)==19,'Symmetric certificate/witness disagree')
    report={'core':547,'supplied_candidates':240,'candidate_conflicts':680,'extension_upper_bound':99,
            'completion_witness':646,'admissible_orbits':46,'excluded_orbits':2,'orbit_conflicts':107,
            'orbit_upper_bound':19,'symmetric_extension_upper_bound':95,'symmetric_completion_witness':642,
            'upper_bound_arithmetic':'integer only','candidate_completeness':'NOT RECOMPUTED (quick mode)',
            'scope':'The listed fixed core and permutation only; not an unrestricted optimum or priority claim.'}
    if full:
        from enumerate_candidates import enumerate_all
        enumeration=enumerate_all(core,32,15,12,max_seconds)
        require(enumeration['complete'],'Enumeration timed out; no completeness conclusion')
        require(enumeration.pop('candidates')==candidates,'Full enumeration disagrees with supplied candidates')
        report['candidate_completeness']='FULL SPACE RECOMPUTED AND MATCHED'
        report['enumeration']=enumeration
    return report
