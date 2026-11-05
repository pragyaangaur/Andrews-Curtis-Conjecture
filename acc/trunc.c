/* Truncate a path at its best state relative to the depth-D ball.
 *
 * A recorded path visits states S_0 .. S_L with S_L the target. If some S_i has
 * exact ball distance d to the target, then moves 0..i-1 followed by the ball's
 * own shortest suffix is a path of length i + d. So the path can be replaced by
 * its best such truncation. Window repair never finds these, because the suffix
 * is not recorded inside the path, and the splice never finds them either,
 * because the splice walks recorded edges only.
 *
 *   trunc BALL SCORED BEST OUT
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 128
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;
typedef struct { uint64_t fp; int32_t par; int8_t mv; int16_t dep; } Rec;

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
static const int8_t INV_MOVE[14] = {0,1,3,2,5,4,7,6,9,8,11,10,13,12};

static Rec *recs; static int32_t nrec; static int bdepth;
static uint64_t *hk; static int32_t *hv; static size_t hmask;

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s BALL SCORED BEST OUT\n", argv[0]); return 2; }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror(argv[1]); return 1; }
    if (fread(&bdepth, sizeof(int), 1, f) != 1) return 1;
    if (fread(&nrec, sizeof(int32_t), 1, f) != 1) return 1;
    int32_t *ls = malloc(sizeof(int32_t) * ((size_t)bdepth + 2));
    if (fread(ls, sizeof(int32_t), (size_t)bdepth + 2, f) != (size_t)bdepth + 2) return 1;
    recs = malloc((size_t)nrec * sizeof(Rec));
    for (int32_t i = 0; i < nrec; i++) {
        if (fread(&recs[i].fp, 8, 1, f) != 1) return 1;
        if (fread(&recs[i].par, 4, 1, f) != 1) return 1;
        if (fread(&recs[i].mv, 1, 1, f) != 1) return 1;
        if (fread(&recs[i].dep, 2, 1, f) != 1) return 1;
    }
    fclose(f);
    size_t cap = 1 << 12; while (cap < (size_t)nrec * 2) cap <<= 1;
    hk = calloc(cap, 8); hv = malloc(cap * 4); hmask = cap - 1;
    for (int32_t i = 0; i < nrec; i++) {
        size_t j = (size_t)recs[i].fp & hmask;
        while (hv[j]) j = (j + 1) & hmask;
        hv[j] = i + 1; hk[j] = recs[i].fp;
    }
    fprintf(stderr, "ball depth %d, %d states\n", bdepth, nrec);

    /* scored initial presentations */
    static char *sid[12000]; static State sinit[12000]; int ns = 0;
    FILE *fs = fopen(argv[2], "r");
    if (!fs) { perror(argv[2]); return 1; }
    static char line[1 << 20];
    while (fgets(line, sizeof line, fs) && ns < 12000) {
        char *t1 = strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2 = strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        sid[ns] = strdup(line);
        State s; memset(&s,0,sizeof s);
        int n=0; const char *p=t1+1;
        while(*p&&*p!='\t'&&*p!='\n'){ while(*p==' '||*p==',')p++; if(*p=='\t'||*p=='\n'||!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w0[n++]=(int8_t)v; p=e;}
        s.l0=(int16_t)n; n=0; p=t2+1;
        while(*p&&*p!='\t'&&*p!='\n'){ while(*p==' '||*p==',')p++; if(*p=='\t'||*p=='\n'||!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w1[n++]=(int8_t)v; p=e;}
        s.l1=(int16_t)n; sinit[ns++]=s;
    }
    fclose(fs);

    FILE *fb = fopen(argv[3], "r");
    if (!fb) { perror(argv[3]); return 1; }
    FILE *fo = fopen(argv[4], "w");
    if (!fo) { perror(argv[4]); return 1; }
    long improved = 0, saved = 0, seen = 0;
    while (fgets(line, sizeof line, fb)) {
        if (!strncmp(line, "id\t", 3)) continue;
        char *t1=strchr(line,'\t'); if(!t1) continue; *t1=0;
        char *t2=strchr(t1+1,'\t'); if(!t2) continue; *t2=0;
        char *t3=strchr(t2+1,'\t'); if(!t3) continue; *t3=0;
        char *t4=strchr(t3+1,'\t'); if(!t4) continue; *t4=0;
        char *mv=strchr(t4+1,'['); if(!mv) continue;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],line)){si=i;break;}
        if(si<0) continue;
        seen++;
        int L = atoi(t2+1);
        State s = sinit[si];
        int best = 1 << 30; int32_t bestnode = -1; int besti = 0;
        /* consider the start itself */
        for (int i = 0; ; i++) {
            uint64_t h = hsh(&s);
            size_t j = (size_t)h & hmask;
            while (hv[j]) { if (hk[j] == h) break; j = (j+1) & hmask; }
            if (hv[j]) {
                int32_t r = hv[j] - 1;
                int d = recs[r].dep;
                if (i + d < best) { best = i + d; bestnode = r; besti = i; }
            }
            if (!*mv || *mv == ']') break;
            /* next move */
            const char *q = mv + 1;
            while (*q == ',' || *q == ' ') q++;
            if (*q == ']' || !*q) break;
            char *e; long m = strtol(q, &e, 10);
            if (e == q) break;
            if (m < 0 || m > 13) break;
            apply(&s, (int)m);
            mv = e - 1;
        }
        if (bestnode >= 0 && best < L) {
            /* replay the prefix and append the ball suffix */
            State v = sinit[si];
            const char *q = strchr(t4+1, '[') + 1;
            fprintf(fo, "%s\t%d\t0\t[", line, best);
            int first = 1;
            for (int i = 0; i < besti; i++) {
                while (*q == ',' || *q == ' ') q++;
                char *e; long m = strtol(q, &e, 10);
                apply(&v, (int)m);
                fprintf(fo, "%s%d", first ? "" : ",", (int)m);
                first = 0;
                q = e;
            }
            /* walk up from bestnode to the target, emitting undoing moves */
            int8_t tail[4096]; int nt = 0;
            int32_t r = bestnode;
            while (r > 0) { tail[nt++] = INV_MOVE[(int)recs[r].mv]; r = recs[r].par; }
            for (int i = 0; i < nt; i++) {
                apply(&v, tail[i]);
                fprintf(fo, "%s%d", first ? "" : ",", (int)tail[i]);
                first = 0;
            }
            fprintf(fo, "]\t-\n");
            improved++; saved += L - best;
        } else {
            fprintf(fo, "%s\t%s\t%s\t%s\t-\n", line, t2+1, t3+1, t4+1);
        }
    }
    fclose(fb); fclose(fo);
    fprintf(stderr, "trunc: %ld paths scanned, %ld improved, %ld moves saved\n", seen, improved, saved);
    return 0;
}
