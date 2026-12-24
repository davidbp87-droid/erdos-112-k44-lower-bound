# Erdős Problem #112 — improved lower bound k(4,4) >= 35

## Problem
Let k(n,m) be the least N such that every directed (equivalently oriented) graph on N vertices contains an independent set of size n or a transitive tournament on m vertices. Determine k(n,m). Problem #112 is open; no prize (erdosproblemaday.com/problem/112, checked 24 Dec 2026).

## Result (partial, finite)
**k(4,4) >= 35.** `witness.json` is an oriented graph on 34 vertices with 295 arcs containing no independent set of size 4 and no transitive tournament on 4 vertices. Hence N=34 does not force either configuration, so k(4,4) >= 35. This does not determine k(4,4) and does not solve #112.

## Method
SAT search (`search_sat112.py`, CaDiCaL 1.9.5 via python-sat): one Boolean per ordered pair, no 2-cycles; for each 4-set a clause requiring an arc inside it; for each ordered 4-tuple a clause forbidding all six arcs of the transitive tournament. 1122 variables, 1,159,961 clauses, SAT in 239.67 s (`search.log`). The witness is checked independently of the solver; no UNSAT claim is made, so no solver certificate is needed.

## Verification
`python3 verify.py` (Python standard library only) checks orientability, all C(34,4) 4-sets for independence and all ordered 4-tuples for transitive tournaments, and runs negative controls (empty graph must show an independent 4-set; a transitive tournament must be flagged). Expected output: `OK n=34 arcs=295 independent_4sets=0 transitive_tournaments_4=0`.

## Novelty check (24 Dec 2026)
The best bounds found in sources checked on 24 Dec 2026 were 34 <= k(4,4) <= 50 (erdosproblems.com/forum/thread/112, Sep 2026 discussion, via k(n,m) <= 2k(n,m-1)+k(n-1,m)-1 and known small values). December 2026 activity on #112 found that day concerns k(n,3), k(3,4)=21, k(6,4), k(3,6) and k(4,5), not a k(4,4) lower bound above 34 (erdosproblemaday.com/problem/112, updated 16 Dec 2026; web/Zenodo searches 24 Dec 2026). This is a bounded negative search, not proof that no better bound exists in unindexed sources.

## Caveats
Finite lower-bound improvement only. Novelty rests on the dated search above. Only the explicit witness and stdlib verifier matter for correctness.

## Files and hashes (sha256)
- witness.json 2cc9e614958d0cb9fc2f728aac59925d29a348da1367d7149edaad37466e3bcb
- verify.py 8541d43ebfa69b987ddc64c9b3f7f7ca565a83420ae566abcc36d164cf8ad256
- search_sat112.py a9b0dd8ea5f48a226e13f5122660a904cbd4d5f00f99d95c4dae2a69d8974f6c
- search.log b9624f16bb6d88318324178010726618e61d338e4e2fb32728031965e58ac487

## Disclosure
Produced with AI assistance: Muse (Meta) Spark 1.3, commissioned and authorised by David Balsa. David Balsa did not personally check the mathematics. No peer review. Consent to publication: yes.
Signed: David Balsa <davidbp87@gmail.com>
