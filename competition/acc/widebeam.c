/* Wide beam with an exact-goal stop and a length ceiling.
 *
 * Only candidates whose score beats the worst score currently in the beam are
 * kept, so the working set stays near the beam width instead of the number of
 * successors. That is what makes a width of 100000 affordable.
 *
 *   widebeam SCORED WORKLIST OUT WIDTH MAXDEPTH VARIANT
 * WORKLIST rows: gap k_teams id our best target   (tab separated)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 256
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;

static const int8_t G[4] = {1,-1,2,-2};
static int fred(int8_t *w, int n) {
    int t = 0;
    for (int i = 0; i < n; i++) { int c = w[i];
        if (t > 0 && w[t-1] == -c) t--; else w[t++] = (int8_t)c; }
    return t;
}
static int apply(const State *s, int m, State *o) {
    int8_t b[2*MAXLEN]; int n;
    if (m == 0 || m == 1) {
        const int8_t *src = m ? s->w1 : s->w0; int L = m ? s->l1 : s->l0;
        for (int i = 0; i < L; i++) b[i] = (int8_t)(-src[L-1-i]);
        *o = *s;
        if (m) memcpy(o->w1, b, (size_t)L); else memcpy(o->w0, b, (size_t)L);
        return 1;
    }
    if (m >= 2 && m <= 5) {
        int t0 = (m <= 3);
        const int8_t *x = t0 ? s->w0 : s->w1; int lx = t0 ? s->l0 : s->l1;
        const int8_t *y = t0 ? s->w1 : s->w0; int ly = t0 ? s->l1 : s->l0;
        if (lx + ly > 2*MAXLEN) return 0;
        memcpy(b, x, (size_t)lx);
        if (m == 2 || m == 4) memcpy(b + lx, y, (size_t)ly);
        else for (int i = 0; i < ly; i++) b[lx+i] = (int8_t)(-y[ly-1-i]);
        n = fred(b, lx + ly);
        if (n > MAXLEN) return 0;
        *o = *s;
        if (t0) { memcpy(o->w0, b, (size_t)n); o->l0 = (int16_t)n; }
        else { memcpy(o->w1, b, (size_t)n); o->l1 = (int16_t)n; }
        return 1;
    }
    { int g = G[(m-6)%4]; int t0 = (m < 10);
      const int8_t *x = t0 ? s->w0 : s->w1; int lx = t0 ? s->l0 : s->l1;
      b[0] = (int8_t)g; memcpy(b+1, x, (size_t)lx); b[1+lx] = (int8_t)(-g);
      n = fred(b, lx + 2);
      if (n > MAXLEN) return 0;
      *o = *s;
      if (t0) { memcpy(o->w0, b, (size_t)n); o->l0 = (int16_t)n; }
      else { memcpy(o->w1, b, (size_t)n); o->l1 = (int16_t)n; } }
    return 1;
}
static uint64_t hsh(const State *s) {
    uint64_t h = 1469598103934665603ULL;
    h = (h ^ (uint64_t)(uint16_t)s->l0) * 1099511628211ULL;
    h = (h ^ (uint64_t)(uint16_t)s->l1) * 1099511628211ULL;
    for (int i = 0; i < s->l0; i++) h = (h ^ (uint64_t)(uint8_t)(s->w0[i]+3)) * 1099511628211ULL;
    for (int i = 0; i < s->l1; i++) h = (h ^ (uint64_t)(uint8_t)(s->w1[i]+3)) * 1099511628211ULL;
    return h;
}
static int is_goal(const State *s) {
    return s->l0 == 1 && s->l1 == 1 && s->w0[0] == 1 && s->w1[0] == 2;
}
static float sc(const State *s, int variant) {
    int a1=0,a2=0,b1=0,b2=0;
    for (int i=0;i<s->l0;i++){int c=s->w0[i]; if(c==1)a1++;else if(c==-1)a1--;else if(c==2)a2++;else a2--;}
    for (int i=0;i<s->l1;i++){int c=s->w1[i]; if(c==1)b1++;else if(c==-1)b1--;else if(c==2)b2++;else b2--;}
    int tot = s->l0 + s->l1;
    if (variant == 1) return (float)tot;
    return 4.0f*tot + (float)(abs(a1)+abs(a2)+abs(b1)+abs(b2));
}


typedef struct { float sc; int32_t i; } Idx;
static int cmpidx(const void *a, const void *b) {
    float x = ((const Idx *)a)->sc, y = ((const Idx *)b)->sc;
    return (x < y) ? -1 : (x > y) ? 1 : 0;
}

typedef struct { State s; int32_t par; int8_t mv; float sc; } Node;

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: %s SCORED WORKLIST OUT WIDTH MAXDEPTH VARIANT\n", argv[0]); return 2; }
    int W = atoi(argv[4]), D = atoi(argv[5]), variant = atoi(argv[6]);

    static char *sid[12000]; static State sinit[12000]; int ns = 0;
    FILE *fs = fopen(argv[1], "r"); if (!fs) { perror(argv[1]); return 1; }
    static char line[1 << 20];
    while (fgets(line, sizeof line, fs) && ns < 12000) {
        char *t1 = strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2 = strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        char *nl = strchr(t2+1,'\n'); if(nl)*nl=0;
        sid[ns] = strdup(line);
        State s; memset(&s,0,sizeof s);
        int n=0; const char *p=t1+1;
        while(*p){ while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w0[n++]=(int8_t)v; p=e; }
        s.l0=(int16_t)n; n=0; p=t2+1;
        while(*p){ while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w1[n++]=(int8_t)v; p=e; }
        s.l1=(int16_t)n; sinit[ns++]=s;
    }
    fclose(fs);

    FILE *fi = fopen(argv[2],"r"); if(!fi){perror(argv[2]);return 1;}
    FILE *fo = fopen(argv[3],"w"); if(!fo){perror(argv[3]);return 1;}

    Node *beam = malloc(sizeof(Node)*(size_t)W);
    Node *cand = malloc(sizeof(Node)*(size_t)W*14);
    Node *all = NULL; size_t allcap=0, alln=0;
    uint64_t *hk = calloc(1u<<23, 8); uint8_t *hu = calloc(1u<<23,1);
    size_t hmask = (1u<<23)-1;

    long tried=0, hits=0;
    while (fgets(line, sizeof line, fi)) {
        char *nl = strchr(line,'\n'); if(nl)*nl=0;
        if(!line[0]||line[0]=='#') continue;
        char *f[8]; int nf=0; char *p=line; f[nf++]=p;
        while(*p && nf<8){ if(*p=='\t'){*p=0; f[nf++]=p+1;} p++; }
        const char *id = (nf>=6)? f[2] : f[0];
        int target = (nf>=6)? atoi(f[5]) : (nf>=2? atoi(f[1]) : -1);
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],id)){si=i;break;}
        if(si<0) continue;
        tried++;
        int maxd = (target>0)? target : D;
        if (maxd > D) maxd = D;
        memset(hu,0,1u<<23);
        alln=0;
        int found=0; size_t foundidx=0;
        State s0 = sinit[si];
        if (is_goal(&s0)) { fprintf(fo,"%s\t0\t[]\t1\n",id); continue; }
        beam[0].s=s0; beam[0].par=-1; beam[0].mv=-1; beam[0].sc=sc(&s0,variant);
        int nb=1;
        { uint64_t h=hsh(&s0); size_t j=h&hmask; hu[j]=1; hk[j]=h; }
        for (int d=1; d<=maxd && !found; d++) {
            float thr = (nb==W)? beam[W-1].sc : 1e30f;
            int nc=0;
            for (int i=0;i<nb && !found;i++) {
                for (int m=0;m<14;m++) {
                    State t;
                    if(!apply(&beam[i].s,m,&t)) continue;
                    uint64_t h=hsh(&t); size_t j=h&hmask;
                    int dup=0;
                    while(hu[j]){ if(hk[j]==h){dup=1;break;} j=(j+1)&hmask; }
                    if(dup) continue;
                    hu[j]=1; hk[j]=h;
                    if(alln==allcap){ allcap = allcap? allcap*2 : (size_t)W*64;
                        Node *r = realloc(all, sizeof(Node)*allcap);
                        if(!r){fprintf(stderr,"oom nodes\n");exit(1);} all=r; }
                    all[alln].s=t; all[alln].par=beam[i].par; all[alln].mv=(int8_t)m;
                    all[alln].sc=sc(&t,variant);
                    size_t myidx=alln++;
                    if(is_goal(&t)){ found=1; foundidx=myidx; break; }
                    if (all[myidx].sc < thr && nc < W*14) cand[nc++] = all[myidx];
                }
            }
            if(found) break;
            if(!nc) break;
            /* merge kept candidates with the parent beam and take the best W */
            int tot = nc + nb;
            Node *pool = malloc(sizeof(Node)*(size_t)tot);
            memcpy(pool, beam, sizeof(Node)*(size_t)nb);
            memcpy(pool+nb, cand, sizeof(Node)*(size_t)nc);
            /* Sort 8-byte (score, index) pairs rather than the 272-byte nodes.
             * Comparing whole nodes is what made a wide beam crawl. */
            int keep = tot < W ? tot : W;
            Idx *ix = malloc(sizeof(Idx)*(size_t)tot);
            for (int i = 0; i < tot; i++) { ix[i].sc = pool[i].sc; ix[i].i = i; }
            qsort(ix, (size_t)tot, sizeof(Idx), cmpidx);
            Node *keepbuf = malloc(sizeof(Node)*(size_t)keep);
            for (int i = 0; i < keep; i++) keepbuf[i] = pool[ix[i].i];
            free(ix); free(pool);
            for (int i = 0; i < keep; i++) beam[i] = keepbuf[i];
            free(keepbuf);
            nb = keep;
        }
        if(found){
            hits++;
            int8_t rev[8192]; int nr=0; size_t cur=foundidx;
            while(all[cur].par>=0 && nr<8000){ rev[nr++]=all[cur].mv; cur=(size_t)all[cur].par; }
            fprintf(fo,"%s\t%d\t[",id,nr);
            for(int i=nr-1;i>=0;i--) fprintf(fo,"%s%d", i==nr-1?"":",", (int)rev[i]);
            fprintf(fo,"]\n");
        } else {
            fprintf(fo,"%s\t-1\tMISS\td%d\n",id,maxd);
        }
        fflush(fo);
    }
    fclose(fi); fclose(fo);
    fprintf(stderr,"widebeam: tried %ld hits %ld\n",tried,hits);
    return 0;
}
