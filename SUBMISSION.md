# Submission: Erdős #112 — k(4,4) >= 35 (partial result)

Claim: k(4,4) >= 35, improving the 34 <= k(4,4) <= 50 bounds found in sources checked 24 Dec 2026 (erdosproblems.com forum thread 112). Problem #112 remains open; no prize.

Proof sketch: `witness.json` in the repository is an oriented graph on 34 vertices, 295 arcs, with no independent 4-set and no transitive tournament on 4 vertices (found by SAT, CaDiCaL; witness checked independently).

How to check: `python3 verify.py` (stdlib only) checks all 4-sets and ordered 4-tuples, plus negative controls. Repository: https://github.com/davidbp87-droid/erdos-112-k44-lower-bound

Novelty: checked 24 Dec 2026 against erdosproblemaday/problem/112 (Dec 2026 updates concern other values), the forum thread and web/Zenodo searches; no k(4,4) >= 35 found. Bounded negative search, not a proof of priority.

Outcome class: partial finite bound; problem still open.

## Disclosure
Produced with AI assistance: Muse (Meta) Spark 1.3, commissioned and authorised by David Balsa. David Balsa did not personally check the mathematics. No peer review. Consent to publication: yes.
Signed: David Balsa <davidbp87@gmail.com>
