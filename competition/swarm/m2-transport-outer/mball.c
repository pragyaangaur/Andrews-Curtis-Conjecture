/* Enumerate Out(F2) = GL(2,Z) by word length in the six cost-1 Nielsen
 * generators, which is exactly the move cost of the cheapest automorphism
 * achieving each outer class.
 *
 * Why the outer class is the right object: the transport test compares
 * canon(phi(r)) with canon(s), where canon is cyclic reduction plus least
 * rotation.  If psi = phi o inn_c then psi(r) = phi(c) phi(r) phi(c)^-1 is a
 * conjugate of phi(r), so canon(psi(r)) = canon(phi(r)).  The matching result
 * therefore depends only on the image of phi in Out(F2) = GL(2,Z).  The four
 * cost-2 generators of the earlier ball (the two conjugations and their
 * inverses) are inner, so they have the identity matrix and add nothing here.
 * Every automorphism word is equivalent in this sense to the word obtained by
 * deleting its conjugation letters, so the minimum cost of an outer class over
 * all automorphisms equals its minimum length over the six letters below.
 *
 * Generators, in order: 0 A:x->xy  1 Ai:x->xy^-1  2 B:y->yx  3 Bi:y->yx^-1
 *                       4 I:x->x^-1 5 J:y->y^-1
 *
 * A matrix is stored as (a,b,c,d) = ab(phi x) followed by ab(phi y).
 * Output: one line per outer class, "cost<TAB>word<TAB>px<TAB>py", where word
 * is the digit string of generator indices in construction order.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NG 6
#define MAXIM 3
static const int8_t GIMG[NG][2][MAXIM] = {
    {{1,2},  {2,0}},      /* A  */
    {{1,-2}, {2,0}},      /* Ai */
    {{1,0},  {2,1}},      /* B  */
    {{1,0},  {2,-1}},     /* Bi */
    {{-1,0}, {2,0}},      /* I  */
    {{1,0},  {-2,0}},     /* J  */
};
static const int LEN[NG][2] = {{2,1},{2,1},{1,2},{1,2},{1,1},{1,1}};
/* abelianised generator matrix: g = ab(GX), h = ab(GY) */
static const int GG[NG][4] = {
    {1,1, 0,1},
    {1,-1, 0,1},
    {1,0, 1,1},
    {1,0, -1,1},
    {-1,0, 0,1},
    {1,0, 0,-1},
};

typedef struct { int a,b,c,d; int32_t parent; int8_t gen; int8_t cost; } Node;
static Node *nd; static long n, cap;

static uint64_t *hk; static int32_t *hv; static size_t hmask;

static uint64_t kh(int a,int b,int c,int d){
    uint64_t h = 1469598103934665603ULL;
    int v[4] = {a,b,c,d};
    for (int i=0;i<4;i++){ uint32_t u=(uint32_t)v[i]; for(int k=0;k<4;k++){ h^=(u>>(8*k))&0xff; h*=1099511628211ULL; } }
    return h;
}
static int32_t hget(uint64_t k){
    size_t i = (size_t)((k*0x9e3779b97f4a7c15ULL)>>16) & hmask;
    while (hk[i] != UINT64_MAX){ if (hk[i]==k) return hv[i]; i=(i+1)&hmask; }
    return -1;
}
static void hput(uint64_t k, int32_t v){
    size_t i = (size_t)((k*0x9e3779b97f4a7c15ULL)>>16) & hmask;
    while (hk[i] != UINT64_MAX && hk[i] != k) i=(i+1)&hmask;
    if (hk[i]==UINT64_MAX) hk[i]=k;
    hv[i]=v;
}

static void push(int a,int b,int c,int d,int32_t parent,int gen,int cost){
    if (n==cap){ cap = cap? cap*2 : 1<<20; nd = realloc(nd,(size_t)cap*sizeof(Node)); if(!nd){fprintf(stderr,"oom\n");exit(1);} }
    nd[n].a=a; nd[n].b=b; nd[n].c=c; nd[n].d=d;
    nd[n].parent=parent; nd[n].gen=(int8_t)gen; nd[n].cost=(int8_t)cost;
    n++;
}

/* t <- substitution of w by generator g, unreduced; returns length */
static int subst_grow(const int8_t *w,int lw,int g,int8_t *t){
    int m=0;
    for (int q=0;q<lw;q++){
        int a=w[q]; int slot = (a==1||a==-1)?0:1; int neg=(a<0);
        int L = LEN[g][slot];
        for (int z=0;z<L;z++){
            int v = neg ? -GIMG[g][slot][L-1-z] : GIMG[g][slot][z];
            t[m++] = (int8_t)v;
        }
    }
    return m;
}
static int fred(int8_t *t,int m,int8_t *o){
    int q=0; for (int r=0;r<m;r++){ if (q && o[q-1]==-t[r]) q--; else o[q++]=t[r]; } return q;
}

int main(int argc,char**argv){
    int maxc = atoi(argv[1]);
    const char *out = argv[2];
    cap = 1<<21; nd = malloc((size_t)cap*sizeof(Node));
    size_t hbits = (maxc<=12)?21:(maxc<=16)?22:24; hmask = ((size_t)1<<hbits)-1;
    hk = malloc(((size_t)1<<hbits)*sizeof(uint64_t)); hv = malloc(((size_t)1<<hbits)*sizeof(int32_t));
    if(!nd||!hk||!hv){fprintf(stderr,"oom init\n");return 1;}
    for (size_t i=0;i<=hmask;i++) hk[i]=UINT64_MAX;
    push(1,0,0,1,-1,-1,0); hput(kh(1,0,0,1),0);
    long long *layeroff = calloc(maxc+2,sizeof(long long));
    layeroff[0]=0;
    for (int c=1;c<=maxc;c++){
        layeroff[c]=n;
        long long lo = layeroff[c-1], hi = n;
        for (long long i=lo;i<hi;i++){
            Node *p = &nd[i];
            for (int g=0;g<NG;g++){
                const int *G = GG[g];
                int a  = p->a*G[0] + p->b*G[2];
                int b  = p->a*G[1] + p->b*G[3];
                int cc = p->c*G[0] + p->d*G[2];
                int d  = p->c*G[1] + p->d*G[3];
                uint64_t k = kh(a,b,cc,d);
                if (hget(k) >= 0) continue;
                push(a,b,cc,d,(int32_t)i,g,c);
                hput(k,(int32_t)(n-1));
            }
        }
        fprintf(stderr,"cost %d: cumulative %ld\n",c,n);
    }
    free(hk); free(hv);
    FILE *f=fopen(out,"w"); if(!f){perror(out);return 1;}
    int *wd = malloc(sizeof(int)*(maxc+2));
    int8_t *px=malloc(1<<18), *py=malloc(1<<18), *t=malloc(1<<20);
    if(!wd||!px||!py||!t){fprintf(stderr,"oom buf\n");return 1;}
    long total=0, maximg=0;
    for (long i=0;i<n;i++){
        int L=0; long j=i; while (nd[j].parent>=0){ wd[L++]=nd[j].gen; j=nd[j].parent; }
        for (int k=0;k<L/2;k++){ int x=wd[k]; wd[k]=wd[L-1-k]; wd[L-1-k]=x; }
        int lx=1,ly=1; px[0]=1; py[0]=2;
        for (int k=0;k<L;k++){
            int g=wd[k];
            int m = subst_grow(px,lx,g,t); lx = fred(t,m,px);
            m = subst_grow(py,ly,g,t);     ly = fred(t,m,py);
        }
        if (lx>maximg) maximg=lx;
        if (ly>maximg) maximg=ly;
        fprintf(f,"%d\t",nd[i].cost);
        for (int k=0;k<L;k++) fputc('0'+wd[k],f);
        fprintf(f,"\t");
        for (int k=0;k<lx;k++) fprintf(f,"%d,",(int)px[k]);
        fprintf(f,"\t");
        for (int k=0;k<ly;k++) fprintf(f,"%d,",(int)py[k]);
        fprintf(f,"\n");
        total++;
    }
    fclose(f);
    fprintf(stderr,"wrote %ld outer classes, max image length %ld\n",total,maximg);
    return 0;
}
