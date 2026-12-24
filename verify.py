#!/usr/bin/env python3
"""Stdlib verifier: oriented graph on 34 vertices, no independent 4-set, no transitive tournament on 4 vertices."""
import json, itertools, pathlib

def violations(n, arcs):
    arc=set()
    for a,b in arcs:
        assert 0<=a<n and 0<=b<n and a!=b
        assert (a,b) not in arc and (b,a) not in arc, ('not oriented',a,b)
        arc.add((a,b))
    indep=[]
    for quad in itertools.combinations(range(n),4):
        if not any((a,b) in arc or (b,a) in arc for a,b in itertools.combinations(quad,2)):
            indep.append(quad)
    tt=[]
    for quad in itertools.permutations(range(n),4):
        if all((quad[i],quad[j]) in arc for i in range(4) for j in range(i+1,4)):
            tt.append(quad)
    return indep,tt

def main():
    data=json.loads((pathlib.Path(__file__).parent/'witness.json').read_text())
    assert data['n']==34
    indep,tt=violations(data['n'],data['arcs'])
    assert not indep, indep[:5]
    assert not tt, tt[:5]
    # Negative controls.
    i1,t1=violations(4,[]); assert i1 and not t1
    i2,t2=violations(4,[[i,j] for i in range(4) for j in range(i+1,4)]); assert t2 and not i2
    print(f"OK n=34 arcs={len(data['arcs'])} independent_4sets=0 transitive_tournaments_4=0")
    print("Therefore k(4,4) >= 35.")
    print("Negative controls correctly flagged: empty graph (independent set), transitive tournament.")
if __name__=='__main__': main()
