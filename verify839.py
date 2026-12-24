import json,itertools
from functools import lru_cache
d=json.load(open('f839_71_97.json'))
f={int(k):v for k,v in d['f'].items()}
wit={int(k):v for k,v in d['witnesses'].items()}
def valid(B):
    s=set(B)
    for i in range(len(B)):
        t=0
        for j in range(i,len(B)):
            t+=B[j]
            if j>i and t in s: return False
    return True
# witnesses at increment points; propagate to all N
cur=None
for N in range(70,98):
    if N in wit: cur=wit[N]
    assert cur is not None and len(cur)==f[N] and max(cur)<=N and valid(cur),(N,cur)
print("witnesses valid for all N=71..97, sizes match f")
# monotonicity / step <=1
assert all(f[N+1]-f[N] in (0,1) for N in range(71,97))
# negative control
assert not valid([1,2,3])  # 1+2=3
print("negative control PASS")
# independent brute force f(N), N<=20
def brute(N):
    for K in range(N,0,-1):
        for B in itertools.combinations(range(1,N+1),K):
            if valid(list(B)): return K
july=[None,1,2,2,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,12]
assert [brute(N) for N in range(1,21)]==july[1:]
print("brute force f(1..20) matches July 2026 table")
# independent Python DFS (memoised on position/forbidden/suffix sums) to N=45
import sys
sys.setrecursionlimit(10000)
def pyf(N):
    best=0
    # decision via recursion with pruning, independent implementation
    def rec(x,chosen,forb,suffs):
        nonlocal best
        if x>N:
            best=max(best,len(chosen));return
        if len(chosen)+(N-x+1)<=best: return
        # omit
        rec(x+1,chosen,forb,suffs)
        if x not in forb:
            newforb=set(forb);news=set()
            for s in suffs:
                if s+x<=N: newforb.add(s+x);news.add(s+x)
            news.add(x)
            rec(x+1,chosen+[x],newforb,news)
    rec(1,[],set(),set())
    return best
july45=[1,2,2,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,12,12,12,13,14,14,15,15,16,17,17,17,18,19,20,20,21,22,22,23,24,25,25,25,26,27]
got=[pyf(N) for N in range(1,36)]
assert got==july45[:35],got
print("independent Python DFS f(1..35) matches July 2026 table")
print("ALL CHECKS PASS")
