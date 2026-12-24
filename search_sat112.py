import itertools,sys,json,time
from pysat.solvers import Solver
n=int(sys.argv[1]); solver=sys.argv[2] if len(sys.argv)>2 else 'cadical195'
# var directed i->j i!=j
idx={}; k=1
for i in range(n):
 for j in range(n):
  if i!=j: idx[(i,j)]=k; k+=1
clauses=[]
for i,j in itertools.combinations(range(n),2): clauses.append([-idx[(i,j)],-idx[(j,i)]])
for q in itertools.combinations(range(n),4):
    clauses.append([idx[(i,j)] for i,j in itertools.permutations(q,2)])
    for p in itertools.permutations(q):
        clauses.append([-idx[(p[a],p[b])] for a in range(4) for b in range(a+1,4)])
print('112 n',n,'vars',k-1,'clauses',len(clauses),solver,flush=True)
s=Solver(name=solver,bootstrap_with=clauses); t0=time.time(); res=s.solve()
print('res',res,'time',round(time.time()-t0,2),s.accum_stats(),flush=True)
if res:
    model=set(s.get_model()); print('EDGES',json.dumps([[i,j] for (i,j),v in idx.items() if v in model]),flush=True)
