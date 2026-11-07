/* Independent path shortening for the ac-r2-v1 move set.
 *
 * Written from upstream/competition/tools/verifier/README.md only; no code
 * from acc/ is used.  For every window of w consecutive moves of a path,
 * find the shortest route between the two window endpoints by two bounded
 * BFS balls (forward from the left endpoint, backward from the right one)
 * and splice it in when it is strictly shorter.  The endpoints of the whole
 * path are never changed.
 *
 * Usage: ./shorten W MAXPASS < instances > out
 * Input  line: cid \t r0 \t r1 \t path     (comma separated signed ints,
 *                                            a relator / the path may be empty)
 * Output line: cid \t before \t after \t path
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NMOVE 14
#define MAXL 96

static const int INV[14] = {0,1,3,2,5,4,7,6,9,8,11,10,13,12};

typedef struct { int n0, n1; signed char w0[MAXL]; signed char w1[MAXL]; } St;

static void wr_inv(const signed char *a, int n, signed char *o, int *on) {
    for (int i = 0; i < n; i++) o[i] = (signed char)(-a[n-1-i]);
    *on = n;
}
static void wr_mul(const signed char *a, int na, const signed char *b, int nb,
                   signed char *o, int *on) {
    int i = na, j = 0;
    while (i > 0 && j < nb && a[i-1] == (signed char)(-b[j])) { i--; j++; }
    int k = 0;
    for (int t = 0; t < i; t++) o[k++] = a[t];
    for (int t = j; t < nb; t++) o[k++] = b[t];
    *on = k;
}
static void wr_comul(const signed char *a, int na, const signed char *b, int nb,
                     signed char *o, int *on) {
    int i = na, j = nb - 1;
    while (i > 0 && j >= 0 && a[i-1] == b[j]) { i--; j--; }
    int k = 0;
    for (int t = 0; t < i; t++) o[k++] = a[t];
    for (int t = j; t >= 0; t--) o[k++] = (signed char)(-b[t]);
    *on = k;
}
static void wr_conj(const signed char *a, int na, int g, signed char *o, int *on) {
    int k = 0;
    o[k++] = (signed char)g;
    for (int i = 0; i < na; i++) {
        if (k > 0 && o[k-1] == (signed char)(-a[i])) k--; else o[k++] = a[i];
    }
    signed char gg = (signed char)(-g);
    if (k > 0 && o[k-1] == (signed char)(-gg)) k--; else o[k++] = gg;
    *on = k;
}

static void apply(const St *s, int m, St *o) {
    o->n0 = s->n0; o->n1 = s->n1;
    memcpy(o->w0, s->w0, s->n0); memcpy(o->w1, s->w1, s->n1);
    switch (m) {
    case 0: wr_inv(s->w0, s->n0, o->w0, &o->n0); break;
    case 1: wr_inv(s->w1, s->n1, o->w1, &o->n1); break;
    case 2: wr_mul(s->w0, s->n0, s->w1, s->n1, o->w0, &o->n0); break;
    case 3: wr_comul(s->w0, s->n0, s->w1, s->n1, o->w0, &o->n0); break;
    case 4: wr_mul(s->w1, s->n1, s->w0, s->n0, o->w1, &o->n1); break;
    case 5: wr_comul(s->w1, s->n1, s->w0, s->n0, o->w1, &o->n1); break;
    case 6: wr_conj(s->w0, s->n0, 1, o->w0, &o->n0); break;
    case 7: wr_conj(s->w0, s->n0, -1, o->w0, &o->n0); break;
    case 8: wr_conj(s->w0, s->n0, 2, o->w0, &o->n0); break;
    case 9: wr_conj(s->w0, s->n0, -2, o->w0, &o->n0); break;
    case 10: wr_conj(s->w1, s->n1, 1, o->w1, &o->n1); break;
    case 11: wr_conj(s->w1, s->n1, -1, o->w1, &o->n1); break;
    case 12: wr_conj(s->w1, s->n1, 2, o->w1, &o->n1); break;
    default: wr_conj(s->w1, s->n1, -2, o->w1, &o->n1); break;
    }
}

/* ---------------- hash table ---------------- */
#define TABBITS 20
#define TABSIZE (1u << TABBITS)
static int32_t *tab;
static int32_t *used; static int nused;
#define MAXUSED 700000

static uint64_t hash_st(const St *s) {
    uint64_t h = 1469598103934665603ULL;
    h = (h ^ (uint64_t)s->n0) * 1099511628211ULL;
    for (int i = 0; i < s->n0; i++) h = (h ^ (uint8_t)s->w0[i]) * 1099511628211ULL;
    h = (h ^ (uint64_t)s->n1) * 1099511628211ULL;
    for (int i = 0; i < s->n1; i++) h = (h ^ (uint8_t)s->w1[i]) * 1099511628211ULL;
    return h;
}
static int same(const St *a, const St *b) {
    if (a->n0 != b->n0 || a->n1 != b->n1) return 0;
    if (memcmp(a->w0, b->w0, (size_t)a->n0)) return 0;
    if (memcmp(a->w1, b->w1, (size_t)a->n1)) return 0;
    return 1;
}

/* forward ball (global) */
static St *nodes; static int nnodes, capnodes;
static int32_t *parent; static uint8_t *mv; static int32_t *dist;

static void tab_clear(void) { for (int i = 0; i < nused; i++) tab[used[i]] = 0; nused = 0; }
static int tab_find(const St *s, uint64_t h) {
    uint32_t p = (uint32_t)(h & (TABSIZE - 1));
    while (tab[p]) {
        int idx = tab[p] - 1;
        if (same(&nodes[idx], s)) return idx;
        p = (p + 1) & (TABSIZE - 1);
    }
    return -1;
}
static void tab_put(const St *s, uint64_t h, int idx) {
    uint32_t p = (uint32_t)(h & (TABSIZE - 1));
    while (tab[p]) p = (p + 1) & (TABSIZE - 1);
    tab[p] = idx + 1;
    if (nused >= MAXUSED) { fprintf(stderr, "used overflow\n"); exit(1); }
    used[nused++] = (int32_t)p;
}
static int node_add(const St *s, int par, int m, int d) {
    if (nnodes >= capnodes) {
        capnodes = capnodes ? capnodes * 2 : 8192;
        nodes  = realloc(nodes, (size_t)capnodes * sizeof(St));
        parent = realloc(parent, (size_t)capnodes * sizeof(int32_t));
        mv     = realloc(mv, (size_t)capnodes);
        dist   = realloc(dist, (size_t)capnodes * sizeof(int32_t));
        if (!nodes || !parent || !mv || !dist) { fprintf(stderr, "oom\n"); exit(1); }
    }
    nodes[nnodes] = *s; parent[nnodes] = par; mv[nnodes] = (uint8_t)m;
    dist[nnodes] = d;
    return nnodes++;
}
static int fits(const St *s) { return s->n0 <= MAXL && s->n1 <= MAXL; }

static void build_forward(const St *root, int dep) {
    nnodes = 0; tab_clear();
    int r = node_add(root, -1, 0, 0);
    tab_put(root, hash_st(root), r);
    int start = 0, end = 1;
    for (int d = 1; d <= dep; d++) {
        int ns = end;
        for (int i = start; i < end; i++) {
            if (nodes[i].n0 + nodes[i].n1 > MAXL - 4) continue;
            for (int m = 0; m < NMOVE; m++) {
                St t; apply(&nodes[i], m, &t);
                if (!fits(&t)) continue;
                uint64_t hh = hash_st(&t);
                if (tab_find(&t, hh) >= 0) continue;
                int id = node_add(&t, i, m, d);
                tab_put(&t, hh, id);
            }
        }
        start = ns; end = nnodes;
    }
}

static St statesArr[20000];
static int movesArr[20000];

static void parse_ints(char *q, signed char *out, int *n, int maxn) {
    *n = 0;
    while (*q && *q != '\n' && *q != '\t') {
        char *e;
        long v = strtol(q, &e, 10);
        if (e == q) break;
        q = e;
        if (*n < maxn) out[(*n)++] = (signed char)v;
        if (*q == ',') q++;
    }
}

int main(int argc, char **argv) {
    int w = (argc > 1) ? atoi(argv[1]) : 6;
    int maxpass = (argc > 2) ? atoi(argv[2]) : 12;
    int a = w / 2, b = w - a;

    tab  = calloc(TABSIZE, sizeof(int32_t));
    used = malloc((size_t)MAXUSED * sizeof(int32_t));

    size_t linecap = 1 << 20;
    char *line = malloc(linecap);

    while (getline(&line, &linecap, stdin) > 0) {
        char *p = line;
        char *cid = p;      char *t1 = strchr(p, '\t'); if (!t1) continue; *t1 = 0; p = t1 + 1;
        char *r0s = p;      char *t2 = strchr(p, '\t'); if (!t2) continue; *t2 = 0; p = t2 + 1;
        char *r1s = p;      char *t3 = strchr(p, '\t'); if (!t3) continue; *t3 = 0; p = t3 + 1;
        char *ps  = p;

        St st; st.n0 = 0; st.n1 = 0;
        parse_ints(r0s, st.w0, &st.n0, MAXL);
        parse_ints(r1s, st.w1, &st.n1, MAXL);
        int tmp[20000]; int ntmp = 0;
        { char *q = ps; while (*q && *q != '\n') { char *e; long v = strtol(q, &e, 10);
            if (e == q) break; q = e; tmp[ntmp++] = (int)v; if (*q == ',') q++; } }
        int L = ntmp; memcpy(movesArr, tmp, (size_t)L * sizeof(int));
        int before = L;

        for (int pass = 0; pass < maxpass; pass++) {
            int changed = 0;
            statesArr[0] = st;
            for (int i = 0; i < L; i++) apply(&statesArr[i], movesArr[i], &statesArr[i+1]);
            int i = 0;
            while (i + w <= L) {
                build_forward(&statesArr[i], a);
                int nf = nnodes;
                int32_t *fpar = parent;
                uint8_t *fmv = mv;
                int32_t *fdst = dist;

                St *bn = malloc(8192 * sizeof(St)); int nb = 0, capb = 8192;
                int32_t *bpar = malloc(8192 * sizeof(int32_t));
                uint8_t *bmv = malloc(8192);
                int32_t *bdst = malloc(8192 * sizeof(int32_t));
                int32_t *tab2 = calloc(TABSIZE, sizeof(int32_t));
                int32_t *bused = malloc((size_t)MAXUSED * sizeof(int32_t)); int nbu = 0;
                St broot = statesArr[i + w];
                bn[0] = broot; bpar[0] = -1; bmv[0] = 0; bdst[0] = 0; nb = 1;
                { uint64_t hh = hash_st(&broot); uint32_t q = (uint32_t)(hh & (TABSIZE-1));
                  while (tab2[q]) q = (q+1) & (TABSIZE-1); tab2[q] = 1; bused[nbu++] = (int32_t)q; }

                int bestTot = w, bestF = -1, bestB = -1;
                int bstart = 0, bend = 1;
                for (int d = 0; d <= b; d++) {
                    if (d > 0) {
                        int ns = bend;
                        for (int t = bstart; t < bend; t++) {
                            if (bn[t].n0 + bn[t].n1 > MAXL - 4) continue;
                            for (int m = 0; m < NMOVE; m++) {
                                St tt; apply(&bn[t], m, &tt);
                                if (!fits(&tt)) continue;
                                uint64_t hh = hash_st(&tt);
                                uint32_t q = (uint32_t)(hh & (TABSIZE-1));
                                int dup = 0;
                                while (tab2[q]) { if (same(&bn[tab2[q]-1], &tt)) { dup = 1; break; } q = (q+1) & (TABSIZE-1); }
                                if (dup) continue;
                                if (nb >= capb) { capb *= 2; bn = realloc(bn, (size_t)capb*sizeof(St));
                                  bpar = realloc(bpar, (size_t)capb*sizeof(int32_t));
                                  bmv = realloc(bmv, (size_t)capb);
                                  bdst = realloc(bdst, (size_t)capb*sizeof(int32_t)); }
                                bn[nb] = tt; bpar[nb] = t; bmv[nb] = (uint8_t)m; bdst[nb] = d; nb++;
                                tab2[q] = nb; bused[nbu++] = (int32_t)q;
                            }
                        }
                        bstart = ns; bend = nb;
                    }
                    for (int t = bstart; t < bend; t++) {
                        int fi = tab_find(&bn[t], hash_st(&bn[t]));
                        if (fi >= 0 && fdst[fi] + bdst[t] < bestTot) {
                            bestTot = fdst[fi] + bdst[t]; bestF = fi; bestB = t;
                        }
                    }
                }
                int spliced = 0;
                if (bestF >= 0) {
                    int tmpf[64], nfi = 0, x = bestF;
                    while (fpar[x] >= 0) { tmpf[nfi++] = fmv[x]; x = fpar[x]; }
                    int seq[128], ns2 = 0;
                    for (int t = nfi - 1; t >= 0; t--) seq[ns2++] = tmpf[t];
                    int tmpb[64], nbi = 0, y = bestB;
                    while (bpar[y] >= 0) { tmpb[nbi++] = bmv[y]; y = bpar[y]; }
                    for (int t = 0; t < nbi; t++) seq[ns2++] = INV[tmpb[t]];
                    if (ns2 != bestTot) { fprintf(stderr, "len mismatch %d %d\n", ns2, bestTot); exit(1); }
                    if (ns2 < w) {
                        int nm[20000], k = 0;
                        for (int t = 0; t < i; t++) nm[k++] = movesArr[t];
                        for (int t = 0; t < ns2; t++) nm[k++] = seq[t];
                        for (int t = i + w; t < L; t++) nm[k++] = movesArr[t];
                        memcpy(movesArr, nm, (size_t)k * sizeof(int));
                        L = k; changed = 1; spliced = 1;
                    }
                }
                free(bn); free(bpar); free(bmv); free(bdst); free(tab2); free(bused);
                if (spliced) {
                    statesArr[0] = st;
                    for (int t = 0; t < L; t++) apply(&statesArr[t], movesArr[t], &statesArr[t+1]);
                    i = (i > w) ? i - w : 0;
                } else i++;
            }
            if (!changed) break;
        }
        printf("%s\t%d\t%d\t", cid, before, L);
        for (int i = 0; i < L; i++) printf("%d%s", movesArr[i], i + 1 < L ? "," : "");
        printf("\n");
    }
    return 0;
}
