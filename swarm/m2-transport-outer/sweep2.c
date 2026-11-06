/* Transport sweep, outer-class version.
 *
 * Reads scored.in and runs/best.tsv, replays every stored path to build the
 * library of unique states with their suffixes, canonicalises each state
 * relator (cyclic reduction then least rotation), and then for every candidate
 * presentation U and every outer class phi in the ball file tests whether
 * canon(phi(U[0])) and canon(phi(U[1])) are the relator pair of a stored state.
 *
 * Usage: sweep2 <root> <ballfile> <outfile> <nthreads> <mode>
 *   mode 0: sweep only ids with no stored path
 *   mode 1: sweep every id in scored.in (used to self-test the identity class)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <pthread.h>

#define MAXW (1<<16)
#define MAXLET 512

static int8_t *pool; static size_t pooln, poolcap;

static int pool_add(const int8_t *w, int n) {
    if (pooln + (size_t)n > poolcap) {
        while (pooln + (size_t)n > poolcap) poolcap *= 2;
        pool = realloc(pool, poolcap);
        if (!pool) { fprintf(stderr, "oom pool\n"); exit(1); }
    }
    int off = (int)pooln;
    memcpy(pool + pooln, w, n); pooln += n; return off;
}

typedef struct { int aoff, alen, boff, blen, pi, k, suf; } State;
static State *states; static int nstates, statecap;

static int state_add(const int8_t *a, int la, const int8_t *b, int lb, int pi, int k, int suf) {
    if (nstates == statecap) {
        statecap = statecap ? statecap * 2 : 1024;
        states = realloc(states, (size_t)statecap * sizeof(State));
        if (!states) { fprintf(stderr, "oom states\n"); exit(1); }
    }
    State *s = &states[nstates];
    s->aoff = pool_add(a, la); s->alen = la;
    s->boff = pool_add(b, lb); s->blen = lb;
    s->pi = pi; s->k = k; s->suf = suf;
    return nstates++;
}

typedef struct { uint64_t *keys; int32_t *val; size_t n, mask; } HMap;

static void hm_init(HMap *h, size_t bits) {
    h->n = (size_t)1 << bits; h->mask = h->n - 1;
    h->keys = malloc(h->n * sizeof(uint64_t));
    h->val = malloc(h->n * sizeof(int32_t));
    if (!h->keys || !h->val) { fprintf(stderr, "oom hmap\n"); exit(1); }
    for (size_t i = 0; i < h->n; i++) { h->keys[i] = UINT64_MAX; h->val[i] = -1; }
}
static inline size_t hm_slot(const HMap *h, uint64_t k) { return (size_t)((k * 0x9e3779b97f4a7c15ULL) >> 16) & h->mask; }
static void hm_put(HMap *h, uint64_t k, int32_t v) {
    size_t i = hm_slot(h, k);
    while (h->keys[i] != UINT64_MAX && h->keys[i] != k) i = (i + 1) & h->mask;
    h->keys[i] = k; h->val[i] = v;
}
static int32_t hm_get(const HMap *h, uint64_t k) {
    size_t i = hm_slot(h, k);
    while (h->keys[i] != UINT64_MAX) {
        if (h->keys[i] == k) return h->val[i];
        i = (i + 1) & h->mask;
    }
    return -1;
}

static int freduce(const int8_t *w, int n, int8_t *out) {
    int m = 0;
    for (int i = 0; i < n; i++) {
        if (m && out[m - 1] == (int8_t)(-w[i])) m--;
        else out[m++] = w[i];
    }
    return m;
}
static uint64_t fnv(const int8_t *w, int n) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < n; i++) { h ^= (uint8_t)w[i]; h *= 1099511628211ULL; }
    h ^= (uint64_t)n; h *= 1099511628211ULL;
    return h;
}
/* cyclically reduce, then least rotation (Booth) */
static int canon(const int8_t *w, int n, int8_t *out) {
    int s = 0, e = n - 1;
    while (e >= s + 1 && w[s] == (int8_t)(-w[e])) { s++; e--; }
    int m = e - s + 1;
    if (m <= 0) return 0;
    if (m == 1) { out[0] = w[s]; return 1; }
    int i = 0, j = 1, k = 0;
    while (i < m && j < m && k < m) {
        int8_t a = w[s + (i + k) % m], b = w[s + (j + k) % m];
        if (a == b) { k++; continue; }
        if (a > b) { i += k + 1; if (i <= j) i = j + 1; }
        else { j += k + 1; if (j <= i) j = i + 1; }
        k = 0;
    }
    int st = (i < j) ? i : j;
    for (int t = 0; t < m; t++) out[t] = w[s + (st + t) % m];
    return m;
}
static void inv_word(const int8_t *w, int n, int8_t *out) {
    for (int i = 0; i < n; i++) out[i] = (int8_t)(-w[n - 1 - i]);
}
static int read_list(const char *p, int8_t *out, int maxn) {
    int n = 0;
    while (*p && *p != '\t' && *p != '\n') {
        if (*p == ',' || *p == '[' || *p == ']' || *p == ' ') { p++; continue; }
        int v = 0, sgn = 1;
        if (*p == '-') { sgn = -1; p++; }
        while (*p >= '0' && *p <= '9') { v = v * 10 + (*p - '0'); p++; }
        if (n < maxn) out[n++] = (int8_t)(sgn * v);
    }
    return n;
}

typedef struct { int8_t *px, *py, *ipx, *ipy; int lx, ly, cost; } Ball;
static Ball *ball; static int nball;

static char **ids; static int nids;
static int8_t (*pres)[2][MAXLET]; static int (*plen)[2];
static char *seen;
static HMap ha, hb, hp;

static int mode = 0;
static int maxpref = 0;
#define MAXPS 512
#define MAXPD 4
static FILE *out; static pthread_mutex_t olock = PTHREAD_MUTEX_INITIALIZER;
static long probes_tot = 0, hits_tot = 0;

typedef struct { int lo, hi, tid; } Range;

static void *worker(void *arg) {
    Range *R = (Range *)arg;
    int8_t *sub = malloc(MAXW), *red = malloc(MAXW), *ca = malloc(MAXW), *sta = malloc(MAXW), *stb = malloc(MAXW);
    if (!sub || !red || !ca || !sta || !stb) { fprintf(stderr, "oom worker\n"); exit(1); }
    long probes = 0, hits = 0;
    static __thread int8_t PA[MAXPS][2][MAXLET];
    static __thread int PL[MAXPS][2];
    static __thread int PPI[MAXPS];   /* parent */
    static __thread int8_t PGM[MAXPS]; /* last move from parent */
    static __thread int8_t PMV[MAXPS][MAXPD];
    static __thread int PMN[MAXPS];
    for (int i = R->lo; i < R->hi; i++) {
        if (mode == 0 && seen[i]) continue;
        int np = 1;
        memcpy(PA[0][0], pres[i][0], plen[i][0]); PL[0][0] = plen[i][0];
        memcpy(PA[0][1], pres[i][1], plen[i][1]); PL[0][1] = plen[i][1];
        PPI[0] = -1; PGM[0] = -1; PMN[0] = 0;
        for (int d = 0; d < maxpref; d++) {
            int lo = (d == 0) ? 0 : 0;
            int cur = np;
            for (int q = 0; q < cur; q++) {
                if (PMN[q] != d) continue;
                for (int m = 0; m < 6; m++) {
                    int8_t a2[MAXLET], b2[MAXLET];
                    int la = PL[q][0], lb = PL[q][1];
                    memcpy(a2, PA[q][0], la); memcpy(b2, PA[q][1], lb);
                    int8_t *ra = a2, *rb = b2;
                    if (m == 0) { int8_t t[MAXLET]; inv_word(ra, la, t); memcpy(ra, t, la); }
                    else if (m == 1) { int8_t t[MAXLET]; inv_word(rb, lb, t); memcpy(rb, t, lb); }
                    else if (m == 2) { int8_t t[2*MAXLET]; memcpy(t, ra, la); memcpy(t+la, rb, lb); la = freduce(t, la+lb, ra); }
                    else if (m == 3) { int8_t t[2*MAXLET], w[MAXLET]; inv_word(rb, lb, w); memcpy(t, ra, la); memcpy(t+la, w, lb); la = freduce(t, la+lb, ra); }
                    else if (m == 4) { int8_t t[2*MAXLET]; memcpy(t, rb, lb); memcpy(t+lb, ra, la); lb = freduce(t, la+lb, rb); }
                    else { int8_t t[2*MAXLET], w[MAXLET]; inv_word(ra, la, w); memcpy(t, rb, lb); memcpy(t+lb, w, la); lb = freduce(t, la+lb, rb); }
                    int dup = 0;
                    for (int z = 0; z < np; z++)
                        if (PL[z][0] == la && PL[z][1] == lb && !memcmp(PA[z][0], ra, la) && !memcmp(PA[z][1], rb, lb)) { dup = 1; break; }
                    if (dup || np >= MAXPS) continue;
                    memcpy(PA[np][0], ra, la); PL[np][0] = la;
                    memcpy(PA[np][1], rb, lb); PL[np][1] = lb;
                    memcpy(PMV[np], PMV[q], PMN[q]); PMV[np][PMN[q]] = (int8_t)m; PMN[np] = PMN[q] + 1;
                    PPI[np] = q; PGM[np] = (int8_t)m;
                    np++;
                }
            }
            (void)lo;
        }
        for (int p = 0; p < np; p++) {
        int l0 = PL[p][0], l1 = PL[p][1];
        const int8_t *u0 = PA[p][0], *u1 = PA[p][1];
        for (int b = 0; b < nball; b++) {
            Ball *B = &ball[b];
            int n = 0, r0, c0, r1, c1;
            for (int t = 0; t < l0; t++) {
                int8_t a = u0[t];
                const int8_t *img; int il;
                if (a == 1) { img = B->px; il = B->lx; }
                else if (a == -1) { img = B->ipx; il = B->lx; }
                else if (a == 2) { img = B->py; il = B->ly; }
                else { img = B->ipy; il = B->ly; }
                if (n + il > MAXW - 2) goto nextball;
                memcpy(sub + n, img, il); n += il;
            }
            r0 = freduce(sub, n, red);
            c0 = canon(red, r0, ca);
            if (hm_get(&ha, fnv(ca, c0)) < 0) goto nextball;
            n = 0;
            for (int t = 0; t < l1; t++) {
                int8_t a = u1[t];
                const int8_t *img; int il;
                if (a == 1) { img = B->px; il = B->lx; }
                else if (a == -1) { img = B->ipx; il = B->lx; }
                else if (a == 2) { img = B->py; il = B->ly; }
                else { img = B->ipy; il = B->ly; }
                if (n + il > MAXW - 2) goto nextball;
                memcpy(sub + n, img, il); n += il;
            }
            r1 = freduce(sub, n, red);
            c1 = canon(red, r1, sta);
            if (hm_get(&hb, fnv(sta, c1)) < 0) goto nextball;
            probes++;
            {
                uint64_t pk = fnv(ca, c0) * 1000003ULL ^ fnv(sta, c1);
                int32_t si = hm_get(&hp, pk);
                if (si < 0) goto nextball;
                {
                    State *S = &states[si];
                    int a2 = canon(pool + S->aoff, S->alen, stb);
                    if (a2 != c0 || memcmp(stb, ca, c0)) goto nextball;
                    int b2 = canon(pool + S->boff, S->blen, stb);
                    if (b2 != c1 || memcmp(stb, sta, c1)) goto nextball;
                    pthread_mutex_lock(&olock);
                    fprintf(out, "%s\t%d\t%d\t%d\t%d\t%d\t", ids[i], b, B->cost, S->suf, S->pi, S->k);
                    for (int t = 0; t < S->alen; t++) fprintf(out, "%d,", (int)pool[S->aoff + t]);
                    fprintf(out, "\t");
                    for (int t = 0; t < S->blen; t++) fprintf(out, "%d,", (int)pool[S->boff + t]);
                    fprintf(out, "\t");
                    for (int t = 0; t < PMN[p]; t++) fprintf(out, "%d,", (int)PMV[p][t]);
                    fprintf(out, "\n");
                    pthread_mutex_unlock(&olock);
                    hits++;
                }
            }
        nextball:
            continue;
        }
        }
        if (R->tid == 0 && (i & 511) == 0) fprintf(stderr, "  id %d probes %ld hits %ld prefixes %d\n", i, probes, hits, np);
    }
    pthread_mutex_lock(&olock);
    probes_tot += probes; hits_tot += hits;
    pthread_mutex_unlock(&olock);
    fprintf(stderr, "thread %d done: probes %ld hits %ld\n", R->tid, probes, hits);
    return NULL;
}

int main(int argc, char **argv) {
    const char *root = argv[1], *ballfile = argv[2];
    const char *outfile = argv[3];
    int nthreads = atoi(argv[4]);
    mode = atoi(argv[5]);
    if (argc > 6) maxpref = atoi(argv[6]);
    char buf[1 << 20], path[4096];

    poolcap = 1u << 22; pool = malloc(poolcap);
    if (!pool) { fprintf(stderr, "oom pool\n"); return 1; }

    snprintf(path, sizeof path, "%s/data/scored.in", root);
    FILE *f = fopen(path, "r"); if (!f) { perror(path); return 1; }
    int cap = 12000;
    ids = malloc(cap * sizeof(char *));
    pres = malloc((size_t)cap * sizeof *pres);
    plen = malloc((size_t)cap * sizeof *plen);
    if (!ids || !pres || !plen) { fprintf(stderr, "oom ids\n"); return 1; }
    nids = 0;
    while (fgets(buf, sizeof buf, f)) {
        char *t1 = strchr(buf, '\t'); if (!t1) continue; *t1 = 0;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue; *t2 = 0;
        char *t3 = strchr(t2 + 1, '\n'); if (t3) *t3 = 0;
        ids[nids] = strdup(buf);
        plen[nids][0] = read_list(t1 + 1, pres[nids][0], MAXLET);
        plen[nids][1] = read_list(t2 + 1, pres[nids][1], MAXLET);
        nids++;
        if (nids >= cap) { fprintf(stderr, "too many ids\n"); return 1; }
    }
    fclose(f);
    fprintf(stderr, "scored ids: %d\n", nids);

    snprintf(path, sizeof path, "%s/runs/best.tsv", root);
    f = fopen(path, "r"); if (!f) { perror(path); return 1; }
    int npaths = 0, pathcap = 8192;
    char **pids = malloc(pathcap * sizeof(char *));
    int *poff = malloc(pathcap * sizeof(int)), *pmvlen = malloc(pathcap * sizeof(int));
    int mvcap = 1 << 21, mvn = 0;
    int16_t *moves = malloc((size_t)mvcap * sizeof(int16_t));
    seen = calloc(nids, 1);
    int *pidx = malloc(pathcap * sizeof(int));
    while (fgets(buf, sizeof buf, f)) {
        if (!strncmp(buf, "id\t", 3)) continue;
        char *t1 = strchr(buf, '\t'); if (!t1) continue; *t1 = 0;
        char *p = t1 + 1;
        for (int i = 0; i < 3; i++) { p = strchr(p, '\t'); if (!p) break; p++; }
        if (!p) continue;
        if (npaths == pathcap) { pathcap *= 2;
            pids = realloc(pids, pathcap * sizeof(char *));
            poff = realloc(poff, pathcap * sizeof(int));
            pmvlen = realloc(pmvlen, pathcap * sizeof(int));
            pidx = realloc(pidx, pathcap * sizeof(int)); }
        pids[npaths] = strdup(buf); poff[npaths] = mvn;
        int c = 0;
        while (*p) {
            while (*p == '[' || *p == ' ' || *p == ',') p++;
            if (*p == ']' || *p == 0) break;
            int v = 0;
            while (*p >= '0' && *p <= '9') { v = v * 10 + (*p - '0'); p++; }
            if (mvn == mvcap) { mvcap *= 2; moves = realloc(moves, (size_t)mvcap * sizeof(int16_t)); }
            moves[mvn++] = (int16_t)v; c++;
        }
        pmvlen[npaths] = c;
        int si = -1;
        for (int i = 0; i < nids; i++) if (!strcmp(ids[i], pids[npaths])) { si = i; break; }
        if (si < 0) { fprintf(stderr, "unknown id %s\n", pids[npaths]); return 1; }
        pidx[npaths] = si; seen[si] = 1;
        npaths++;
    }
    fclose(f);
    { int c = 0; for (int i = 0; i < nids; i++) c += seen[i];
      fprintf(stderr, "paths: %d moves: %d solved ids: %d\n", npaths, mvn, c); }

    HMap h1; hm_init(&h1, 22);
    int8_t *t0 = malloc(MAXW), *t1 = malloc(MAXW), *scr = malloc(MAXW), *scr2 = malloc(MAXW), *scr3 = malloc(MAXW);
    if (!t0 || !t1 || !scr || !scr2 || !scr3) { fprintf(stderr, "oom replay\n"); return 1; }
    for (int q = 0; q < npaths; q++) {
        int si = pidx[q];
        int l0 = plen[si][0], l1 = plen[si][1];
        memcpy(t0, pres[si][0], l0); memcpy(t1, pres[si][1], l1);
        int L = pmvlen[q], off = poff[q];
        for (int k = 0; k <= L; k++) {
            uint64_t hh = fnv(t0, l0) * 1000003ULL ^ fnv(t1, l1);
            int32_t idx = hm_get(&h1, hh);
            int suf = L - k;
            if (idx >= 0) {
                State *s = &states[idx];
                if (s->alen != l0 || s->blen != l1 ||
                    memcmp(pool + s->aoff, t0, l0) || memcmp(pool + s->boff, t1, l1)) idx = -1;
            }
            if (idx < 0) {
                int ni = state_add(t0, l0, t1, l1, q, k, suf);
                hm_put(&h1, hh, ni);
            } else if (suf < states[idx].suf) {
                states[idx].pi = q; states[idx].k = k; states[idx].suf = suf;
            }
            if (k < L) {
                int m = moves[off + k];
                if (m == 0) { inv_word(t0, l0, scr); memcpy(t0, scr, l0); }
                else if (m == 1) { inv_word(t1, l1, scr); memcpy(t1, scr, l1); }
                else if (m == 2) { memcpy(scr, t0, l0); memcpy(scr + l0, t1, l1); l0 = freduce(scr, l0 + l1, t0); }
                else if (m == 3) { inv_word(t1, l1, scr3); memcpy(scr, t0, l0); memcpy(scr + l0, scr3, l1); l0 = freduce(scr, l0 + l1, t0); }
                else if (m == 4) { memcpy(scr, t1, l1); memcpy(scr + l1, t0, l0); l1 = freduce(scr, l0 + l1, t1); }
                else if (m == 5) { inv_word(t0, l0, scr3); memcpy(scr, t1, l1); memcpy(scr + l1, scr3, l0); l1 = freduce(scr, l0 + l1, t1); }
                else {
                    int slot = (m < 10) ? 0 : 1;
                    int letter = (int[]){0,0,0,0,0,0,1,-1,2,-2,1,-1,2,-2}[m];
                    int8_t *w = slot ? t1 : t0; int n = slot ? l1 : l0;
                    scr[0] = (int8_t)letter; memcpy(scr + 1, w, n); scr[n + 1] = (int8_t)(-letter);
                    int nn = freduce(scr, n + 2, scr2);
                    memcpy(w, scr2, nn);
                    if (slot) l1 = nn; else l0 = nn;
                }
            }
        }
    }
    fprintf(stderr, "unique states: %d pool %.1f MB\n", nstates, pooln / 1e6);
    free(h1.keys); free(h1.val);

    hm_init(&ha, 21); hm_init(&hb, 21); hm_init(&hp, 21);
    int8_t *ca = malloc(MAXW), *cb = malloc(MAXW);
    for (int i = 0; i < nstates; i++) {
        State *s = &states[i];
        int la = canon(pool + s->aoff, s->alen, ca);
        int lb = canon(pool + s->boff, s->blen, cb);
        hm_put(&ha, fnv(ca, la), i);
        hm_put(&hb, fnv(cb, lb), i);
        uint64_t pk = fnv(ca, la) * 1000003ULL ^ fnv(cb, lb);
        int32_t old = hm_get(&hp, pk);
        if (old < 0 || states[old].suf > s->suf) hm_put(&hp, pk, i);
    }
    free(ca); free(cb);

    f = fopen(ballfile, "r"); if (!f) { perror(ballfile); return 1; }
    int bcap = 1 << 20; ball = malloc(sizeof(Ball) * bcap);
    size_t bpc = 1u << 26; int8_t *bpool = malloc(bpc); size_t bpn = 0;
    if (!ball || !bpool) { fprintf(stderr, "oom ball\n"); return 1; }
    while (fgets(buf, sizeof buf, f)) {
        char *t1 = strchr(buf, '\t'); if (!t1) continue; *t1 = 0;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue; *t2 = 0;
        char *t3 = strchr(t2 + 1, '\t'); if (!t3) continue; *t3 = 0;
        if (nball >= bcap) { bcap *= 2; ball = realloc(ball, sizeof(Ball) * bcap); }
        Ball *B = &ball[nball];
        B->cost = atoi(buf);
        B->lx = read_list(t2 + 1, bpool + bpn, 4096);
        B->px = bpool + bpn; bpn += B->lx;
        B->ly = read_list(t3 + 1, bpool + bpn, 4096);
        B->py = bpool + bpn; bpn += B->ly;
        B->ipx = bpool + bpn; inv_word(B->px, B->lx, B->ipx); bpn += B->lx;
        B->ipy = bpool + bpn; inv_word(B->py, B->ly, B->ipy); bpn += B->ly;
        nball++;
    }
    fclose(f);
    fprintf(stderr, "ball classes: %d\n", nball);

    out = fopen(outfile, "w");
    pthread_t *th = malloc(sizeof(pthread_t) * nthreads);
    Range *rg = malloc(sizeof(Range) * nthreads);
    for (int t = 0; t < nthreads; t++) {
        rg[t].lo = (int)((long)nids * t / nthreads);
        rg[t].hi = (int)((long)nids * (t + 1) / nthreads);
        rg[t].tid = t;
        pthread_create(&th[t], NULL, worker, &rg[t]);
    }
    for (int t = 0; t < nthreads; t++) pthread_join(th[t], NULL);
    fclose(out);
    fprintf(stderr, "full probes %ld hits %ld\n", probes_tot, hits_tot);
    return 0;
}
