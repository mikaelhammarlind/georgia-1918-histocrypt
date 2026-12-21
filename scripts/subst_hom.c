// Substitution som tillater homofoner (flera symboler -> samma bokstav), SA. argv: model n iters restarts seed lambda
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float Q[456976];
int n,S; int C[4096]; int freq[64];
static double lambda;
static double score(const int *key){
    double s=0; int m=n-3;
    for(int i=0;i<m;i++){int a=key[C[i]],b=key[C[i+1]],c=key[C[i+2]],d=key[C[i+3]]; s+=Q[((a*26+b)*26+c)*26+d];}
    s/=m;
    if(lambda>0){int used[26]={0},u=0; for(int i=0;i<S;i++) if(!used[key[i]]){used[key[i]]=1;u++;} s-=lambda*(S-u);}
    return s;
}
static unsigned long rs=88172645463325252UL;
static inline unsigned long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"rb"); if(fread(Q,4,456976,f)!=456976){return 1;} fclose(f);
    n=atoi(argv[2]); long iters=atol(argv[3]); int restarts=atoi(argv[4]); rs=strtoul(argv[5],0,10)|1; lambda=atof(argv[6]);
    char buf[8192]; if(!fgets(buf,sizeof buf,stdin)) return 1;
    int cnt=0; char*p=strtok(buf," \n"); S=0;
    while(p){C[cnt]=atoi(p); if(C[cnt]+1>S)S=C[cnt]+1; cnt++; p=strtok(NULL," \n");}
    double best=-1e9; int bestkey[64];
    for(int r=0;r<restarts;r++){
        int key[64]; for(int i=0;i<S;i++) key[i]=xr()%26;
        double cur=score(key), rb=cur; int rbk[64]; memcpy(rbk,key,sizeof key);
        for(long it=0;it<iters;it++){
            double T=0.3*pow(0.003/0.3,(double)it/iters);
            int s=xr()%S, old=key[s]; int nw;
            if(ur()<0.5){ int t=xr()%S; nw=key[t]; if(nw==old) nw=xr()%26;} else nw=xr()%26;
            key[s]=nw;
            double v=score(key);
            if(v>=cur || ur()<exp((v-cur)/T)){cur=v; if(cur>rb){rb=cur; memcpy(rbk,key,sizeof key);}}
            else key[s]=old;
        }
        if(rb>best){best=rb; memcpy(bestkey,rbk,sizeof bestkey);}
    }
    printf("%.4f ",best);
    for(int i=0;i<n;i++) putchar('a'+bestkey[C[i]]);
    printf(" | key "); for(int i=0;i<S;i++) putchar('a'+bestkey[i]); printf("\n");
}
