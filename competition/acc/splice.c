/* Global suffix splicing.
 *
 * Every recorded path is a walk from a scored presentation to the target. If two
 * paths visit the same presentation, either can switch onto the other's tail
 * there. So the union of all recorded paths is a graph, and the shortest path
 * from each start to the target inside that graph is a legitimate solution.
 *
 * One reverse breadth first search from the target gives every visited
 * presentation its exact distance to the target using recorded moves only, and
 * reconstruction follows any edge that decreases that distance. This costs one
 * pass over the union instead of one search per presentation, and it cannot
 * invent a move that was never recorded.
 *
 *   splice scored.in runs/best.tsv out.tsv
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 512
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;

static int fred(int8_t *w, int n) {
    int t = 0;
    for (int i = 0; i < n; i++) { int c = w[i];
        if (t > 0 && w[t-1] == -c) t--; else w[t++] = (int8_t)c; }
    return t;
}
static int apply(State *s, int m) {
    static const int8_t G[4] = {1,-1,2,-2};
    int8_t b[2*MAXLEN]; int n;
    if (m==0||m==1) {
        const int8_t *src = m ? s->w1 : s->w0; int L = m ? s->l1 : s->l0;
        for (int i=0;i<L;i++) b[i] = (int8_t)(-src[L-1-i]);
        if (m) memcpy(s->w1,b,(size_t)L); else memcpy(s->w0,b,(size_t)L);
        return 1;
    }
    if (m>=2&&m<=5) {
        int t0=(m<=3); const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
        const int8_t *y=t0?s->w1:s->w0; int ly=t0?s->l1:s->l0;
        memcpy(b,x,(size_t)lx);
        if (m==2||m==4) memcpy(b+lx,y,(size_t)ly);
        else for(int i=0;i<ly;i++) b[lx+i]=(int8_t)(-y[ly-1-i]);
        n=fred(b,lx+ly);
        if (n > MAXLEN) return 0;
        if (t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}
        else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;}
        return 1;
    }
    { int g=G[(m-6)%4]; int t0=(m<10);
      const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
      b[0]=(int8_t)g; memcpy(b+1,x,(size_t)lx); b[1+lx]=(int8_t)(-g);
      n=fred(b,lx+2);
      if (n > MAXLEN) return 0;
      if (t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}
      else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;} }
    return 1;
}
static uint64_t hsh(const State *s) {
    uint64_t h = 1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;
    h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++) h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++) h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;
    return h;
}
static uint64_t *hkey; static int32_t *hval; static size_t hmask;
static void hinit(size_t cap){ hkey=calloc(cap,8); hval=malloc(cap*4);
    for(size_t i=0;i<cap;i++) hval[i]=-1; hmask=cap-1; }
static int32_t hget(uint64_t k){ size_t i=k&hmask; while(hval[i]>=0){ if(hkey[i]==k) return hval[i]; i=(i+1)&hmask;} return -1; }
static int32_t hput(uint64_t k,int32_t v){ size_t i=k&hmask; while(hval[i]>=0){ if(hkey[i]==k) return hval[i]; i=(i+1)&hmask;} hkey[i]=k; hval[i]=v; return -1; }

static int ndig(int x){ int n=0; if(!x) return 1; while(x){n++;x/=10;} return n; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s scored.in runs/best.tsv out.tsv\n", argv[0]); return 2; }
    /* initial presentations */
    static char sids[12000][16]; static State sinit[12000]; int ns = 0;
    FILE *fs = fopen(argv[1], "r"); if (!fs) { perror(argv[1]); return 1; }
    char line[1<<16];
    while (fgets(line, sizeof line, fs) && ns < 12000) {
        char *t1 = strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2 = strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        snprintf(sids[ns], 16, "%s", line);
        State s; memset(&s,0,sizeof s);
        int n=0; const char *p=t1+1; while(*p&&*p!='\t'&&*p!='\n'){ while(*p==' '||*p==',')p++; if(*p=='\t'||*p=='\n'||!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w0[n++]=(int8_t)v; p=e;}
        s.l0=(int16_t)n; n=0; p=t2+1; while(*p&&*p!='\t'&&*p!='\n'){ while(*p==' '||*p==',')p++; if(*p=='\t'||*p=='\n'||!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w1[n++]=(int8_t)v; p=e;}
        s.l1=(int16_t)n; sinit[ns++]=s;
    }
    fclose(fs);
    size_t hcap = 1<<23; hinit(hcap);
    /* edges */
    size_t ecap = 1<<21, ne = 0;
    int32_t *ef = malloc(ecap*4), *et = malloc(ecap*4); int8_t *em = malloc(ecap);
    /* path starts */
    size_t pcap = 8192, np = 0;
    struct P { char id[16]; int32_t start; int len; int32_t *edgeidx; } *paths = malloc(pcap*sizeof *paths);
    FILE *fb = fopen(argv[2], "r"); if (!fb) { perror(argv[2]); return 1; }
    int32_t nnodes = 0;
    int32_t goal = -2;
    while (fgets(line, sizeof line, fb)) {
        if (!strncmp(line, "id\t", 3)) continue;
        char *t1=strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2=strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        char *t3=strchr(t2+1,'\t'); if(!t3) continue; *t3=0;
        char *t4=strchr(t3+1,'\t'); if(!t4) continue; *t4=0;
        char *mv=strchr(t4+1,'['); if(!mv) continue;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sids[i],line)){si=i;break;}
        if(si<0) continue;

        if(np==pcap){pcap*=2; paths=realloc(paths,pcap*sizeof *paths);}
        struct P *P=&paths[np]; snprintf(P->id,16,"%s",line);
        State s=sinit[si];
        uint64_t h0=hsh(&s); int32_t n0=hget(h0); if(n0<0){n0=nnodes++; hput(h0,n0);} 
        P->start=n0; P->len=0; P->edgeidx=malloc(sizeof(int32_t)*8192);

        const char *q=mv+1; int32_t cur=n0;
        while(*q && *q!=']'){
            while(*q==','||*q==' ')q++;
            if(*q==']'||!*q)break;
            char*e; long m=strtol(q,&e,10); if(e==q)break; q=e;
            if(np==1) fprintf(stderr,"B %d %ld %d %d\n",P->len,m,(int)s.l0,(int)s.l1);
            if (m < 0 || m > 13) break;
            if (P->len >= 8000) break;
            if (!apply(&s,(int)m)) break;
            uint64_t h=hsh(&s); int32_t nx=hget(h);
            if(nx<0){nx=nnodes++; hput(h,nx);}
            if(s.l0==1&&s.l1==1&&s.w0[0]==1&&s.w1[0]==2) goal=nx;
            if(ne==ecap){ecap*=2; ef=realloc(ef,ecap*4); et=realloc(et,ecap*4); em=realloc(em,ecap);}
            ef[ne]=cur; et[ne]=nx; em[ne]=(int8_t)m; P->edgeidx[P->len++]=(int32_t)ne; ne++;
            cur=nx;
        }
        np++;
    }
    fclose(fb);
    if (goal < 0) { fprintf(stderr, "splice: target state never reached\n"); return 1; }
    fprintf(stderr, "splice: %zu paths, %d states, %zu edges\n", np, nnodes, ne);
    /* reverse CSR */
    int32_t *rhead = malloc(sizeof(int32_t)*(size_t)nnodes);
    for (int32_t i=0;i<nnodes;i++) rhead[i]=-1;
    int32_t *rnext = malloc(sizeof(int32_t)*ne);
    for (size_t e=0;e<ne;e++){ rnext[e]=rhead[et[e]]; rhead[et[e]]=(int32_t)e; }
    int32_t *dist = malloc(sizeof(int32_t)*(size_t)nnodes);
    for (int32_t i=0;i<nnodes;i++) dist[i]=-1;
    int32_t *queue = malloc(sizeof(int32_t)*(size_t)nnodes);
    int32_t qh=0, qt=0; dist[goal]=0; queue[qt++]=goal;
    while(qh<qt){ int32_t u=queue[qh++];
        for(int32_t e=rhead[u]; e>=0; e=rnext[e]){ int32_t v=ef[e];
            if(dist[v]<0){ dist[v]=dist[u]+1; queue[qt++]=v; } } }
    /* forward adjacency to walk down the distance */
    int32_t *fhead = malloc(sizeof(int32_t)*(size_t)nnodes);
    for (int32_t i=0;i<nnodes;i++) fhead[i]=-1;
    int32_t *fnext = malloc(sizeof(int32_t)*ne);
    for (size_t e=0;e<ne;e++){ fnext[e]=fhead[ef[e]]; fhead[ef[e]]=(int32_t)e; }
    FILE *fo = fopen(argv[3], "w");
    if (!fo) { perror(argv[3]); return 1; }
    size_t saved = 0, improved = 0;
    for (size_t i=0;i<np;i++) {
        struct P *P=&paths[i];
        int32_t cur=P->start; int oldlen=P->len;
        if (dist[cur] < 0) { continue; }
        fprintf(fo, "%s\t%d\t0\t[", P->id, dist[cur]);
        int first=1; int guard=0;
        while (cur != goal && guard++ < 100000) {
            int32_t pick=-1;
            for (int32_t e=fhead[cur]; e>=0; e=fnext[e]) {
                if (dist[et[e]] == dist[cur]-1) { pick=e; break; }
            }
            if (pick<0) break;
            fprintf(fo, "%s%d", first?"":",", (int)em[pick]); first=0;
            cur = et[pick];
        }
        fprintf(fo, "]\t-\n");
        if (dist[P->start] < oldlen) { saved += (size_t)(oldlen - dist[P->start]); improved++; }
    }
    fclose(fo);
    fprintf(stderr, "splice: improved %zu paths, saved %zu moves\n", improved, saved);
    return 0;
}
