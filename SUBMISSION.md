# Submission — Erdős Problem #839 (PARTIAL, finite)

**Author:** David Balsa <davidbp87@gmail.com>
**Repository:** https://github.com/davidbp87-droid/erdos-839-consecutive-sum-free
**Publication consent:** yes.

**Disclosure:** This work was prepared with AI assistance
(Muse (Meta) Spark 1.3) under David Balsa's authorisation. David did
not personally check the mathematics. It is not peer reviewed. It is a
finite partial result only: it does not solve Erdős Problem #839
(density/reciprocal-sum questions for consecutive-sum-free sequences;
open, no prize recorded) and claims no prize.

## Claim

Exact values of the finite extremal function
f(N) = max{|B| : B ⊆ [1,N], no sum of ≥2 consecutive elements of B
lies in B} extended from N=70 (July 2026 working report, f(70)=42)
to N=97:

f(71..97) = 42,42,42,43,43,44,45,45,46,46,47,48,48,49,49,50,50,51,51,
52,52,53,54,54,54,55,56. In particular f(86)=f(87)=50 and f(97)=56.
(Correction, 2026-12-25: one 50 was previously omitted, shifting
later entries; the JSON data were correct.)

## Evidence

Package: README.md (statement, method, caveats, novelty search dated
2026-12-24), dfs839.c (exhaustive DFS; sequential K=f(N−1)+1
decisions, node counts in logs/run839.log), f839_71_97.json
(witnesses), verify839.py (stdlib witness checks, negative control,
brute force N≤20 and independent Python DFS N≤35 reproducing the
July table).

Caveat: infeasible decisions are own-DFS exhaustion without a
certificate format, cross-checked as described.

Signed: David Balsa <davidbp87@gmail.com>
