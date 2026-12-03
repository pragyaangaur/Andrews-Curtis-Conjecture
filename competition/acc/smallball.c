/* Small-ball transport.
 *
 * If some state S is reachable from an unsolved presentation P in d moves, and
 * S already lies on one of our stored paths at position i, then moves 1..d
 * followed by the stored tail from i is a complete path from P to the target.
 * So every unsolved id whose ball of radius K meets our stored states is solved
 * for the cost of a depth-K breadth first search and no search at all.
 *
 *   smallball SCORED BEST K OUT
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 128
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;

static int fred(int8_t *w, int n) {
    int t = 0;
    for (int i = 0; i < n; i++) { int c = w[i];
        if (t > 0 && w[t-1] == -c) t--; else w[t++] = (int8_t)c; }
    return t;
}
static void apply(State *s, int m) {
    static const int8_t G[4] = {1,-1,2,-2};
    int8_t b[2*MAXLEN]; int n;
    if (m==0||m==1) {
        const int8_t *src = m ? s->w1 : s->w0; int L = m ? s->l1 : s->l0;
        for (int i=0;i<L;i++) b[i] = (int8_t)(-src[L-1-i]);
        if (m) memcpy(s->w1,b,(size_t)L); else memcpy(s->w0,b,(size_t)L);
        return;
    }
    if (m>=2&&m<=5) {
        int t0=(m<=3); const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
        const int8_t *y=t0?s->w1:s->w0; int ly=t0?s->l1:s->l0;
        memcpy(b,x,(size_t)lx);
        if (m==2||m==4) memcpy(b+lx,y,(size_t)ly);
        else for(int i=0;i<ly;i++) b[lx+i]=(int8_t)(-y[ly-1-i]);
        n=fred(b,lx+ly);
        if (t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}
        else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;}
        return;
    }
    { int g=G[(m-6)%4]; int t0=(m<10);
      const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
      b[0]=(int8_t)g; memcpy(b+1,x,(size_t)lx); b[1+lx]=(int8_t)(-g);
      n=fred(b,lx+2);
      if (t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}
      else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;} }
}
static uint64_t hsh(const State *s) {
    uint64_t h = 1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;
    h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++) h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++) h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;
    return h;
}

/* hash set: state hash -> (path, position), open addressing */
typedef struct { uint64_t k; int32_t path; int32_t pos; uint8_t used; } Slot;
static Slot *tab; static size_t tmask;

static void put(uint64_t k, int32_t p, int32_t pos) {
    size_t i = k & tmask;
    while (tab[i].used) { if (tab[i].k == k) return; i = (i+1) & tmask; }
    tab[i].used = 1; tab[i].k = k; tab[i].path = p; tab[i].pos = pos;
}
static int get(uint64_t k, int32_t *p, int32_t *pos) {
    size_t i = k & tmask;
    while (tab[i].used) { if (tab[i].k == k) { *p = tab[i].path; *pos = tab[i].pos; return 1; } i = (i+1) & tmask; }
    return 0;
}


static int32_t *g_plen; static int8_t **g_pmv;

/* Recursive enumeration of all move sequences up to depth K, checking each
 * reached state against the corpus index. Exhaustive, so a negative answer is a
 * proof that no prefix of that length reaches a corpus state with a tail short
 * enough to beat the bar. */
static int g_K;
static State g_start;
static int32_t g_bestpath=-1, g_bestpos=-1; static int g_besttot=1<<30;
static int8_t g_seq[8]; static int8_t g_bestseq[8]; static int g_bestlen=0;
static int32_t g_bar=0;

static void rec(int d, State s) {
    int32_t pp, pos;
    if (get(hsh(&s), &pp, &pos)) {
        int tot = d + (g_plen[pp] - pos);
        if (tot < g_besttot) { g_besttot = tot; g_bestpath = pp; g_bestpos = pos; g_bestlen = d;
            memcpy(g_bestseq, g_seq, (size_t)d); }
    }
    if (d >= g_K) return;
    for (int m = 0; m < 14; m++) {
        State t = s; apply(&t, m);
        g_seq[d] = (int8_t)m;
        rec(d + 1, t);
    }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s SCORED BEST K OUT\n", argv[0]); return 2; }
    int K = atoi(argv[3]);
    /* scored initial presentations */
    static char *sid[12000]; static State sinit[12000]; int ns = 0;
    FILE *fs = fopen(argv[1], "r"); if (!fs) { perror(argv[1]); return 1; }
    static char line[1 << 20];
    while (fgets(line, sizeof line, fs) && ns < 12000) {
        char *t1=strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2=strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        char *nl=strchr(t2+1,'\n'); if(nl)*nl=0;
        sid[ns]=strdup(line);
        State s; memset(&s,0,sizeof s);
        int n=0; const char *p=t1+1;
        while(*p){ while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w0[n++]=(int8_t)v; p=e; }
        s.l0=(int16_t)n; n=0; p=t2+1;
        while(*p){ while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w1[n++]=(int8_t)v; p=e; }
        s.l1=(int16_t)n; sinit[ns++]=s;
    }
    fclose(fs);
    /* stored paths */
    size_t cap = 1<<22; tab = calloc(cap, sizeof(Slot)); tmask = cap-1;
    static int8_t **pmv; static int32_t *plen; static int32_t *pstart;
    size_t pcap = 8192, np = 0;
    pmv = malloc(pcap*sizeof *pmv); plen = malloc(pcap*4); pstart = malloc(pcap*4);
    FILE *fb = fopen(argv[2], "r"); if (!fb) { perror(argv[2]); return 1; }
    while (fgets(line, sizeof line, fb)) {
        if (!strncmp(line,"id\t",3)) continue;
        char *t1=strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2=strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        char *t3=strchr(t2+1,'\t'); if(!t3) continue; *t3=0;
        char *t4=strchr(t3+1,'\t'); if(!t4) continue; *t4=0;
        char *mv=strchr(t4+1,'['); if(!mv) continue;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],line)){si=i;break;}
        if(si<0) continue;
        if(np==pcap){pcap*=2; pmv=realloc(pmv,pcap*sizeof *pmv); plen=realloc(plen,pcap*4); pstart=realloc(pstart,pcap*4);}
        int8_t *buf = malloc(8192); int n=0;
        const char *q=mv+1;
        while(*q && *q!=']'){ while(*q==','||*q==' ')q++; if(*q==']'||!*q)break; char*e; long m=strtol(q,&e,10); if(e==q)break; buf[n++]=(int8_t)m; q=e; }
        pmv[np]=buf; plen[np]=n; pstart[np]=si;
        /* register every state along the path */
        State s=sinit[si]; put(hsh(&s), (int32_t)np, 0);
        for (int i=0;i<n;i++){ apply(&s, buf[i]); put(hsh(&s), (int32_t)np, i+1); }
        np++;
    }
    fclose(fb);
    g_plen = plen; g_pmv = pmv;
    fprintf(stderr, "stored %zu paths, indexed\n", np);
    /* held ids */
    static char held[12000][16]; int nh=0;
    for (size_t i=0;i<np;i++) { snprintf(held[nh++],16,"%s",sid[pstart[i]]); }
    /* BFS from each unsolved id */
    FILE *fo = fopen(argv[4], "w"); if(!fo){perror(argv[4]);return 1;}
    long found=0, tried=0;
    for (int si=0; si<ns; si++) {
        int isheld=0; for(int i=0;i<nh;i++) if(!strcmp(held[i],sid[si])){isheld=1;break;}
        if (isheld) continue;
        tried++;
        int8_t seq[8];
        int hitpath=-1, hitpos=-1, nd=0;
        g_K = K; g_start = sinit[si];
        g_besttot = 1<<30; g_bestpath = -1; g_bestpos = -1; g_bestlen = 0;
        g_bar = 0;
        rec(0, g_start);
        if (g_bestpath >= 0) { hitpath = g_bestpath; hitpos = g_bestpos; nd = g_bestlen;
            memcpy(seq, g_bestseq, (size_t)nd); }
        if (hitpath>=0) {
            fprintf(fo, "%s\t%d\t0\t[", sid[si], nd + (plen[hitpath]-hitpos));
            int first=1;
            for (int i=0;i<nd;i++){ fprintf(fo,"%s%d",first?"":",",(int)seq[i]); first=0; }
            for (int i=hitpos;i<plen[hitpath];i++){ fprintf(fo,"%s%d",first?"":",",(int)pmv[hitpath][i]); first=0; }
            fprintf(fo,"]\t-\n");
            found++;
        }
    }
    fclose(fo);
    fprintf(stderr, "smallball K=%d: tried %ld unsolved, found %ld\n", K, tried, found);
    return 0;
}
