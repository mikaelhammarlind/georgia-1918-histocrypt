// Transposition ovanpa substitution: tar symbolsekvens. For varje kolumntransposition (bredd w, alla permutationer om w<=8, annars SA)
// och for rail fence, gors basta monoalfabetiska substitution med SA pa 4-gram. Utdata: basta per bredd.
// argv: model wmax iters restarts seed ; stdin: symbolindex
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float Q[456976];
int n,S; int C[4096];
static double score_txt(const int *P,int m){double s=0;for(int i=0;i<m-3;i++){s+=Q[((P[i]*26+P[i+1])*26+P[i+2])*26+P[i+3]];}return s/(m-3);}
static unsigned long rs=88172645463325252UL;
static inline unsigned long xr(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
// basta substitution for en symbolsekvens T (monoalfabetisk, injektiv)
static double best_subst(const int*T,int iters,int restarts,int*out){
    double best=-1e9;int key[64],P[4096];
    for(int r=0;r<restarts;r++){
        int perm[26];for(int i=0;i<26;i++)perm[i]=i;
        for(int i=25;i>0;i--){int j=xr()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
        for(int i=0;i<S;i++)key[i]=perm[i];
        for(int i=0;i<n;i++)P[i]=key[T[i]];
        double cur=score_txt(P,n),rb=cur;int rbk[64];memcpy(rbk,key,sizeof key);
        for(int it=0;it<iters;it++){
            double t=0.25*pow(0.002/0.25,(double)it/iters);
            int s1=xr()%S,s2,old1=key[s1],old2;
            if(ur()<0.8){do{s2=xr()%S;}while(s2==s1);old2=key[s2];key[s1]=old2;key[s2]=old1;}
            else{int inuse[26]={0};for(int i=0;i<S;i++)inuse[key[i]]=1;int un[26],nu=0;for(int i=0;i<26;i++)if(!inuse[i])un[nu++]=i;if(!nu)continue;s2=-1;key[s1]=un[xr()%nu];}
            for(int i=0;i<n;i++)P[i]=key[T[i]];
            double v=score_txt(P,n);
            if(v>=cur||ur()<exp((v-cur)/t)){cur=v;if(cur>rb){rb=cur;memcpy(rbk,key,sizeof key);}}
            else{key[s1]=old1;if(s2>=0)key[s2]=old2;}
        }
        if(rb>best){best=rb;memcpy(out,rbk,sizeof rbk);}
    }
    return best;
}
// kolumntransposition: klartext skrivs radvis i w kolumner, kolumner lases i ordning perm (perm[k]= kolumn som lases som nr k)
// dekryptering: fyll kolumner i lasordning
static void uncol(const int*ct,int*T,int w,const int*perm){
    int rows=(n+w-1)/w; int full=n%w; // antal langa kolumner
    int len[64],start[64];
    for(int c=0;c<w;c++) len[c]=(full==0||c<full)?rows:rows-1;
    int pos=0;
    for(int k=0;k<w;k++){start[perm[k]]=pos;pos+=len[perm[k]];}
    for(int i=0;i<n;i++){int r=i/w,c=i%w;T[i]=ct[start[c]+r];}
}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"rb");if(fread(Q,4,456976,f)!=456976)return 1;fclose(f);
    int wmax=atoi(argv[2]);int iters=atoi(argv[3]);int restarts=atoi(argv[4]);rs=strtoul(argv[5],0,10)|1;
    char buf[8192];if(!fgets(buf,sizeof buf,stdin))return 1;
    int cnt=0;char*p=strtok(buf," \n");S=0;
    while(p){C[cnt]=atoi(p);if(C[cnt]+1>S)S=C[cnt]+1;cnt++;p=strtok(NULL," \n");}
    n=cnt;
    int T[4096],key[64];
    for(int w=2;w<=wmax;w++){
        double best=-1e9;int bp[16],bk[64];int perm[16];
        if(w<=8){
            for(int i=0;i<w;i++)perm[i]=i;
            // Heap
            int c[16]={0};int idx[16];for(int i=0;i<w;i++)idx[i]=i;
            // iterera permutationer via rekursion: enkel: anvand std via next
            // generera med next_permutation
            while(1){
                uncol(C,T,w,idx);
                double v=best_subst(T,iters,restarts,key);
                if(v>best){best=v;memcpy(bp,idx,sizeof bp);memcpy(bk,key,sizeof bk);}
                int i=w-2;while(i>=0&&idx[i]>=idx[i+1])i--;if(i<0)break;
                int j=w-1;while(idx[j]<=idx[i])j--;int t=idx[i];idx[i]=idx[j];idx[j]=t;
                for(int a=i+1,b=w-1;a<b;a++,b--){t=idx[a];idx[a]=idx[b];idx[b]=t;}
            }
        } else {
            for(int rr=0;rr<6;rr++){
                int idx[16];for(int i=0;i<w;i++)idx[i]=i;
                for(int i=w-1;i>0;i--){int j=xr()%(i+1);int t=idx[i];idx[i]=idx[j];idx[j]=t;}
                uncol(C,T,w,idx);double cur=best_subst(T,iters,restarts,key),lb=cur;int lp[16],lk[64];memcpy(lp,idx,sizeof lp);memcpy(lk,key,sizeof lk);
                for(int it=0;it<3000;it++){
                    double t=0.1*pow(0.001/0.1,(double)it/3000);
                    int a=xr()%w,b=xr()%w;if(a==b)continue;int tt=idx[a];idx[a]=idx[b];idx[b]=tt;
                    uncol(C,T,w,idx);double v=best_subst(T,iters/2,2,key);
                    if(v>=cur||ur()<exp((v-cur)/t)){cur=v;if(cur>lb){lb=cur;memcpy(lp,idx,sizeof lp);memcpy(lk,key,sizeof lk);}}
                    else{tt=idx[a];idx[a]=idx[b];idx[b]=tt;}
                }
                if(lb>best){best=lb;memcpy(bp,lp,sizeof bp);memcpy(bk,lk,sizeof bk);}
            }
        }
        uncol(C,T,w,bp);
        printf("w %d %.4f perm",w,best);for(int i=0;i<w;i++)printf(" %d",bp[i]);printf(" | ");
        for(int i=0;i<n;i++)putchar('a'+bk[T[i]]);printf("\n");fflush(stdout);
    }
    return 0;
}
