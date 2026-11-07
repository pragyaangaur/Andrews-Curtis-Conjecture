/* Beam search that stops only at the exact target, with a length ceiling.
 *
 * The suffix-library beams stop on the first recorded state they reach, which
 * keeps them fast but produces long paths. To beat a known best length we need
 * the opposite: a beam that must reach (x, y) itself, run at a depth just under
 * the length we are trying to beat, with a wide frontier.
 *
 *   shortbeam SCORED IDLIST BEST OUT WIDTH MAXDEPTH SCOREVARIANT
 *
 * SCOREVARIANT 1 = total relator length only.
 *              4 = 4*total + abelianised length, the setting that measured best.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 256
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;
typedef struct { State s; int32_t parent; int8_t mv; } Node;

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

/* signed-permutation suffix table, copied from the verifier README */
static const int8_t SUF[8][5] = {{0,0,0,0,0},{1,0,0,0,0},{0,0,0,0,0},{0,1,0,0,0},
                                 {2,5,2,8,0},{3,4,3,10,0},{2,0,4,3,0},{0,2,5,2,8}};
static const int8_t SUFL[8] = {0,1,1,2,4,4,4,5};
static int suffix_for(const State *s, int8_t *out) {
    if (s->l0 != 1 || s->l1 != 1) return -1;
    int a = s->w0[0], b = s->w1[0];
    int aa = a < 0 ? -a : a, bb = b < 0 ? -b : b;
    if (aa == bb) return -1;
    int idx = (aa == 1) ? (a == 1 ? (b == 2 ? 0 : 1) : (b == 2 ? 2 : 3))
                        : (a == -2 ? (b == 1 ? 4 : 6) : (b == -1 ? 5 : 7));
    memcpy(out, SUF[idx], 5);
    return SUFL[idx];
}
static float score(const State *s, int variant) {
    int a1 = 0, a2 = 0, b1 = 0, b2 = 0;
    for (int i = 0; i < s->l0; i++) { int c = s->w0[i];
        if (c == 1) a1++; else if (c == -1) a1--; else if (c == 2) a2++; else a2--; }
    for (int i = 0; i < s->l1; i++) { int c = s->w1[i];
        if (c == 1) b1++; else if (c == -1) b1--; else if (c == 2) b2++; else b2--; }
    int tot = s->l0 + s->l1;
    int ab = abs(a1) + abs(a2) + abs(b1) + abs(b2);
    if (variant == 1) return (float)tot;
    return 4.0f * (float)tot + (float)ab;
}
static int cmpnode(const void *a, const void *b) {
    float x = ((const Node *)a)->s.l0 + ((const Node *)a)->s.l1;
    float y = ((const Node *)b)->s.l0 + ((const Node *)b)->s.l1;
    (void)x; (void)y;
    return 0;
}

/* hash set of visited states */
typedef struct { uint64_t *k; uint8_t *u; size_t cap, mask, cnt; } Seen;

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: %s SCORED IDLIST BEST OUT WIDTH MAXDEPTH VARIANT\n", argv[0]); return 2; }
    int W = atoi(argv[5]), D = atoi(argv[6]), variant = atoi(argv[7]);

    static char *sid[12000]; static State sinit[12000]; int ns = 0;
    FILE *fs = fopen(argv[1], "r"); if (!fs) { perror(argv[1]); return 1; }
    static char line[1 << 20];
    while (fgets(line, sizeof line, fs) && ns < 12000) {
        char *t1 = strchr(line, '\t'); if (!t1) continue; *t1 = 0;
        char *t2 = strchr(t1+1, '\t'); if (!t2) continue; *t2 = 0;
        char *nl = strchr(t2+1, '\n'); if (nl) *nl = 0;
        sid[ns] = strdup(line);
        State s; memset(&s, 0, sizeof s);
        int n = 0; const char *p = t1+1;
        while (*p) { while (*p == ' ' || *p == ',') p++; if (!*p) break;
            char *e; long v = strtol(p, &e, 10); if (e == p) break; s.w0[n++] = (int8_t)v; p = e; }
        s.l0 = (int16_t)n; n = 0; p = t2+1;
        while (*p) { while (*p == ' ' || *p == ',') p++; if (!*p) break;
            char *e; long v = strtol(p, &e, 10); if (e == p) break; s.w1[n++] = (int8_t)v; p = e; }
        s.l1 = (int16_t)n; sinit[ns++] = s;
    }
    fclose(fs);

    FILE *fi = fopen(argv[2], "r"); if (!fi) { perror(argv[2]); return 1; }
    FILE *fo = fopen(argv[4], "w"); if (!fo) { perror(argv[4]); return 1; }

    Node *beam = malloc(sizeof(Node) * (size_t)W);
    Node *cand = malloc(sizeof(Node) * (size_t)W * 14);
    Node *all = NULL; size_t allcap = 0, alln = 0;
    Seen seen; seen.cap = 1u << 22; while (seen.cap < (size_t)W * 64) seen.cap <<= 1;
    seen.mask = seen.cap - 1; seen.k = calloc(seen.cap, 8); seen.u = calloc(seen.cap, 1);

    long tried = 0, hit = 0;
    while (fgets(line, sizeof line, fi)) {
        char *nl = strchr(line, '\n'); if (nl) *nl = 0;
        if (!line[0] || line[0] == '#') continue;
        /* accept either a bare id or a worklist row: gap k id our best target */
        char idbuf[32]; int target = -1;
        { char *f[8]; int nf = 0; char *p = line; f[nf++] = p;
          while (*p && nf < 8) { if (*p == '\t') { *p = 0; f[nf++] = p+1; } p++; }
          if (nf >= 6) { snprintf(idbuf, sizeof idbuf, "%s", f[2]); target = atoi(f[5]); }
          else { snprintf(idbuf, sizeof idbuf, "%s", f[0]); if (nf >= 2) target = atoi(f[1]); } }
        int si = -1;
        for (int i = 0; i < ns; i++) if (!strcmp(sid[i], idbuf)) { si = i; break; }
        if (si < 0) continue;
        tried++;
        int maxd = D;
        if (target > 0 && target - 1 < maxd) maxd = target - 1;   /* we need strictly under target+1 */
        memset(seen.u, 0, seen.cap);
        alln = 0;
        int found = -1; size_t foundidx = 0;
        State s0 = sinit[si];
        if (is_goal(&s0)) { fprintf(fo, "%s\t0\t[]\t1\n", idbuf); continue; }
        beam[0].s = s0; beam[0].parent = -1; beam[0].mv = -1;
        int nb = 1;
        { size_t j = (size_t)hsh(&s0) & seen.mask;
          while (seen.u[j]) j = (j + 1) & seen.mask;
          seen.u[j] = 1; seen.k[j] = hsh(&s0); }
        for (int d = 1; d <= maxd && found < 0; d++) {
            int nc = 0;
            for (int i = 0; i < nb && found < 0; i++) {
                for (int m = 0; m < 14; m++) {
                    State t;
                    if (!apply(&beam[i].s, m, &t)) continue;
                    uint64_t h = hsh(&t);
                    size_t j = (size_t)h & seen.mask;
                    int dup = 0;
                    while (seen.u[j]) { if (seen.k[j] == h) { dup = 1; break; } j = (j+1) & seen.mask; }
                    if (dup) continue;
                    seen.u[j] = 1; seen.k[j] = h;
                    /* record the node */
                    if (alln == allcap) { allcap = allcap ? allcap * 2 : (size_t)W * 1024;
                        all = realloc(all, sizeof(Node) * allcap); }
                    all[alln].s = t;
                    all[alln].parent = beam[i].parent;   /* index into all */
                    all[alln].mv = (int8_t)m;
                    size_t myidx = alln++;
                    if (is_goal(&t)) { found = 0; foundidx = myidx; break; }
                    if (nc < W * 14) { cand[nc].s = t; cand[nc].parent = (int32_t)myidx; cand[nc].mv = 0; nc++; }
                }
            }
            if (found >= 0) break;
            if (!nc) break;
            /* select the W best by score */
            for (int i = 0; i < nc; i++) {
                int bi = i;
                float bs = score(&cand[i].s, variant);
                for (int j = i + 1; j < nc && j < i + 256; j++) {
                    float sj = score(&cand[j].s, variant);
                    if (sj < bs) { bs = sj; bi = j; }
                }
                if (bi != i) { Node tmp = cand[i]; cand[i] = cand[bi]; cand[bi] = tmp; }
            }
            int keep = nc < W ? nc : W;
            for (int i = 0; i < keep; i++) {
                beam[i].s = cand[i].s;
                beam[i].parent = cand[i].parent;   /* index into all */
                beam[i].mv = 0;
            }
            nb = keep;
            /* depth bookkeeping: parent chain length equals d */
        }
        if (found >= 0) {
            hit++;
            /* reconstruct from the global node array */
            int8_t rev[4096]; int nr = 0;
            size_t cur = foundidx;
            while (all[cur].parent >= 0 && nr < 4000) { rev[nr++] = all[cur].mv; cur = (size_t)all[cur].parent; }
            fprintf(fo, "%s\t%d\t[", idbuf, nr);
            for (int i = nr - 1; i >= 0; i--) fprintf(fo, "%s%d", i == nr-1 ? "" : ",", (int)rev[i]);
            fprintf(fo, "]\n");
        } else {
            fprintf(fo, "%s\tMISS\td%d\n", idbuf, maxd);
        }
        fflush(fo);
    }
    fclose(fi); fclose(fo);
    fprintf(stderr, "shortbeam: tried %ld, hits %ld\n", tried, hit);
    return 0;
}
