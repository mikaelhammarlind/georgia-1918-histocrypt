// Enkel substitution med lasta tilldelningar. stdin rad 1: symbolindex; rad 2: for varje symbol -1 eller bokstavsindex (last).
// argv: model n iters restarts seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float Q[456976];
int n,S; int C[4096]; int fixed_[64];
static double score(const int *key){
    double s=0; int m=n-3;
    for(int i=0;i<m;i++){int a=key[C[i]],b=key[C[i+1]],c=key[C[i+2]],d=key[C[i+3]]; s+=Q[((a*26+b)*26+c)*26+d];}
    return s/m;
}
static unsigned long rs=88172645463325252UL;
static inline unsigned long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"rb"); if(fread(Q,4,456976,f)!=456976){return 1;} fclose(f);
    n=atoi(argv[2]); long iters=atol(argv[3]); int restarts=atoi(argv[4]); rs=strtoul(argv[5],0,10)|1;
    char buf[8192]; if(!fgets(buf,sizeof buf,stdin)) return 1;
    int cnt=0; char*p=strtok(buf," \n"); S=0;
    while(p){C[cnt]=atoi(p); if(C[cnt]+1>S)S=C[cnt]+1; cnt++; p=strtok(NULL," \n");}
    if(!fgets(buf,sizeof buf,stdin)) return 1;
    int k=0; p=strtok(buf," \n"); while(p&&k<64){fixed_[k++]=atoi(p);p=strtok(NULL," \n");}
    double best=-1e9; int bestkey[64];
    for(int r=0;r<restarts;r++){
        int key[64]; int perm[26]; for(int i=0;i<26;i++)perm[i]=i;
        for(int i=25;i>0;i--){int j=xr()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
        int pi=0; int usedL[26]={0};
        for(int i=0;i<S;i++) if(fixed_[i]>=0){key[i]=fixed_[i]; usedL[fixed_[i]]=1;}
        for(int i=0;i<S;i++) if(fixed_[i]<0){ while(usedL[perm[pi]]) pi++; key[i]=perm[pi]; usedL[perm[pi]]=1; pi++;}
        double cur=score(key), rb=cur; int rbk[64]; memcpy(rbk,key,sizeof key);
        for(long it=0;it<iters;it++){
            double T=0.25*pow(0.002/0.25,(double)it/iters);
            int s1=xr()%S; if(fixed_[s1]>=0) continue;
            int s2=-1, old1=key[s1], old2;
            if(ur()<0.8){ int tries=0; do{s2=xr()%S; tries++;}while((s2==s1||fixed_[s2]>=0)&&tries<50); if(s2==s1||fixed_[s2]>=0) continue; old2=key[s2]; key[s1]=old2; key[s2]=old1; }
            else { int inuse[26]={0}; for(int i=0;i<S;i++)inuse[key[i]]=1; int un[26],nu=0; for(int i=0;i<26;i++) if(!inuse[i]) un[nu++]=i; if(!nu) continue; old2=-1; key[s1]=un[xr()%nu]; }
            double v=score(key);
            if(v>=cur||ur()<exp((v-cur)/T)){cur=v; if(cur>rb){rb=cur; memcpy(rbk,key,sizeof key);}}
            else {key[s1]=old1; if(s2>=0) key[s2]=old2;}
        }
        if(rb>best){best=rb; memcpy(bestkey,rbk,sizeof bestkey);}
    }
    printf("%.4f ",best);
    for(int i=0;i<n;i++) putchar('a'+bestkey[C[i]]);
    printf(" | key "); for(int i=0;i<S;i++) putchar('a'+bestkey[i]); printf("\n");
}
