/* Best-first search for ac-r2-v1, written for direction C.
 *
 * Two regimes, selected by argv[1]:
 *
 *   exact  unit cost over the 14 ac-r2-v1 moves, dedup on the exact ordered
 *          pair (r0, r1), priority wg*g + wl*(|r0|+|r1|).  Direction C as
 *          written.
 *
 *   canon  canonical dedup: each relator is kept as its cyclically reduced
 *          minimal rotation, so every conjugate of a relator shares one node.
 *          Six effective moves are expanded and the real ac-r2-v1 moves that
 *          re-canonicalise are recorded inside the edge, so g is a true move
 *          count.  This is the canonical-dedup variant of the same best-first.
 *
 * Both arms use a binary heap and both reopen a state when a cheaper route to
 * it appears, which a fixed-width beam cannot do.  Node cap and CPU cap are
 * command line arguments.
 *
 * usage: pq MODE INFILE OUTFILE CAP TIMECAP WG WL NOISE SEED
 * input  lines: id<TAB>r0<TAB>r1      r0,r1 are comma separated integers
 * output lines: id<TAB>len<TAB>work<TAB>[moves]<TAB>P|-<TAB>exp/generated/bestL/seconds
 *            or: id<TAB>-1<TAB>-1<TAB>-<TAB>exp/generated/bestL/seconds
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>

#define MAXL 64
#define NBUF (8 * MAXL)

typedef struct { uint8_t l0, l1; int8_t w0[MAXL], w1[MAXL]; } St;

static const int8_t SUF[8][6] = {
    {-1, 0, 0, 0, 0, 0},
    {1, -1, 0, 0, 0, 0},
    {0, -1, 0, 0, 0, 0},
    {0, 1, -1, 0, 0, 0},
    {2, 5, 2, 8, -1, 0},
    {3, 4, 3, 10, -1, 0},
    {2, 0, 4, 3, -1, 0},
    {0, 2, 5, 2, 8, -1}
};
static const int8_t SUFL[8] = {0, 1, 1, 2, 4, 4, 4, 5};

static int goal_index(const St *s) {
    if (s->l0 != 1 || s->l1 != 1) return -1;
    int a = s->w0[0], b = s->w1[0];
    if (a == 1 && b == 2) return 0;
    if (a == 1 && b == -2) return 1;
    if (a == -1 && b == 2) return 2;
    if (a == -1 && b == -2) return 3;
    if (a == -2 && b == 1) return 4;
    if (a == 2 && b == -1) return 5;
    if (a == -2 && b == -1) return 6;
    if (a == 2 && b == 1) return 7;
    return -1;
}

static int fred(int8_t *w, int n) {
    int t = 0;
    for (int i = 0; i < n; i++) {
        int c = w[i];
        if (t > 0 && w[t - 1] == -c) t--;
        else w[t++] = (int8_t)c;
    }
    return t;
}

static inline int8_t conj_move(int rel, int letter) {
    int k = (letter == 1) ? 0 : (letter == -1) ? 1 : (letter == 2) ? 2 : 3;
    return (int8_t)((rel ? 10 : 6) + k);
}

/* canonical form of one relator: cyclically reduced, least rotation.
 * out[] gets the word, the return value is its length, *cost the number of
 * real single-letter conjugations needed, and mv[]/nmv receive those ids. */
static int canon_word(const int8_t *w, int n, int8_t *out, int *cost,
                      int8_t *mv, int *nmv, int rel) {
    int8_t b[NBUF];
    memcpy(b, w, (size_t)n);
    n = fred(b, n);
    int i = 0, j = n;
    while (i < j && b[i] == -b[j - 1]) { i++; j--; }
    /* conj by p^-1 for p the cancelling prefix: conj by a then b is conj by b a,
     * so the letters run from -p[0] upwards. */
    if (mv) for (int t = 0; t < i; t++) mv[(*nmv)++] = conj_move(rel, -b[t]);
    int m = j - i;
    if (m == 0) { *cost = i; return 0; }
    const int8_t *c = b + i;
    int best = 0;
    for (int k = 1; k < m; k++) {
        int cmp = 0;
        for (int t = 0; t < m; t++) {
            int x = c[(k + t) % m], y = c[(best + t) % m];
            if (x != y) { cmp = (x < y) ? -1 : 1; break; }
        }
        if (cmp < 0) best = k;
    }
    /* rotate left by best, reaching the same word either by conjugating by
     * (c[:best])^-1 at cost best or by c[best:] at cost m-best; the letter
     * order is forced by conj by a then b being conj by b a. */
    int k = (best <= m - best) ? best : (m - best);
    int rot;
    rot = k;
    if (mv) {
        if (best <= m - best) {
            for (int t = 0; t < best; t++) mv[(*nmv)++] = conj_move(rel, -c[t]);
        } else {
            for (int t = m - 1; t >= best; t--) mv[(*nmv)++] = conj_move(rel, c[t]);
        }
    }
    for (int t = 0; t < m; t++) out[t] = c[(best + t) % m];
    *cost = i + rot;
    return m;
}

static int apply14(const St *s, int m, St *o) {
    int8_t b[NBUF];
    int n = 0;
    if (m <= 1) {
        const int8_t *src = m ? s->w1 : s->w0;
        int L = m ? s->l1 : s->l0;
        for (int i = 0; i < L; i++) b[i] = (int8_t)(-src[L - 1 - i]);
        *o = *s;
        if (m) memcpy(o->w1, b, (size_t)L); else memcpy(o->w0, b, (size_t)L);
        return 1;
    }
    if (m <= 5) {
        int t0 = (m <= 3);
        const int8_t *x = t0 ? s->w0 : s->w1;
        int lx = t0 ? s->l0 : s->l1;
        const int8_t *y = t0 ? s->w1 : s->w0;
        int ly = t0 ? s->l1 : s->l0;
        int neg = (m == 3 || m == 5);
        if (lx + ly > MAXL) return 0;
        memcpy(b, x, (size_t)lx);
        if (!neg) memcpy(b + lx, y, (size_t)ly);
        else for (int i = 0; i < ly; i++) b[lx + i] = (int8_t)(-y[ly - 1 - i]);
        n = fred(b, lx + ly);
        if (n > MAXL) return 0;
        *o = *s;
        if (t0) { memcpy(o->w0, b, (size_t)n); o->l0 = (uint8_t)n; }
        else { memcpy(o->w1, b, (size_t)n); o->l1 = (uint8_t)n; }
        return 1;
    }
    int g = (m == 6 || m == 10) ? 1 : (m == 7 || m == 11) ? -1 : (m == 8 || m == 12) ? 2 : -2;
    int t0 = (m < 10);
    const int8_t *x = t0 ? s->w0 : s->w1;
    int lx = t0 ? s->l0 : s->l1;
    if (lx + 2 > MAXL) return 0;
    b[0] = (int8_t)g;
    memcpy(b + 1, x, (size_t)lx);
    b[1 + lx] = (int8_t)(-g);
    n = fred(b, lx + 2);
    *o = *s;
    if (t0) { memcpy(o->w0, b, (size_t)n); o->l0 = (uint8_t)n; }
    else { memcpy(o->w1, b, (size_t)n); o->l1 = (uint8_t)n; }
    return 1;
}

static inline uint64_t hashstate(const St *s) {
    uint64_t h = 1469598103934665603ULL;
    h = (h ^ (uint64_t)s->l0) * 1099511628211ULL;
    h = (h ^ (uint64_t)s->l1) * 1099511628211ULL;
    for (int i = 0; i < s->l0; i++) h = (h ^ (uint64_t)(uint8_t)(s->w0[i] + 3)) * 1099511628211ULL;
    for (int i = 0; i < s->l1; i++) h = (h ^ (uint64_t)(uint8_t)(s->w1[i] + 3)) * 1099511628211ULL;
    return h;
}

/* ---------------------------- hash table -------------------------------- */
typedef struct { uint64_t *fp; int32_t *val, *best; size_t cap, mask, count; } Map;
static void map_init(Map *m, size_t cap) {
    m->fp = calloc(cap, sizeof(uint64_t));
    m->val = malloc(cap * sizeof(int32_t));
    m->best = malloc(cap * sizeof(int32_t));
    if (!m->fp || !m->val || !m->best) { fprintf(stderr, "oom map\n"); exit(1); }
    for (size_t i = 0; i < cap; i++) { m->val[i] = -1; m->best[i] = 1 << 29; }
    m->cap = cap; m->mask = cap - 1; m->count = 0;
}
static void map_free(Map *m) { free(m->fp); free(m->val); free(m->best); }
static void map_grow(Map *m);
static int32_t map_find(const Map *m, uint64_t k, int32_t *bg) {
    size_t i = (size_t)k & m->mask;
    while (m->val[i] >= 0) {
        if (m->fp[i] == k) { if (bg) *bg = m->best[i]; return m->val[i]; }
        i = (i + 1) & m->mask;
    }
    if (bg) *bg = 1 << 29;
    return -1;
}
static void map_put(Map *m, uint64_t k, int32_t v, int32_t g) {
    size_t i = (size_t)k & m->mask;
    while (m->val[i] >= 0) {
        if (m->fp[i] == k) { m->val[i] = v; m->best[i] = g; return; }
        i = (i + 1) & m->mask;
    }
    m->fp[i] = k; m->val[i] = v; m->best[i] = g; m->count++;
    if (m->count * 10 > m->cap * 7) map_grow(m);
}
static void map_grow(Map *m) {
    size_t oc = m->cap;
    uint64_t *ofp = m->fp; int32_t *ov = m->val, *ob = m->best;
    map_init(m, oc * 2);
    for (size_t i = 0; i < oc; i++) if (ov[i] >= 0) map_put(m, ofp[i], ov[i], ob[i]);
    free(ofp); free(ov); free(ob);
}

/* ------------------------------ heap ------------------------------------ */
typedef struct { double key; int32_t node; } HE;
static HE *hp = NULL; static int32_t hn = 0, hcap = 0;
static void hpush(double key, int32_t node) {
    if (hn == hcap) {
        hcap = hcap ? hcap * 2 : (1 << 16);
        hp = realloc(hp, (size_t)hcap * sizeof(HE));
        if (!hp) { fprintf(stderr, "oom heap\n"); exit(1); }
    }
    int32_t i = hn++;
    hp[i].key = key; hp[i].node = node;
    while (i > 0) {
        int32_t p = (i - 1) / 2;
        if (hp[p].key <= hp[i].key) break;
        HE t = hp[p]; hp[p] = hp[i]; hp[i] = t; i = p;
    }
}
static HE hpop(void) {
    HE top = hp[0];
    hp[0] = hp[--hn];
    int32_t i = 0;
    for (;;) {
        int32_t l = 2 * i + 1, r = l + 1, s = i;
        if (l < hn && hp[l].key < hp[s].key) s = l;
        if (r < hn && hp[r].key < hp[s].key) s = r;
        if (s == i) break;
        HE t = hp[s]; hp[s] = hp[i]; hp[i] = t; i = s;
    }
    return top;
}

/* ------------------------------ nodes ----------------------------------- */
static St *nodes = NULL; static int32_t *npar = NULL; static int32_t *ng = NULL;
static int16_t *nedge = NULL; static int32_t nn = 0, ncap = 0;
static void node_push(const St *s, int32_t par, int16_t edge, int32_t g, int32_t *out) {
    if (nn == ncap) {
        ncap = ncap ? ncap * 2 : (1 << 16);
        nodes = realloc(nodes, (size_t)ncap * sizeof(St));
        npar = realloc(npar, (size_t)ncap * sizeof(int32_t));
        ng = realloc(ng, (size_t)ncap * sizeof(int32_t));
        nedge = realloc(nedge, (size_t)ncap * sizeof(int16_t));
        if (!nodes || !npar || !ng || !nedge) { fprintf(stderr, "oom nodes\n"); exit(1); }
    }
    nodes[nn] = *s; npar[nn] = par; ng[nn] = g; nedge[nn] = edge;
    *out = nn++;
}

/* ------------------------- instance i/o --------------------------------- */
typedef struct { char id[32]; St st; } Inst;
static int parse_word(const char *p, int8_t *w) {
    int n = 0;
    while (*p) {
        while (*p == ' ' || *p == ',') p++;
        if (*p == '\n' || *p == '\r' || *p == 0) break;
        char *e; long v = strtol(p, &e, 10);
        if (e == p) break;
        if (n >= MAXL) return -1;
        w[n++] = (int8_t)v;
        p = e;
    }
    return n;
}
static int read_insts(const char *path, Inst **out) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    char line[8192];
    int cap = 1024, n = 0;
    Inst *arr = malloc((size_t)cap * sizeof(Inst));
    while (fgets(line, sizeof line, f)) {
        char *t1 = strchr(line, '\t'); if (!t1) continue; *t1 = 0;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue; *t2 = 0;
        char *nl = strchr(t2 + 1, '\n'); if (nl) *nl = 0;
        if (n == cap) { cap *= 2; arr = realloc(arr, (size_t)cap * sizeof(Inst)); }
        memset(&arr[n], 0, sizeof(Inst));
        snprintf(arr[n].id, sizeof arr[n].id, "%s", line);
        int a = parse_word(t1 + 1, arr[n].st.w0);
        int b = parse_word(t2 + 1, arr[n].st.w1);
        if (a < 0 || b < 0) { fprintf(stderr, "bad line %s\n", line); continue; }
        arr[n].st.l0 = (uint8_t)a; arr[n].st.l1 = (uint8_t)b;
        n++;
    }
    fclose(f);
    *out = arr;
    return n;
}

/* ------------------------------ expansion ------------------------------- */
/* canon child order: 0 inv r0, 1 inv r1, then 2+2*r+sg for the multiplications
 * with move id r ? (sg ? 5 : 4) : (sg ? 3 : 2) */
static int expand(const St *s, int canonmode, St *out, int8_t *edge, int *cost) {
    int n = 0;
    if (!canonmode) {
        for (int m = 0; m < 14; m++) {
            St t;
            if (!apply14(s, m, &t)) continue;
            out[n] = t; edge[n] = (int8_t)m; cost[n] = 1; n++;
        }
        return n;
    }
    int8_t cw[2 * MAXL]; int cst = 0, nm = 0; int8_t mv2[4 * MAXL];
    for (int r = 0; r < 2; r++) {
        const int8_t *src = r ? s->w1 : s->w0;
        int L = r ? s->l1 : s->l0;
        int8_t b[NBUF];
        for (int i = 0; i < L; i++) b[i] = (int8_t)(-src[L - 1 - i]);
        cst = 0; nm = 0;
        int m = canon_word(b, L, cw, &cst, mv2, &nm, r);
        St t = *s;
        if (r) { t.l1 = (uint8_t)m; memcpy(t.w1, cw, (size_t)m); }
        else { t.l0 = (uint8_t)m; memcpy(t.w0, cw, (size_t)m); }
        out[n] = t; edge[n] = (int8_t)r; cost[n] = 1 + cst; n++;
    }
    for (int r = 0; r < 2; r++) for (int sg = 0; sg < 2; sg++) {
        const int8_t *x = r ? s->w1 : s->w0; int lx = r ? s->l1 : s->l0;
        const int8_t *y = r ? s->w0 : s->w1; int ly = r ? s->l0 : s->l1;
        int8_t b[NBUF];
        memcpy(b, x, (size_t)lx);
        if (!sg) memcpy(b + lx, y, (size_t)ly);
        else for (int i = 0; i < ly; i++) b[lx + i] = (int8_t)(-y[ly - 1 - i]);
        int fl = fred(b, lx + ly);
        cst = 0; nm = 0;
        int m = canon_word(b, fl, cw, &cst, mv2, &nm, r);
        if (m > MAXL) continue;
        St t = *s;
        if (r) { t.l1 = (uint8_t)m; memcpy(t.w1, cw, (size_t)m); }
        else { t.l0 = (uint8_t)m; memcpy(t.w0, cw, (size_t)m); }
        out[n] = t; edge[n] = (int8_t)(2 + 2 * r + sg); cost[n] = 1 + cst; n++;
    }
    return n;
}

/* concrete move list of one canon edge, given the canonical parent state */
static int canon_edge_moves(const St *s, int which, int8_t *out) {
    int n = 0;
    int8_t cw[2 * MAXL]; int cst = 0, nm = 0; int8_t mv2[4 * MAXL];
    if (which < 2) {
        const int8_t *src = which ? s->w1 : s->w0;
        int L = which ? s->l1 : s->l0;
        int8_t b[NBUF];
        for (int i = 0; i < L; i++) b[i] = (int8_t)(-src[L - 1 - i]);
        out[n++] = (int8_t)(which ? 1 : 0);
        canon_word(b, L, cw, &cst, mv2, &nm, which);
        for (int i = 0; i < nm; i++) out[n++] = mv2[i];
        return n;
    }
    int r = (which - 2) / 2, sg = (which - 2) % 2;
    const int8_t *x = r ? s->w1 : s->w0; int lx = r ? s->l1 : s->l0;
    const int8_t *y = r ? s->w0 : s->w1; int ly = r ? s->l0 : s->l1;
    int8_t b[NBUF];
    memcpy(b, x, (size_t)lx);
    if (!sg) memcpy(b + lx, y, (size_t)ly);
    else for (int i = 0; i < ly; i++) b[lx + i] = (int8_t)(-y[ly - 1 - i]);
    int fl = fred(b, lx + ly);
    out[n++] = (int8_t)(r ? (sg ? 5 : 4) : (sg ? 3 : 2));
    canon_word(b, fl, cw, &cst, mv2, &nm, r);
    for (int i = 0; i < nm; i++) out[n++] = mv2[i];
    return n;
}

/* ------------------------------ driver ---------------------------------- */
static double g_noise = 0.0;
static uint64_t g_rng = 88172645463325252ULL;
static inline uint64_t xr(void) { uint64_t x = g_rng; x ^= x << 13; x ^= x >> 7; x ^= x << 17; g_rng = x; return x; }

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "cword")) {
        /* debug: cword REL w   -> canonical word and the moves the code emits,
         * then the state after applying them, to check canon_word on its own */
        char line[4096];
        while (fgets(line, sizeof line, stdin)) {
            char *t = strchr(line, '\t');
            if (!t) continue;
            *t = 0;
            int rel = atoi(line);
            int8_t w[MAXL]; int n = parse_word(t + 1, w);
            int8_t cw[2 * MAXL]; int cst = 0, nm = 0; int8_t mv[4 * MAXL];
            int m = canon_word(w, n, cw, &cst, mv, &nm, rel);
            St s; memset(&s, 0, sizeof s);
            s.l0 = (uint8_t)n; memcpy(s.w0, w, (size_t)n);
            s.l1 = (uint8_t)m; memcpy(s.w1, cw, (size_t)m);
            St a = s;
            for (int i = 0; i < nm; i++) apply14(&a, mv[i], &a);
            printf("in=%d canon=%d cost=%d nmv=%d moves=[", n, m, cst, nm); fflush(stdout);
            for (int i = 0; i < nm; i++) printf("%s%d", i ? "," : "", (int)mv[i]);
            printf("] got=%d:", a.l0);
            for (int i = 0; i < a.l0; i++) printf("%s%d", i ? "," : "", (int)a.w0[i]);
            printf("\n");
        }
        return 0;
    }
    if (argc < 10) {
        fprintf(stderr, "usage: %s MODE(exact|canon) INFILE OUTFILE CAP TIMECAP WG WL NOISE SEED\n", argv[0]);
        return 2;
    }
    int canonmode = !strcmp(argv[1], "canon");
    const char *infile = argv[2], *outfile = argv[3];
    long CAP = atol(argv[4]);
    double TIMECAP = atof(argv[5]);
    double wg = atof(argv[6]), wl = atof(argv[7]);
    g_noise = atof(argv[8]);
    g_rng = (uint64_t)strtoull(argv[9], NULL, 10) * 2862933555777941757ULL + 3037000493ULL;
    if (!g_rng) g_rng = 88172645463325252ULL;

    Inst *insts; int ninst = read_insts(infile, &insts);
    FILE *out = fopen(outfile, "w");
    if (!out) { perror(outfile); return 1; }

    Map map;
    St ch[14]; int8_t edge[14]; int cost[14];
    int8_t *path = malloc(200000);
    int8_t *ebuf = malloc(8192);

    for (int ii = 0; ii < ninst; ii++) {
        St start = insts[ii].st;
        int8_t initmv[8 * MAXL]; int ninit = 0;
        int initcost = 0;
        if (canonmode) {
            int8_t cw[2 * MAXL]; int cst = 0, nm;
            nm = 0; cst = 0;
            int m = canon_word(start.w0, start.l0, cw, &cst, initmv, &nm, 0);
            start.l0 = (uint8_t)m; memcpy(start.w0, cw, (size_t)m);
            initcost += cst; ninit = nm;
            nm = 0; cst = 0;
            m = canon_word(start.w1, start.l1, cw, &cst, initmv + ninit, &nm, 1);
            start.l1 = (uint8_t)m; memcpy(start.w1, cw, (size_t)m);
            initcost += cst; ninit += nm;
        }
        nn = 0; hn = 0;
        map_init(&map, 1 << 16);
        int bestL = start.l0 + start.l1;
        long expanded = 0, generated = 0;
        clock_t t0 = clock();
        int found = 0;
        int32_t root; node_push(&start, -1, -1, initcost, &root);
        map_put(&map, hashstate(&start), root, initcost);
        hpush(wg * initcost + wl * bestL, root);
        int32_t goalnode = root;
        if (goal_index(&start) >= 0) found = 1;
        while (!found && hn > 0) {
            HE e = hpop();
            int32_t idx = e.node;
            St s = nodes[idx];
            expanded++;
            if ((expanded & 1023) == 0) {
                double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
                if (el > TIMECAP) break;
            }
            if (generated > CAP) break;
            int nk = expand(&s, canonmode, ch, edge, cost);
            for (int k = 0; k < nk; k++) {
                St t = ch[k];
                int g2 = ng[idx] + cost[k];
                uint64_t fp = hashstate(&t);
                int32_t bg; int32_t old = map_find(&map, fp, &bg);
                if (old >= 0 && bg <= g2) continue;
                int32_t nn2;
                node_push(&t, idx, edge[k], g2, &nn2);
                map_put(&map, fp, nn2, g2);
                int L = t.l0 + t.l1;
                if (L < bestL) bestL = L;
                generated++;
                if (goal_index(&t) >= 0) { found = 1; goalnode = nn2; break; }
                hpush(wg * g2 + wl * L + (g_noise > 0 ? g_noise * (double)(xr() & 255) / 256.0 : 0.0), nn2);
            }
            if (nn > 4000000) break;
        }
        if (found) {
            static int16_t ei[16384];
            int np = 0;
            int32_t cur = goalnode;
            while (cur > 0 && np < 16384) { ei[np++] = nedge[cur]; cur = npar[cur]; }
            int nm = 0;
            for (int i = 0; i < ninit; i++) path[nm++] = initmv[i];
            St st = start;
            for (int i = np - 1; i >= 0; i--) {
                if (canonmode) {
                    int en = canon_edge_moves(&st, ei[i], ebuf);
                    for (int j = 0; j < en; j++) { path[nm++] = ebuf[j]; apply14(&st, ebuf[j], &st); }
                } else {
                    path[nm++] = (int8_t)ei[i];
                    apply14(&st, ei[i], &st);
                }
            }
            int gi = goal_index(&st);
            if (gi < 0) {
                fprintf(stderr, "SELFCHECK-END %s\n", insts[ii].id);
                fprintf(out, "%s\t-1\t-1\t-\t%ld/%ld/%d/%.2f\n", insts[ii].id, expanded, generated, bestL,
                        (double)(clock() - t0) / CLOCKS_PER_SEC);
                fflush(out);
                map_free(&map);
                continue;
            }
            for (int j = 0; j < SUFL[gi]; j++) path[nm++] = SUF[gi][j];
            St v = insts[ii].st;
            int work = v.l0 + v.l1, bad = 0;
            for (int j = 0; j < nm; j++) {
                if (!apply14(&v, path[j], &v)) { bad = 1; break; }
                work += v.l0 + v.l1;
                if (work > 5000000) { bad = 1; break; }
            }
            if (bad || goal_index(&v) != 0) {
                fprintf(stderr, "SELFCHECK %s bad=%d final=%d,%d\n", insts[ii].id, bad, v.l0, v.l1);
                fprintf(out, "%s\t-1\t-1\t-\t%ld/%ld/%d/%.2f\n", insts[ii].id, expanded, generated, bestL,
                        (double)(clock() - t0) / CLOCKS_PER_SEC);
                fflush(out);
                map_free(&map);
                continue;
            }
            fprintf(out, "%s\t%d\t%d\t[", insts[ii].id, nm, work);
            for (int j = 0; j < nm; j++) fprintf(out, "%s%d", j ? "," : "", (int)path[j]);
            fprintf(out, "]\t-\t%ld/%ld/%d/%.2f\n", expanded, generated, bestL,
                    (double)(clock() - t0) / CLOCKS_PER_SEC);
        } else {
            fprintf(out, "%s\t-1\t-1\t-\t%ld/%ld/%d/%.2f\n", insts[ii].id, expanded, generated, bestL,
                    (double)(clock() - t0) / CLOCKS_PER_SEC);
        }
        fflush(out);
        map_free(&map);
    }
    fclose(out);
    return 0;
}
