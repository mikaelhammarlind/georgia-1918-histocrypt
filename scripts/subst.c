// Enkel substitution: simulerad hardning. Symboler 0..S-1 i chiffertexten mappas injektivt till 26 bokstaver.
// Kompilera: gcc -O2 -o subst subst.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float Q[456976];
int n, S; int C[4096]; int used[64];
static double score(const int *key){
    double s=0; int m=n-3;
    for(int i=0;i<m;i++){
        int a=key[C[i]],b=key[C[i+1]],c=key[C[i+2]],d=key[C[i+3]];
        s+=Q[((a*26+b)*26+c)*26+d];
    }
    return s/m;
}
static unsigned long rs=88172645463325252UL;
static inline unsigned long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
int main(int argc,char**argv){
    // args: model.bin n iters restarts seed
    FILE*f=fopen(argv[1],"rb"); if(fread(Q,4,456976,f)!=456976){fprintf(stderr,"bad model\n");return 1;}
    fclose(f);
    n=atoi(argv[2]); long iters=atol(argv[3]); int restarts=atoi(argv[4]); rs=strtoul(argv[5],0,10)|1;
    char buf[8192]; if(!fgets(buf,sizeof buf,stdin)) return 1;
    // input: mellanslagsseparerade symbolindex
    int cnt=0; char*p=strtok(buf," \n"); S=0;
    while(p){C[cnt]=atoi(p); if(C[cnt]+1>S)S=C[cnt]+1; cnt++; p=strtok(NULL," \n");}
    if(cnt!=n){fprintf(stderr,"length mismatch %d %d\n",cnt,n);return 1;}
    int bestkey[64]; double best=-1e9;
    for(int r=0;r<restarts;r++){
        int key[64]; int perm[26]; for(int i=0;i<26;i++)perm[i]=i;
        for(int i=25;i>0;i--){int j=xr()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
        for(int i=0;i<S;i++)key[i]=perm[i];
        double cur=score(key), rb=cur; int rbk[64]; memcpy(rbk,key,sizeof key);
        double T0=0.25, T1=0.002;
        for(long it=0;it<iters;it++){
            double T=T0*pow(T1/T0,(double)it/iters);
            int s1=xr()%S, s2;
            int old1=key[s1], old2;
            if(ur()<0.8 || S>=26){ do{s2=xr()%S;}while(s2==s1); old2=key[s2]; key[s1]=old2; key[s2]=old1; }
            else { // byt mot en oanvand bokstav
                int inuse[26]={0}; for(int i=0;i<S;i++)inuse[key[i]]=1;
                int un[26],nu=0; for(int i=0;i<26;i++) if(!inuse[i]) un[nu++]=i;
                if(nu==0) continue; s2=-1; old2=-1; key[s1]=un[xr()%nu];
            }
            double sc=score(key);
            if(sc>=cur || ur()<exp((sc-cur)/T)){ cur=sc; if(cur>rb){rb=cur; memcpy(rbk,key,sizeof key);} }
            else { key[s1]=old1; if(s2>=0) key[s2]=old2; }
        }
        if(rb>best){best=rb; memcpy(bestkey,rbk,sizeof bestkey);}
    }
    printf("%.4f ",best);
    for(int i=0;i<n;i++) putchar('a'+bestkey[C[i]]);
    printf(" | key ");
    for(int i=0;i<S;i++) putchar('a'+bestkey[i]);
    printf("\n");
    return 0;
}
