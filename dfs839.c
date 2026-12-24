#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static int N,K;
static long long nodes=0;
static int bestsel[128], sel[128];
static double t0;
static double now_s(void){struct timespec ts;clock_gettime(CLOCK_MONOTONIC,&ts);return ts.tv_sec+ts.tv_nsec/1e9;}
// masks: bit v (1..127) in lo if v<64 else hi bit v-64
typedef struct{uint64_t lo,hi;} Mask;
static int getbit(Mask m,int v){ return v<64 ? (m.lo>>(v))&1ULL : (m.hi>>(v-64))&1ULL; }
static Mask setbit(Mask m,int v){ if(v<64)m.lo|=1ULL<<v; else m.hi|=1ULL<<(v-64); return m; }
static int popcount_range(Mask F,int x,int N){
    int c=0; for(int v=x;v<=N;v++) if(!getbit(F,v)) c++; return c;
}
static int dfs(int x,int size,Mask F,Mask suf){
    nodes++;
    if(size>=K){ memcpy(bestsel,sel,sizeof(sel)); return 1; }
    if(x>N) return 0;
    if(size+popcount_range(F,x,N)<K) return 0;
    // select x if legal
    if(!getbit(F,x)){
        Mask F2=F, suf2={0,0};
        suf2=setbit(suf2,x);
        for(int s=1;s<=N-x;s++) if(getbit(suf,s)){
            F2=setbit(F2,x+s); suf2=setbit(suf2,x+s);
        }
        sel[size]=x;
        if(dfs(x+1,size+1,F2,suf2)) return 1;
    }
    // omit x
    if(dfs(x+1,size,F,suf)) return 1;
    return 0;
}
int main(int argc,char**argv){
    N=atoi(argv[1]);K=atoi(argv[2]);
    Mask F={0,0},suf={0,0};
    t0=now_s();
    int r=dfs(1,0,F,suf);
    printf("N=%d K=%d feasible=%d nodes=%lld time=%.2fs",N,K,r,nodes,now_s()-t0);
    if(r){printf(" witness:");for(int i=0;i<K;i++)printf(" %d",bestsel[i]);}
    printf("\n");
    return 0;
}
