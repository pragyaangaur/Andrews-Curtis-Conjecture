/* Abstract AC engine, exact quotient of ac-r2-v1 by conjugation.
 *
 * A state is a pair of freely-and-cyclically reduced words over {+-1,+-2},
 * each stored as the lexicographically least of its rotations.
 *
 * Conjugation by an arbitrary word is a real ac-r2-v1 move (one move per
 * letter, ids 6..13 for r0 and 10..13 for r1), so on the level of classes
 * ("circular words") conjugation is free.  The six effective moves are the two
 * inversions and the four right multiplications.  The class of a product of two
 * circular words is NOT independent of the rotations chosen as starting points
 * (verified counterexample in the report), so the effective move set from a
 * class pair (U,V) is: pick i in {0,1}, sign +-1, a rotation s of r_i and a
 * rotation t of r_j, replace r_i by the class of rot_s(r_i)*rot_t(r_j)^sign.
 * rotmode 0 restricts to s=t=0 for every state (the earlier, weaker model);
 * rotmode 1 enumerates all rotations, which is the exact quotient move set.
 * Total relator length of a class is well defined, so floors are exact.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 72
typedef signed char L;
typedef struct { int n; L w[MAXLEN]; } Word;
typedef struct { Word r[2]; } St;

static int least_rot(const L *s, int n){
    if(n<=1) return 0;
    int i=0, j=1, k=0;
    while(i<n && j<n && k<n){
        L a=s[(i+k)%n], b=s[(j+k)%n];
        if(a==b){k++;continue;}
        if(a>b){ i=i+k+1; if(i<=j) i=j+1; }
        else   { j=j+k+1; if(j<=i) j=i+1; }
        k=0;
    }
    return (i<j)?i:j;
}

static void canon(Word *a){
    int n=a->n;
    if(n==0) return;
    int i=0, j=n-1;
    while(i<j && a->w[i]==-a->w[j]){ i++; j--; }
    int m=j-i+1;
    if(m<=0){ a->n=0; return; }
    L t[MAXLEN];
    for(int q=0;q<m;q++) t[q]=a->w[i+q];
    int s=least_rot(t,m);
    for(int q=0;q<m;q++) a->w[q]=t[(s+q)%m];
    a->n=m;
}

static inline int tot(const St *s){ return s->r[0].n + s->r[1].n; }
static inline int minsing(const St *s){ int a=s->r[0].n,b=s->r[1].n; return a<b?a:b; }
static int isperm(const St *s){
    return s->r[0].n==1 && s->r[1].n==1 && abs((int)s->r[0].w[0])!=abs((int)s->r[1].w[0]);
}

/* product of rot_s(A) with rot_t(B)^sign, freely reduced, then class */
static void mkprod(const Word *A, int si, const Word *B, int ti, int sign, Word *out){
    L buf[2*MAXLEN]; int m=0;
    for(int k=0;k<A->n;k++) buf[m++]=A->w[(si+k)%A->n];
    if(sign>0){ for(int k=0;k<B->n;k++) buf[m++]=B->w[(ti+k)%B->n]; }
    else { for(int k=0;k<B->n;k++) buf[m++]=-B->w[(ti+B->n-1-k)%B->n]; }
    /* free reduction */
    int n=0;
    for(int i=0;i<m;i++){ L c=buf[i]; if(n>0 && buf[n-1]==-c) n--; else buf[n++]=c; }
    if(n>MAXLEN){ out->n=0; return; }
    out->n=n;
    for(int i=0;i<n;i++) out->w[i]=buf[i];
    canon(out);
}

/* enumerate children; returns count.  cap: skip child if total length > cap */
static int children(const St *s, St *out, int maxout, int rotmode, int cap){
    int n=0;
    for(int i=0;i<2;i++){
        const Word *A=&s->r[i], *B=&s->r[1-i];
        int a=A->n, b=B->n;
        if(a==0||b==0) continue;
        int as = rotmode? a:1, bs = rotmode? b:1;
        for(int sign=1; sign>=-1; sign-=2)
        for(int si=0; si<as; si++)
        for(int ti=0; ti<bs; ti++){
            Word t; mkprod(A,si,B,ti,sign,&t);
            St o=*s; o.r[i]=t;
            if(cap && tot(&o) > cap) continue;
            if(n<maxout) out[n++]=o;
        }
    }
    return n;
}

static void invert_w(Word *a){ for(int i=0;i<a->n;i++) a->w[i]=-a->w[i]; }

static inline uint64_t hashst(const St *s){
    uint64_t h = 1469598103934665603ULL;
    for(int k=0;k<2;k++){
        h ^= (uint64_t)(s->r[k].n+7); h *= 1099511628211ULL;
        for(int i=0;i<s->r[k].n;i++){ h ^= (uint64_t)(s->r[k].w[i]+10); h *= 1099511628211ULL; }
    }
    return h;
}
static int steq(const St *a, const St *b){
    if(a->r[0].n!=b->r[0].n||a->r[1].n!=b->r[1].n) return 0;
    for(int i=0;i<a->r[0].n;i++) if(a->r[0].w[i]!=b->r[0].w[i]) return 0;
    for(int i=0;i<a->r[1].n;i++) if(a->r[1].w[i]!=b->r[1].w[i]) return 0;
    return 1;
}

typedef struct { St *tab; uint64_t *h; unsigned char *used; size_t cap, cnt; } HSet;
static void hs_init(HSet *H, size_t cap){
    H->cap=cap; H->cnt=0;
    H->tab=calloc(cap,sizeof(St)); H->h=calloc(cap,sizeof(uint64_t)); H->used=calloc(cap,1);
    if(!H->tab){fprintf(stderr,"oom\n");exit(2);}
}
static void hs_free(HSet *H){ free(H->tab); free(H->h); free(H->used); }
static int hs_add(HSet *H, const St *s, uint64_t hv){
    if(H->cnt*10 > H->cap*9) return -1;
    size_t i = hv & (H->cap-1);
    while(H->used[i]){
        if(H->h[i]==hv && steq(&H->tab[i], s)) return 0;
        i=(i+1)&(H->cap-1);
    }
    H->used[i]=1; H->h[i]=hv; H->tab[i]=*s; H->cnt++;
    return 1;
}

static int ablen(const St *s){
    int a=0;
    for(int k=0;k<2;k++){
        int ex=0, ey=0;
        for(int i=0;i<s->r[k].n;i++){ L c=s->r[k].w[i]; if(c==1)ex++; else if(c==-1)ex--; else if(c==2)ey++; else ey--; }
        a += abs(ex)+abs(ey);
    }
    return a;
}
static int score_of(const St *s, int variant){
    int t=tot(s);
    switch(variant){
    case 0: return t;
    case 1: { int mx = s->r[0].n>s->r[1].n?s->r[0].n:s->r[1].n; return 4*t+mx; }
    case 2: return 4*t + ablen(s);
    case 3: return t*64 + minsing(s);   /* waypoint: short single relator first */
    default: return t;
    }
}

static int parse_word(const char *tok, Word *w){
    int n=0; const char *p=tok;
    while(*p){
        while(*p==','||*p==' '||*p=='\t') p++;
        if(!*p) break;
        int v=0,sg=1;
        if(*p=='-'){sg=-1;p++;}
        while(*p>='0'&&*p<='9'){ v=v*10+(*p-'0'); p++; }
        if(n>=MAXLEN){fprintf(stderr,"word too long\n");return -1;}
        w->w[n++]=(L)(sg*v);
    }
    w->n=n; canon(w); return 0;
}
static void print_word(const Word *w){
    printf("[");
    for(int i=0;i<w->n;i++) printf("%d%s",w->w[i], i+1<w->n?",":"");
    printf("]");
}
