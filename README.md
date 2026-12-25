# Erdős Problem #839 — exact f(N) for N = 71..97 (consecutive-sum-free sets)

**Outcome class:** finite partial result. The problem remains open.
**Prize:** none recorded (checked 2026-12-24).

## Statement

Erdős #839 asks about infinite sequences a_1 < a_2 < … in which no
term is a sum of two or more consecutive earlier terms (density and
reciprocal-sum questions; both open, with December 2026 density-bound
submissions reviewed on Erdős Problem a Day). The finite extremal
function (also #867, Coppersmith–Phillips 1996) is

  f(N) = max{ |B| : B ⊆ [1,N], b_i+…+b_j ∉ B for all i<j }.

The July 2026 Erdős Problem a Day working report computed exact
f(N) through N=70 (f(70)=42).

## Result

**Theorem (exact exhaustive computation).** For 71 ≤ N ≤ 97:

  N:    71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97
  f(N): 42 42 42 43 43 44 45 45 46 46 47 48 48 49 49 50 50 51 51 52 52 53 54 54 54 55 56

In particular f(86) = f(87) = 50 and f(97) = 56. (Correction,
2026-12-25: the table above previously omitted one of the two 50s,
shifting the later entries; the JSON data were correct.) Witnesses at every increment point are in
`f839_71_97.json` (a witness for non-increment N is the previous
increment witness). The run was stopped after N=97 (decision times
growing, 285 s at N=97); no values beyond 97 are claimed.

## Method

`dfs839.c`: depth-first search over x=1..N (select/omit), maintaining
the forbidden mask of block sums of length ≥ 2 and suffix sums;
prune when size + unforbidden remaining < K. Sequential decisions:
f(70)=42 (reproduced: K=43 infeasible, 812,453 nodes), then for each
N decide K=f(N−1)+1 (f increases by at most 1). Node counts and
times for every decision are in `logs/run839.log` (largest:
208,809,103 nodes at N=97).

## Verification

`verify839.py` (stdlib): every witness checked directly against the
definition; negative control [1,2,3] rejected (1+2=3); brute-force
f(N) for N≤20 and an independent Python DFS for N≤35 both reproduce
the July 2026 table. Exactness for 71..97 rests on the C DFS
exhaustion (no certificate format; node counts logged).

## Caveats

- Finite table extension only; no density/asymptotic claim.
- Solver-trusted exhaustion for the infeasible decisions (own DFS,
  cross-checked at N≤35 by independent implementation and at N=70 against the July report).
- Novelty subject to the dated search below.

## Novelty search (2026-12-24)

Searched Erdős Problem a Day (July 2026 working report: exact to
N=70; December 2026 submissions: asymptotic density/reciprocal
bounds, no exact f(N) table), erdosproblems.com/839 and /867, and
Zenodo/DataCite by problem number. No exact f(N) values beyond N=70
were found.

## Reproduce

    gcc -O2 -o dfs839 dfs839.c && ./dfs839 97 56   # feasible + witness
    ./dfs839 97 57                                  # infeasible (exactness)
    python3 verify839.py                            # stdlib checks

Prepared with AI assistance (Muse (Meta) Spark 1.3) under David
Balsa's authorisation; David did not personally check the mathematics.
Not peer reviewed.
