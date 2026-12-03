/* S-move search for the Andrews-Curtis challenge.
 *
 * The move is the one used by Math-AI-Caltech/ACSolverX (commit
 * 6a12515fe1d95178a483b76d5553266e61122417, envs/ac_moves.py, s_move): choose
 * which relator i to replace, whether to invert the other relator, and how far
 * to rotate each relator; rotate, multiply i by the rotated other relator with
 * free reduction, cyclically reduce, and store the new relator as its
 * lexicographically least cyclic rotation.
 *
 * The canonical rotation is the point. Every presentation has one
 * representative, so the search never explores two states that differ only by
 * conjugation, which is what our plain beam over the 14 moves wasted effort on.
 *
 * Every S-move is expanded back into real ac-r2-v1 ids, the expansion is
 * replayed, and only paths ending exactly at (x,y) are reported.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 96
#define MAXTOT (2 * MAXLEN)

typedef struct { int16_t l0, l1; int8_t w0[MAXLEN]; int8_t w1[MAXLEN]; } State;

static int fred(int8_t *w, int n) {
    int t = 0;
    for (int i = 0; i < n; i++) {
        int c = w[i];
        if (t > 0 && w[t - 1] == -c) t--;
        else w[t++] = (int8_t)c;
    }
    return t;
}
static void inv_word(const int8_t *w, int n, int8_t *o) {
    for (int i = 0; i < n; i++) o[i] = (int8_t)(-w[n - 1 - i]);
}
static void rot_left(const int8_t *w, int n, int k, int8_t *o) {
    if (n <= 0) return;
    k %= n; if (k < 0) k += n;
    for (int i = 0; i < n; i++) o[i] = w[(i + k) % n];
}
static int cyclic_reduce(int8_t *w, int n);

static int lexmin_shift(const int8_t *w, int n) {
    if (n <= 1) return 0;
    int best = 0;
    for (int s = 1; s < n; s++) {
        for (int k = 0; k < n; k++) {
            int a = w[(s + k) % n], b = w[(best + k) % n];
            if (a < b) { best = s; break; }
            if (a > b) break;
        }
    }
    return best;
}
/* canonical form: cyclically reduced first, then the least rotation.  The
 * order matters.  A merely freely reduced word can be put out of reduction by
 * a rotation, because the wrap point is a new adjacency, so reducing after the
 * rotation would give a different answer. */
static void canonicalise(State *s) {
    int8_t tmp[MAXLEN];
    s->l0 = (int16_t)cyclic_reduce(s->w0, s->l0);
    s->l1 = (int16_t)cyclic_reduce(s->w1, s->l1);
    int k = lexmin_shift(s->w0, s->l0);
    if (k) { rot_left(s->w0, s->l0, k, tmp); memcpy(s->w0, tmp, (size_t)s->l0); }
    k = lexmin_shift(s->w1, s->l1);
    if (k) { rot_left(s->w1, s->l1, k, tmp); memcpy(s->w1, tmp, (size_t)s->l1); }
}
static int cyclic_reduce(int8_t *w, int n) {
    int lo = 0, hi = n - 1;
    while (lo < hi && w[lo] == -w[hi]) { lo++; hi--; }
    int m = hi - lo + 1;
    if (m < 0) m = 0;
    if (lo > 0 && m > 0) memmove(w, w + lo, (size_t)m);
    return m;
}

static const int8_t G[4] = {1, -1, 2, -2};
static int conj_id(int rel, int g) {
    for (int q = 0; q < 4; q++) if (G[q] == g) return 6 + q + 4 * rel;
    return 6 + 4 * rel;
}

static void ac2_apply(State *s, int m) {
    int8_t b[MAXTOT];
    int n;
    if (m == 0 || m == 1) {
        const int8_t *src = m ? s->w1 : s->w0; int L = m ? s->l1 : s->l0;
        inv_word(src, L, b);
        if (m) memcpy(s->w1, b, (size_t)L); else memcpy(s->w0, b, (size_t)L);
        return;
    }
    if (m >= 2 && m <= 5) {
        int t0 = (m <= 3);
        const int8_t *x = t0 ? s->w0 : s->w1; int lx = t0 ? s->l0 : s->l1;
        const int8_t *y = t0 ? s->w1 : s->w0; int ly = t0 ? s->l1 : s->l0;
        memcpy(b, x, (size_t)lx);
        if (m == 2 || m == 4) memcpy(b + lx, y, (size_t)ly);
        else inv_word(y, ly, b + lx);
        n = fred(b, lx + ly);
        if (t0) { memcpy(s->w0, b, (size_t)n); s->l0 = (int16_t)n; }
        else { memcpy(s->w1, b, (size_t)n); s->l1 = (int16_t)n; }
        return;
    }
    {
        int g = G[(m - 6) % 4];
        int t0 = (m < 10);
        const int8_t *x = t0 ? s->w0 : s->w1; int lx = t0 ? s->l0 : s->l1;
        b[0] = (int8_t)g; memcpy(b + 1, x, (size_t)lx); b[1 + lx] = (int8_t)(-g);
        n = fred(b, lx + 2);
        if (t0) { memcpy(s->w0, b, (size_t)n); s->l0 = (int16_t)n; }
        else { memcpy(s->w1, b, (size_t)n); s->l1 = (int16_t)n; }
    }
}

static void s_apply(const State *in, int i, int r, int k1, int k2, State *out) {
    int8_t a[MAXLEN], b[MAXLEN], f[MAXLEN], buf[2 * MAXLEN];
    int na, nb, nf, m;
    const int8_t *ri = i ? in->w1 : in->w0; int ni = i ? in->l1 : in->l0;
    const int8_t *rj = i ? in->w0 : in->w1; int nj = i ? in->l0 : in->l1;
    rot_left(ri, ni, k1, a); na = ni;
    if (r) inv_word(rj, nj, b); else memcpy(b, rj, (size_t)nj);
    nb = nj;
    rot_left(b, nb, k2, f); nf = nb;
    memcpy(buf, a, (size_t)na); memcpy(buf + na, f, (size_t)nf);
    m = fred(buf, na + nf);
    m = cyclic_reduce(buf, m);
    if (m > MAXLEN) m = MAXLEN;
    *out = *in;
    if (i) { memcpy(out->w1, buf, (size_t)m); out->l1 = (int16_t)m; }
    else { memcpy(out->w0, buf, (size_t)m); out->l0 = (int16_t)m; }
    canonicalise(out);
}

static int g_trace = 0;
static void emit(State *s, int m, int8_t *mv, int *nm) {
    mv[(*nm)++] = (int8_t)m; ac2_apply(s, m);
    if (g_trace) { fprintf(stderr, "  emit %2d -> ", m);
        for (int q=0;q<s->l0;q++) fprintf(stderr,"%d,",s->w0[q]); fprintf(stderr," | ");
        for (int q=0;q<s->l1;q++) fprintf(stderr,"%d,",s->w1[q]); fprintf(stderr,"\n"); }
}

static void rotate_rel(State *s, int rel, int k, int8_t *mv, int *nm) {
    int n = rel ? s->l1 : s->l0;
    if (n <= 0) return;
    k %= n; if (k < 0) k += n;
    if (k <= n - k) {
        for (int t = 0; t < k; t++) {
            const int8_t *w = rel ? s->w1 : s->w0;
            emit(s, conj_id(rel, -w[0]), mv, nm);        /* left: conjugate by a^-1 */
        }
    } else {
        for (int t = 0; t < n - k; t++) {
            const int8_t *w = rel ? s->w1 : s->w0;
            int L = rel ? s->l1 : s->l0;
            emit(s, conj_id(rel, w[L - 1]), mv, nm);     /* right: conjugate by the last letter */
        }
    }
}

static void s_expand(const State *in, int i, int r, int k1, int k2, int8_t *mv, int *nm, State *out) {
    State s = *in;
    int other = 1 - i;
    *nm = 0;
    rotate_rel(&s, i, k1, mv, nm);
    if (r) emit(&s, other, mv, nm);
    rotate_rel(&s, other, k2, mv, nm);
    emit(&s, i == 0 ? 2 : 4, mv, nm);
    for (;;) {
        int8_t *w = i ? s.w1 : s.w0; int L = i ? s.l1 : s.l0;
        if (L < 2 || w[0] != -w[L - 1]) break;
        emit(&s, conj_id(i, -w[0]), mv, nm);
    }
    rotate_rel(&s, other, -k2, mv, nm);
    if (r) emit(&s, other, mv, nm);
    {
        int8_t *w = i ? s.w1 : s.w0; int L = i ? s.l1 : s.l0;
        int sh = lexmin_shift(w, L);
        if (sh) rotate_rel(&s, i, sh, mv, nm);
    }
    *out = s;
}

static int is_goal(const State *s, int8_t *cm, int *cmlen) {
    static const int8_t T[8][5] = {{0,0,0,0,0},{1,0,0,0,0},{0,0,0,0,0},{0,1,0,0,0},
                                   {2,5,2,8,0},{3,4,3,10,0},{2,0,4,3,0},{0,2,5,2,8}};
    static const int8_t TL[8] = {0,1,1,2,4,4,4,5};
    if (s->l0 != 1 || s->l1 != 1) return 0;
    int a = s->w0[0], b = s->w1[0];
    int aa = a < 0 ? -a : a, bb = b < 0 ? -b : b;
    if (aa == bb) return 0;
    int idx = (aa == 1) ? (a == 1 ? (b == 2 ? 0 : 1) : (b == 2 ? 2 : 3))
                        : (a == -2 ? (b == 1 ? 4 : 6) : (b == -1 ? 5 : 7));
    *cmlen = TL[idx];
    memcpy(cm, T[idx], 5);
    return 1;
}

static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { uint64_t x = rng; x ^= x << 13; x ^= x >> 7; x ^= x << 17; return rng = x; }

typedef struct { int8_t mv[8192]; int nm; } Path;

static int greedy(const State *init, int steps, Path *best) {
    State s = *init;
    int8_t cm[5]; int cmlen;
    Path cur; cur.nm = 0;
    for (int st = 0; st < steps; st++) {
        if (is_goal(&s, cm, &cmlen)) {
            for (int q = 0; q < cmlen; q++) cur.mv[cur.nm++] = cm[q];
            *best = cur; return 1;
        }
        int base = s.l0 + s.l1, bestscore = base;
        for (int i = 0; i < 2; i++) {
            int ni = i ? s.l1 : s.l0, nj = i ? s.l0 : s.l1;
            if (ni <= 0 || nj <= 0) continue;
            for (int r = 0; r < 2; r++) for (int k1 = 0; k1 < ni; k1++) for (int k2 = 0; k2 < nj; k2++) {
                State t; s_apply(&s, i, r, k1, k2, &t);
                int sc = t.l0 + t.l1;
                if (sc < bestscore) bestscore = sc;
            }
        }
        if (bestscore >= base) return 0;             /* no improving move: local minimum */
        int count = 0, ci = -1, cr = 0, ck1 = 0, ck2 = 0;
        for (int i = 0; i < 2; i++) {
            int ni = i ? s.l1 : s.l0, nj = i ? s.l0 : s.l1;
            if (ni <= 0 || nj <= 0) continue;
            for (int r = 0; r < 2; r++) for (int k1 = 0; k1 < ni; k1++) for (int k2 = 0; k2 < nj; k2++) {
                State t; s_apply(&s, i, r, k1, k2, &t);
                if (t.l0 + t.l1 != bestscore) continue;
                count++;
                if (xr() % (uint64_t)count == 0) { ci = i; cr = r; ck1 = k1; ck2 = k2; }
            }
        }
        if (ci < 0) return 0;
        int8_t mv[1024]; int nm; State out;
        s_expand(&s, ci, cr, ck1, ck2, mv, &nm, &out);
        for (int q = 0; q < nm && cur.nm < 8000; q++) cur.mv[cur.nm++] = mv[q];
        s = out;
    }
    if (is_goal(&s, cm, &cmlen)) {
        for (int q = 0; q < cmlen; q++) cur.mv[cur.nm++] = cm[q];
        *best = cur; return 1;
    }
    return 0;
}


/* ---------------- beam over S-moves ---------------------------------------- */
typedef struct { int i, r, k1, k2, score; } SMove;

/* cancellation depth at the junction when multiplying a by the cyclic word b
 * starting at offset k2 */
static int junction_depth(const int8_t *a, int na, const int8_t *b, int nb, int k2) {
    int c = 0;
    while (c < na && c < nb && a[na - 1 - c] == -b[(k2 + c) % nb]) c++;
    return c;
}

/* best successor count: for each (i,r) and each k1, the k2 with the deepest
 * junction after paying the rotation cost, then the best K overall */
static int successors(const State *s, SMove *out, int K) {
    int n = 0;
    State t;
    for (int i = 0; i < 2; i++) {
        int ni = i ? s->l1 : s->l0, nj = i ? s->l0 : s->l1;
        if (ni <= 0 || nj <= 0) continue;
        const int8_t *ri = i ? s->w1 : s->w0;
        const int8_t *rj = i ? s->w0 : s->w1;
        for (int r = 0; r < 2; r++) {
            int8_t b[MAXLEN]; int nb = nj;
            if (r) inv_word(rj, nj, b); else memcpy(b, rj, (size_t)nj);
            for (int k1 = 0; k1 < ni; k1++) {
                int8_t a[MAXLEN];
                rot_left(ri, ni, k1, a);
                int bestc = -1, bestk2 = 0;
                for (int k2 = 0; k2 < nj; k2++) {
                    int c = junction_depth(a, ni, b, nb, k2);
                    int gain = 2 * c - (k1 < ni - k1 ? k1 : ni - k1) - (k2 < nb - k2 ? k2 : nb - k2);
                    if (gain > bestc) { bestc = gain; bestk2 = k2; }
                }
                s_apply(s, i, r, k1, bestk2, &t);
                if (t.l0 > MAXLEN || t.l1 > MAXLEN) continue;
                int sc = t.l0 + t.l1;
                /* insertion into the top-K by score */
                int pos = n;
                while (pos > 0 && out[pos - 1].score > sc) pos--;
                if (n == K && pos >= K) continue;
                for (int q = (n < K ? n : K - 1); q > pos; q--) out[q] = out[q - 1];
                out[pos].i = i; out[pos].r = r; out[pos].k1 = k1; out[pos].k2 = bestk2; out[pos].score = sc;
                if (n < K) n++;
            }
        }
    }
    return n;
}

static uint64_t hash_state(const State *s) {
    uint64_t h = 1469598103934665603ULL;
    h = (h ^ (uint64_t)(uint16_t)s->l0) * 1099511628211ULL;
    h = (h ^ (uint64_t)(uint16_t)s->l1) * 1099511628211ULL;
    for (int i = 0; i < s->l0; i++) h = (h ^ (uint64_t)(uint8_t)(s->w0[i] + 3)) * 1099511628211ULL;
    for (int i = 0; i < s->l1; i++) h = (h ^ (uint64_t)(uint8_t)(s->w1[i] + 3)) * 1099511628211ULL;
    return h;
}

typedef struct { uint64_t *k; uint8_t *u; size_t cap, mask, cnt; } Seen;
static void seen_init(Seen *m, size_t cap) {
    m->k = calloc(cap, 8); m->u = calloc(cap, 1); m->cap = cap; m->mask = cap - 1; m->cnt = 0;
}
static int seen_get(Seen *m, uint64_t k) {
    size_t i = k & m->mask;
    while (m->u[i]) { if (m->k[i] == k) return 1; i = (i + 1) & m->mask; }
    return 0;
}
static void seen_put(Seen *m, uint64_t k) {
    size_t i = k & m->mask;
    while (m->u[i]) { if (m->k[i] == k) return; i = (i + 1) & m->mask; }
    m->u[i] = 1; m->k[i] = k; m->cnt++;
}

typedef struct { State s; int8_t mv[8192]; int nm; } BNode;

static int sbeam(const State *init, int W, int steps, int K, Path *best) {
    BNode *cur = malloc(sizeof(BNode) * (size_t)W), *nxt = malloc(sizeof(BNode) * (size_t)W * (size_t)K);
    if (!cur || !nxt) { fprintf(stderr, "oom\n"); exit(1); }
    Seen seen; seen_init(&seen, (size_t)1 << 22);
    SMove succ[64];
    int nc = 1;
    cur[0].s = *init; cur[0].nm = 0;
    seen_put(&seen, hash_state(init));
    int8_t cm[5]; int cmlen;
    for (int st = 0; st < steps; st++) {
        int nn = 0;
        for (int q = 0; q < nc; q++) {
            if (is_goal(&cur[q].s, cm, &cmlen)) {
                best->nm = 0;
                for (int z = 0; z < cur[q].nm && best->nm < 8192; z++) best->mv[best->nm++] = cur[q].mv[z];
                memcpy(best->mv + best->nm, cm, (size_t)cmlen); best->nm += cmlen;
                free(cur); free(nxt); free(seen.k); free(seen.u);
                return 1;
            }
            int ns = successors(&cur[q].s, succ, K);
            for (int z = 0; z < ns; z++) {
                State t; int8_t mv[1024]; int nm; State out;
                s_expand(&cur[q].s, succ[z].i, succ[z].r, succ[z].k1, succ[z].k2, mv, &nm, &out);
                s_apply(&cur[q].s, succ[z].i, succ[z].r, succ[z].k1, succ[z].k2, &t);
                uint64_t h = hash_state(&t);
                if (seen_get(&seen, h)) continue;
                seen_put(&seen, h);
                if (nn < W * K) {
                    nxt[nn].s = t;
                    nxt[nn].nm = cur[q].nm + nm;
                    if (nxt[nn].nm > 8000) { nxt[nn].nm = 0; continue; }
                    memcpy(nxt[nn].mv, cur[q].mv, (size_t)cur[q].nm);
                    memcpy(nxt[nn].mv + cur[q].nm, mv, (size_t)nm);
                    (void)out;
                    nn++;
                }
            }
        }
        if (!nn) break;
        /* keep the W shortest */
        for (int a = 0; a < nn && a < W; a++) {
            int bi = a;
            for (int b = a + 1; b < nn; b++)
                if (nxt[b].s.l0 + nxt[b].s.l1 < nxt[bi].s.l0 + nxt[bi].s.l1) bi = b;
            BNode tmp = nxt[a]; nxt[a] = nxt[bi]; nxt[bi] = tmp;
        }
        nc = nn < W ? nn : W;
        for (int a = 0; a < nc; a++) cur[a] = nxt[a];
    }
    free(cur); free(nxt); free(seen.k); free(seen.u);
    return 0;
}

static int parse_word(const char *s, int8_t *w) {
    int n = 0; const char *p = s;
    while (*p && *p != '\t' && *p != '\n') {
        while (*p == ' ' || *p == ',') p++;
        if (!*p || *p == '\t' || *p == '\n') break;
        char *e; long v = strtol(p, &e, 10);
        if (e == p) return -1;
        w[n++] = (int8_t)v; p = e;
    }
    return n;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s selftest | search INFILE OUTFILE STEPS RESTARTS SEED\n", argv[0]); return 2; }
    if (!strcmp(argv[1], "selftest")) {
        /* check that the expansion of an S-move lands exactly where s_apply says */
        uint64_t r0 = rng; int bad = 0, tested = 0;
        for (int trial = 0; trial < 4000; trial++) {
            State s; memset(&s, 0, sizeof s);
            s.l0 = (int16_t)(1 + xr() % 7); s.l1 = (int16_t)(1 + xr() % 7);
            for (int i = 0; i < s.l0; i++) s.w0[i] = G[xr() % 4];
            for (int i = 0; i < s.l1; i++) s.w1[i] = G[xr() % 4];
            s.l0 = (int16_t)fred(s.w0, s.l0); s.l1 = (int16_t)fred(s.w1, s.l1);
            if (!s.l0 || !s.l1) continue;
            canonicalise(&s);
            int i = xr() % 2, r = xr() % 2;
            int ni = i ? s.l1 : s.l0, nj = i ? s.l0 : s.l1;
            int k1 = xr() % ni, k2 = xr() % nj;
            State want, got; int8_t mv[1024]; int nm;
            s_apply(&s, i, r, k1, k2, &want);
            s_expand(&s, i, r, k1, k2, mv, &nm, &got);
            tested++;
            if (got.l0 != want.l0 || got.l1 != want.l1 ||
                memcmp(got.w0, want.w0, (size_t)want.l0) || memcmp(got.w1, want.w1, (size_t)want.l1)) {
                bad++;
                if (bad < 4) fprintf(stderr, "MISMATCH trial %d\n", trial);
            }
        }
        printf("selftest: %d cases, %d mismatches\n", tested, bad);
        (void)r0;
        return bad ? 1 : 0;
    }
    if (!strcmp(argv[1], "debug")) {
        int want = atoi(argv[2]); g_trace = 1;
        for (int trial = 0; trial <= want; trial++) {
            State s; memset(&s, 0, sizeof s);
            s.l0 = (int16_t)(1 + xr() % 7); s.l1 = (int16_t)(1 + xr() % 7);
            for (int i = 0; i < s.l0; i++) s.w0[i] = G[xr() % 4];
            for (int i = 0; i < s.l1; i++) s.w1[i] = G[xr() % 4];
            s.l0 = (int16_t)fred(s.w0, s.l0); s.l1 = (int16_t)fred(s.w1, s.l1);
            if (!s.l0 || !s.l1) { trial--; continue; }
            canonicalise(&s);
            int i = xr() % 2, r = xr() % 2;
            int ni = i ? s.l1 : s.l0, nj = i ? s.l0 : s.l1;
            int k1 = xr() % ni, k2 = xr() % nj;
            if (trial < want) continue;
            State w2, g2; int8_t mv[1024]; int nm;
            s_apply(&s, i, r, k1, k2, &w2);
            s_expand(&s, i, r, k1, k2, mv, &nm, &g2);
            printf("state: "); for (int q=0;q<s.l0;q++) printf("%d,", s.w0[q]); printf(" | ");
            for (int q=0;q<s.l1;q++) printf("%d,", s.w1[q]); printf("\n");
            printf("move i=%d r=%d k1=%d k2=%d\n", i, r, k1, k2);
            printf("s_apply: "); for (int q=0;q<w2.l0;q++) printf("%d,", w2.w0[q]); printf(" | ");
            for (int q=0;q<w2.l1;q++) printf("%d,", w2.w1[q]); printf("\n");
            printf("s_expand: "); for (int q=0;q<g2.l0;q++) printf("%d,", g2.w0[q]); printf(" | ");
            for (int q=0;q<g2.l1;q++) printf("%d,", g2.w1[q]); printf("\n");
            printf("moves: "); for (int q=0;q<nm;q++) printf("%d ", mv[q]); printf("\n");
            return 0;
        }
        return 0;
    }
    if (!strcmp(argv[1], "beam")) {
        const char *inf = argv[2], *outf = argv[3];
        int W = atoi(argv[4]), steps = atoi(argv[5]), K = atoi(argv[6]);
        rng = (uint64_t)strtoull(argv[7], NULL, 10) * 2862933555777941757ULL + 3037000493ULL;
        if (!rng) rng = 88172645463325252ULL;
        FILE *in = fopen(inf, "r"); if (!in) { perror(inf); return 1; }
        FILE *out = fopen(outf, "w"); if (!out) { perror(outf); return 1; }
        char line[16384];
        while (fgets(line, sizeof line, in)) {
            char *t1 = strchr(line, '\t'); if (!t1) continue; *t1 = 0;
            char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue; *t2 = 0;
            char *nl = strchr(t2 + 1, '\n'); if (nl) *nl = 0;
            State s; memset(&s, 0, sizeof s);
            s.l0 = (int16_t)parse_word(t1 + 1, s.w0);
            s.l1 = (int16_t)parse_word(t2 + 1, s.w1);
            if (s.l0 < 0 || s.l1 < 0) continue;
            canonicalise(&s);
            Path best; int found = sbeam(&s, W, steps, K, &best);
            if (found) {
                State v = s;
                for (int q = 0; q < best.nm; q++) ac2_apply(&v, best.mv[q]);
                if (v.l0 == 1 && v.l1 == 1 && v.w0[0] == 1 && v.w1[0] == 2) {
                    fprintf(out, "%s\t%d\t0\t[", line, best.nm);
                    for (int q = 0; q < best.nm; q++) fprintf(out, "%s%d", q ? "," : "", (int)best.mv[q]);
                    fprintf(out, "]\t-\n");
                } else fprintf(out, "%s\t-1\tSELFCHECK\n", line);
            } else fprintf(out, "%s\t-1\n", line);
            fflush(out);
        }
        fclose(in); fclose(out);
        return 0;
    }
    if (!strcmp(argv[1], "search")) {
        const char *inf = argv[2], *outf = argv[3];
        int steps = atoi(argv[4]), restarts = atoi(argv[5]);
        rng = (uint64_t)strtoull(argv[6], NULL, 10) * 2862933555777941757ULL + 3037000493ULL;
        if (!rng) rng = 88172645463325252ULL;
        FILE *in = fopen(inf, "r"); if (!in) { perror(inf); return 1; }
        FILE *out = fopen(outf, "w"); if (!out) { perror(outf); return 1; }
        char line[16384];
        while (fgets(line, sizeof line, in)) {
            char *t1 = strchr(line, '\t'); if (!t1) continue; *t1 = 0;
            char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue; *t2 = 0;
            char *nl = strchr(t2 + 1, '\n'); if (nl) *nl = 0;
            State s; memset(&s, 0, sizeof s);
            s.l0 = (int16_t)parse_word(t1 + 1, s.w0);
            s.l1 = (int16_t)parse_word(t2 + 1, s.w1);
            if (s.l0 < 0 || s.l1 < 0) continue;
            canonicalise(&s);
            Path best; int found = 0;
            for (int r = 0; r < restarts && !found; r++) found = greedy(&s, steps, &best);
            if (found) {
                /* replay the expansion and check the endpoint before reporting */
                State v = s;
                for (int q = 0; q < best.nm; q++) ac2_apply(&v, best.mv[q]);
                if (v.l0 == 1 && v.l1 == 1 && v.w0[0] == 1 && v.w1[0] == 2) {
                    fprintf(out, "%s\t%d\t0\t[", line, best.nm);
                    for (int q = 0; q < best.nm; q++) fprintf(out, "%s%d", q ? "," : "", (int)best.mv[q]);
                    fprintf(out, "]\t-\n");
                } else {
                    fprintf(out, "%s\t-1\tSELFCHECK\n", line);
                }
            } else {
                fprintf(out, "%s\t-1\n", line);
            }
            fflush(out);
        }
        fclose(in); fclose(out);
        return 0;
    }
    return 2;
}
