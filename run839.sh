#!/bin/bash
cd ~/workspace/erdos-research/batch20-work
f=42
echo "f(70)=42 (July report)"
for N in $(seq 71 100); do
  K=$((f+1))
  out=$(nice -n 10 timeout 1200 ./dfs839 $N $K)
  echo "$out"
  if echo "$out" | grep -q "feasible=1"; then f=$K; fi
  echo "=> f($N)=$f"
done
