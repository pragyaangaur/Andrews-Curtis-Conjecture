/* beam.c -- beam search over the 14 ac-r2-v1 moves at rank 2.
 *
 * State: ordered pair (r0, r1) of freely reduced words over letters +-1, +-2.
 * Moves: the 14 numbered moves of move_spec_version ac-r2-v1 from the verifier
 * README: 2 inversions, 4 right multiplications by the other relator or its
 * inverse, and 8 conjugations by a single generator letter.  All 14 are
 * applicable at rank 2.  Words are freely reduced after each move by the single
 * left fold the verifier specifies.
 *
 * Beam order: ascending score,
 *   score(r0,r1) = coef*(|r0|+|r1|) + |b(r0)|_1 + |b(r1)|_1     (coef default 4)
 * with b(w) in Z^2 the abelianisation of w.
 *
 * Options:
 *   --visited 1   a state already generated at an earlier level is dropped, so
 *                 the run is a breadth-limited traversal in score order.  This
 *                 is the setting an earlier member found strongest.
 *   --visited 2   a state already selected into the beam is dropped.
 *   --visited 0   only within-level deduplication.
 *   --tie 0|1     break score ties by generation order (0) or by the low 8 bits
 *                 of the state hash (1), which is a deterministic shuffle.
 *   --rot 0|1     start the move loop at a level-dependent offset.
 *   --canon 0|1   compare states exactly (0) or up to rotation and inversion of
 *                 each relator separately (1).  Pruning only.
 *
 * Goal: the state is a signed permutation of (x,y); the published shortest
 * suffix from the verifier README is appended.  The exact target has none.
 *
 * Usage:
 *   beam --in FILE --out FILE --width W --depth D [options]
 *
 * Output one line per instance, tab separated:
 *   id solved length cpu_seconds wall_seconds peak_total work states floor path
 * floor is the smallest total relator length met among all generated states.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXL 256
#define SCORECAP 6600
#define HTSZ (1u << 17)

typedef struct { int16_t n; int8_t a[MAXL]; } Word;
typedef struct { Word w0, w1; } State;
typedef struct { int32_t parent; int32_t score; int8_t move; } Node;

static int COEF = 4;

static void die(const char *m) { fprintf(stderr, "beam: %s\n", m); exit(2); }

static inline void reduce_word(Word *w)
{
    int j = 0;
    int8_t *a = w->a;
    for (int i = 0; i < w->n; i++) {
        int8_t c = a[i];
        if (j > 0 && (int)a[j - 1] == -((int)c)) j--;
        else a[j++] = c;
    }
    w->n = (int16_t)j;
}

static inline void word_inv(const Word *s, Word *o)
{
    int n = s->n;
    o->n = (int16_t)n;
    for (int i = 0; i < n; i++) o->a[i] = (int8_t)(-s->a[n - 1 - i]);
}

static inline int concatw(const Word *a, const Word *b, Word *o)
{
    int n = a->n + b->n;
    if (n > MAXL) return 0;
    memcpy(o->a, a->a, (size_t)a->n);
    memcpy(o->a + a->n, b->a, (size_t)b->n);
    o->n = (int16_t)n;
    reduce_word(o);
    return 1;
}

static inline int conjw(const Word *w, int g, int eps, Word *o)
{
    int n = w->n + 2;
    if (n > MAXL) return 0;
    o->a[0] = (int8_t)(eps * g);
    memcpy(o->a + 1, w->a, (size_t)w->n);
    o->a[n - 1] = (int8_t)(-eps * g);
    o->n = (int16_t)n;
    reduce_word(o);
    return 1;
}

static int apply_move(const State *s, int m, State *o)
{
    Word tmp;
    switch (m) {
    case 0: word_inv(&s->w0, &o->w0); o->w1 = s->w1; return 1;
    case 1: o->w0 = s->w0; word_inv(&s->w1, &o->w1); return 1;
    case 2: o->w1 = s->w1; return concatw(&s->w0, &s->w1, &o->w0);
    case 3: o->w1 = s->w1; word_inv(&s->w1, &tmp); return concatw(&s->w0, &tmp, &o->w0);
    case 4: o->w0 = s->w0; return concatw(&s->w1, &s->w0, &o->w1);
    case 5: o->w0 = s->w0; word_inv(&s->w0, &tmp); return concatw(&s->w1, &tmp, &o->w1);
    case 6:  o->w1 = s->w1; return conjw(&s->w0, 1, 1, &o->w0);
    case 7:  o->w1 = s->w1; return conjw(&s->w0, 1, -1, &o->w0);
    case 8:  o->w1 = s->w1; return conjw(&s->w0, 2, 1, &o->w0);
    case 9:  o->w1 = s->w1; return conjw(&s->w0, 2, -1, &o->w0);
    case 10: o->w0 = s->w0; return conjw(&s->w1, 1, 1, &o->w1);
    case 11: o->w0 = s->w0; return conjw(&s->w1, 1, -1, &o->w1);
    case 12: o->w0 = s->w0; return conjw(&s->w1, 2, 1, &o->w1);
    case 13: o->w0 = s->w0; return conjw(&s->w1, 2, -1, &o->w1);
    }
    return 0;
}

static inline int rot_char(const Word *v, int r, int sign, int k)
{
    int n = v->n;
    if (n == 0) return 0;
    if (sign == 0) return v->a[(r + k) % n];
    return -v->a[(n - 1 - ((r + k) % n))];
}

static void canon_relator(const Word *v, int8_t *out)
{
    int n = v->n;
    if (n == 0) { out[0] = 0; return; }
    int bestr = 0, bestsign = 0;
    for (int sign = 0; sign < 2; sign++) {
        for (int r = 0; r < n; r++) {
            if (sign == 0 && r == 0) continue;
            for (int k = 0; k < n; k++) {
                int c = rot_char(v, r, sign, k);
                int b = rot_char(v, bestr, bestsign, k);
                if (c < b) { bestr = r; bestsign = sign; break; }
                if (c > b) break;
            }
        }
    }
    for (int k = 0; k < n; k++) out[k] = (int8_t)rot_char(v, bestr, bestsign, k);
    out[n] = 0;
}

static int canon_state(const State *s, int8_t *buf)
{
    int8_t t[MAXL + 2];
    int p = 0;
    canon_relator(&s->w0, t);
    for (int i = 0; t[i] != 0; i++) buf[p++] = t[i];
    buf[p++] = 0;
    canon_relator(&s->w1, t);
    for (int i = 0; t[i] != 0; i++) buf[p++] = t[i];
    buf[p++] = 0;
    return p;
}

static int state_bytes(const State *s, int8_t *buf)
{
    int p = 0;
    buf[p++] = (int8_t)(s->w0.n & 0xff);
    buf[p++] = (int8_t)((s->w0.n >> 8) & 0xff);
    buf[p++] = (int8_t)(s->w1.n & 0xff);
    buf[p++] = (int8_t)((s->w1.n >> 8) & 0xff);
    memcpy(buf + p, s->w0.a, (size_t)s->w0.n); p += s->w0.n;
    memcpy(buf + p, s->w1.a, (size_t)s->w1.n); p += s->w1.n;
    return p;
}

static inline int32_t score_state(const State *s)
{
    int t = s->w0.n + s->w1.n;
    int ab = 0, bx = 0, by = 0;
    for (int i = 0; i < s->w0.n; i++) {
        int c = s->w0.a[i];
        if (c == 1) bx++; else if (c == -1) bx--; else if (c == 2) by++; else by--;
    }
    ab += abs(bx) + abs(by);
    bx = by = 0;
    for (int i = 0; i < s->w1.n; i++) {
        int c = s->w1.a[i];
        if (c == 1) bx++; else if (c == -1) bx--; else if (c == 2) by++; else by--;
    }
    ab += abs(bx) + abs(by);
    return COEF * t + ab;
}

static int suffix_for(const State *s, int8_t *out)
{
    static const int8_t tbl[7][5] = {
        {1}, {0}, {0, 1}, {2, 5, 2, 8}, {3, 4, 3, 10}, {2, 0, 4, 3}, {0, 2, 5, 2, 8}
    };
    static const int8_t tbl_len[7] = {1, 1, 2, 4, 4, 4, 5};
    if (s->w0.n != 1 || s->w1.n != 1) return -1;
    int a = s->w0.a[0], b = s->w1.a[0];
    if (a == 1 && b == 2) return 0;
    int row;
    if (a == 1 && b == -2) row = 0;
    else if (a == -1 && b == 2) row = 1;
    else if (a == -1 && b == -2) row = 2;
    else if (a == -2 && b == 1) row = 3;
    else if (a == 2 && b == -1) row = 4;
    else if (a == -2 && b == -1) row = 5;
    else if (a == 2 && b == 1) row = 6;
    else return -1;
    for (int i = 0; i < tbl_len[row]; i++) out[i] = tbl[row][i];
    return tbl_len[row];
}

static inline uint64_t hash_bytes(const int8_t *b, int n)
{
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < n; i++) {
        h ^= (uint64_t)(uint8_t)(b[i] + 8);
        h *= 1099511628211ULL;
    }
    h ^= (uint64_t)n;
    h *= 1099511628211ULL;
    return h;
}

/* ---- within-level dedup, exact comparison on the stored state ---- */
static uint64_t *ht_key;
static int32_t *ht_val;
static uint32_t *ht_stamp;
static uint32_t ht_gen;

static int ht_is_new(uint64_t h, int32_t candindex, int canon, const State *cs, const State *o,
                     int8_t *scratch)
{
    if (h == 0) h = 1;
    uint32_t slot = (uint32_t)(h & (HTSZ - 1));
    while (ht_stamp[slot] == ht_gen) {
        if (ht_key[slot] == h) {
            const State *p = &cs[ht_val[slot]];
            int same;
            if (canon) {
                int n1 = canon_state(p, scratch);
                int n2 = canon_state(o, scratch + MAXL + 2);
                same = (n1 == n2) && memcmp(scratch, scratch + MAXL + 2, (size_t)n1) == 0;
            } else {
                same = p->w0.n == o->w0.n && p->w1.n == o->w1.n &&
                       memcmp(p->w0.a, o->w0.a, (size_t)p->w0.n) == 0 &&
                       memcmp(p->w1.a, o->w1.a, (size_t)p->w1.n) == 0;
            }
            if (same) return 0;
        }
        slot = (slot + 1) & (HTSZ - 1);
    }
    ht_stamp[slot] = ht_gen;
    ht_key[slot] = h;
    ht_val[slot] = candindex;
    return 1;
}

/* ---- global visited set: 64-bit keys, generation stamps ---- */
static uint64_t *gv_key;
static uint32_t *gv_stamp;
static uint32_t gv_gen;
static size_t GVSZ, GV_MASK;
static long gv_used;

static int gv_visit(uint64_t h)
{
    if (h == 0) h = 1;
    size_t slot = (size_t)(h & GV_MASK);
    while (gv_stamp[slot] == gv_gen) {
        if (gv_key[slot] == h) return 0;
        slot = (slot + 1) & GV_MASK;
    }
    gv_stamp[slot] = gv_gen;
    gv_key[slot] = h;
    gv_used++;
    return 1;
}

static int gv_peek(uint64_t h)
{
    if (h == 0) h = 1;
    size_t slot = (size_t)(h & GV_MASK);
    while (gv_stamp[slot] == gv_gen) {
        if (gv_key[slot] == h) return 0;
        slot = (slot + 1) & GV_MASK;
    }
    return 1;
}

int main(int argc, char **argv)
{
    const char *inpath = NULL, *outpath = NULL;
    int width = 200, depth = 800, canon = 0, visited = 1, tie = 1, rot = 0;
    int maxlines = 1 << 30, nosuffix = 0, verbose = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--in") && i + 1 < argc) inpath = argv[++i];
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) outpath = argv[++i];
        else if (!strcmp(argv[i], "--width") && i + 1 < argc) width = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--depth") && i + 1 < argc) depth = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--canon") && i + 1 < argc) canon = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--visited") && i + 1 < argc) visited = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--tie") && i + 1 < argc) tie = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--rot") && i + 1 < argc) rot = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--maxlines") && i + 1 < argc) maxlines = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--coef") && i + 1 < argc) COEF = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--nosuffix")) nosuffix = 1;
        else if (!strcmp(argv[i], "--verbose")) verbose = 1;
        else die("bad argument");
    }
    if (!inpath || !outpath) die("need --in and --out");
    if (width < 1 || width > 4096 || depth < 0 || depth > 20000) die("bad width/depth");

    FILE *fi = fopen(inpath, "r");
    if (!fi) die("cannot open input");
    FILE *fo = fopen(outpath, "w");
    if (!fo) die("cannot open output");

    State *beam = malloc((size_t)width * sizeof(State));
    State *nbeam = malloc((size_t)width * sizeof(State));
    int32_t ncand_max = width * 14 + 2;
    State *cand = malloc((size_t)ncand_max * sizeof(State));
    int32_t *cscore = malloc((size_t)ncand_max * sizeof(int32_t));
    int32_t *cparent = malloc((size_t)ncand_max * sizeof(int32_t));
    int8_t *cmove = malloc((size_t)ncand_max);
    uint64_t *chash = malloc((size_t)ncand_max * sizeof(uint64_t));
    int32_t *sel = malloc((size_t)ncand_max * sizeof(int32_t));
    int32_t *bcnt = malloc((size_t)(SCORECAP + 2) * sizeof(int32_t));
    int32_t bcnt2[256];
    int8_t *cbytes = malloc((size_t)(2 * MAXL + 8));
    int8_t *sbytes = malloc((size_t)(2 * (2 * MAXL + 8)));
    size_t nnode = (size_t)(depth + 1) * (size_t)width + 8;
    Node *nodes = malloc(nnode * sizeof(Node));
    int8_t *pmoves = malloc((size_t)depth + 16);
    ht_key = malloc((size_t)HTSZ * sizeof(uint64_t));
    ht_val = malloc((size_t)HTSZ * sizeof(int32_t));
    ht_stamp = calloc(HTSZ, sizeof(uint32_t));
    GVSZ = 1;
    size_t want = (size_t)depth * (size_t)width * 14 / 2 + 1024;
    while (GVSZ < want && GVSZ < (1u << 24)) GVSZ <<= 1;
    GV_MASK = GVSZ - 1;
    gv_key = malloc(GVSZ * sizeof(uint64_t));
    gv_stamp = calloc(GVSZ, sizeof(uint32_t));
    if (!beam || !nbeam || !cand || !cscore || !cparent || !cmove || !chash || !sel || !bcnt ||
        !cbytes || !sbytes || !nodes || !pmoves || !ht_key || !ht_val || !ht_stamp ||
        !gv_key || !gv_stamp)
        die("out of memory");
    if (verbose) fprintf(stderr, "visited slots %zu\n", GVSZ);

    char *line = NULL;
    size_t cap = 0;
    int lineno = 0;
    while ((lineno < maxlines) && getline(&line, &cap, fi) > 0) {
        lineno++;
        char *p = line;
        while (*p && *p != '\n') p++;
        *p = 0;
        if (line[0] == 0) continue;
        char *id = line;
        char *t1 = strchr(line, '\t');
        if (!t1) die("bad input line");
        *t1 = 0;
        char *s0 = t1 + 1;
        char *t2 = strchr(s0, '\t');
        if (!t2) die("bad input line");
        *t2 = 0;
        char *s1 = t2 + 1;

        State st;
        st.w0.n = st.w1.n = 0;
        char *q = s0;
        while (*q) {
            int v = (int)strtol(q, &q, 10);
            if (*q == ',') q++;
            if (st.w0.n < MAXL) st.w0.a[st.w0.n++] = (int8_t)v;
        }
        q = s1;
        while (*q) {
            int v = (int)strtol(q, &q, 10);
            if (*q == ',') q++;
            if (st.w1.n < MAXL) st.w1.a[st.w1.n++] = (int8_t)v;
        }
        reduce_word(&st.w0);
        reduce_word(&st.w1);

        struct timespec ts0, ts1, tw0, tw1;
        clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &ts0);
        clock_gettime(CLOCK_MONOTONIC, &tw0);

        int found = 0, goal_level = -1, goal_parent = -1, goal_move = -1;
        int8_t sufbuf[8];
        int suflen = 0;
        long states = 0;
        int floor_tot = st.w0.n + st.w1.n;
        nodes[0].parent = -1;
        nodes[0].score = score_state(&st);
        nodes[0].move = -1;
        beam[0] = st;
        int bn = 1;
        int l0 = nosuffix ? -2 : suffix_for(&st, sufbuf);
        if (l0 == 0) { found = 1; goal_level = 0; suflen = 0; }
        else if (l0 > 0) { found = 1; goal_level = 0; suflen = l0; }
        ht_gen++;
        gv_gen++;
        gv_visit(hash_bytes(cbytes, state_bytes(&st, cbytes)));

        for (int d = 1; d <= depth && !found; d++) {
            int ncand = 0;
            ht_gen++;
            int start = rot ? (d * 3) % 14 : 0;
            for (int i = 0; i < bn && !found; i++) {
                for (int k = 0; k < 14; k++) {
                    int m = (start + k) % 14;
                    State *o = &cand[ncand];
                    if (!apply_move(&beam[i], m, o)) continue;
                    int tot = o->w0.n + o->w1.n;
                    if (tot == 0) continue;
                    if (tot < floor_tot) floor_tot = tot;
                    int lg = nosuffix
                        ? ((o->w0.n == 1 && o->w0.a[0] == 1 && o->w1.n == 1 && o->w1.a[0] == 2) ? 0 : -1)
                        : suffix_for(o, sufbuf);
                    if (lg >= 0) {
                        found = 1; goal_level = d; goal_parent = i; goal_move = m; suflen = lg;
                        break;
                    }
                    int nb = canon ? canon_state(o, cbytes) : state_bytes(o, cbytes);
                    uint64_t h = hash_bytes(cbytes, nb);
                    if (visited != 1 || canon) {
                        if (!ht_is_new(h, ncand, canon, cand, o, sbytes)) continue;
                    }
                    if (visited == 1) {
                        if (!gv_visit(h)) continue;
                    } else if (visited == 2) {
                        if (!gv_peek(h)) continue;
                    }
                    cscore[ncand] = score_state(o);
                    cparent[ncand] = i;
                    cmove[ncand] = (int8_t)m;
                    chash[ncand] = h;
                    ncand++;
                    states++;
                }
            }
            if (found) break;
            if (ncand == 0) break;

            memset(bcnt, 0, (size_t)(SCORECAP + 2) * sizeof(int32_t));
            for (int i = 0; i < ncand; i++) {
                int s = cscore[i];
                if (s < 0) s = 0;
                if (s > SCORECAP) s = SCORECAP;
                bcnt[s]++;
            }
            int acc = 0, T = SCORECAP + 1, nlt = 0;
            for (int s = 0; s <= SCORECAP; s++) {
                if (bcnt[s] == 0) continue;
                if (acc + bcnt[s] >= width) { T = s; nlt = acc; break; }
                acc += bcnt[s];
            }
            int fill = 0;
            for (int i = 0; i < ncand; i++) if (cscore[i] < T) sel[fill++] = i;
            int need = width - fill;
            if (need > 0) {
                if (tie) {
                    memset(bcnt2, 0, sizeof(bcnt2));
                    for (int i = 0; i < ncand; i++)
                        if (cscore[i] == T) bcnt2[chash[i] & 255]++;
                    int acc2 = 0, T2 = 256;
                    for (int b = 0; b < 256; b++) {
                        if (bcnt2[b] == 0) continue;
                        if (acc2 + bcnt2[b] >= need) { T2 = b; break; }
                        acc2 += bcnt2[b];
                    }
                    for (int i = 0; i < ncand && need > 0; i++)
                        if (cscore[i] == T && (int)(chash[i] & 255) < T2) { sel[fill++] = i; need--; }
                    for (int i = 0; i < ncand && need > 0; i++)
                        if (cscore[i] == T && (int)(chash[i] & 255) == T2) { sel[fill++] = i; need--; }
                } else {
                    for (int i = 0; i < ncand && need > 0; i++)
                        if (cscore[i] == T) { sel[fill++] = i; need--; }
                }
            }
            if (fill == 0) break;
            for (int j = 0; j < fill; j++) {
                int32_t ci = sel[j];
                nodes[(size_t)d * width + j].parent = cparent[ci];
                nodes[(size_t)d * width + j].score = cscore[ci];
                nodes[(size_t)d * width + j].move = cmove[ci];
                nbeam[j] = cand[ci];
                if (visited == 2) gv_visit(chash[ci]);
            }
            memcpy(beam, nbeam, (size_t)fill * sizeof(State));
            bn = fill;
            if (verbose && (d % 200 == 0))
                fprintf(stderr, "d=%d bn=%d best=%d floor=%d states=%ld\n",
                        d, bn, nodes[(size_t)d * width].score, floor_tot, states);
        }

        int plen = 0;
        if (found && goal_level > 0) {
            int j = goal_parent;
            pmoves[plen++] = (int8_t)goal_move;
            for (int d = goal_level - 1; d >= 1; d--) {
                Node *nd = &nodes[(size_t)d * width + j];
                pmoves[plen++] = nd->move;
                j = nd->parent;
            }
            for (int a = 0, b = plen - 1; a < b; a++, b--) {
                int8_t t = pmoves[a]; pmoves[a] = pmoves[b]; pmoves[b] = t;
            }
        }
        for (int i = 0; i < suflen; i++) pmoves[plen++] = sufbuf[i];

        State cur = st;
        int peak = cur.w0.n + cur.w1.n;
        long work = peak;
        int ok = found ? 1 : 0;
        for (int i = 0; i < plen && ok; i++) {
            State nx;
            if (!apply_move(&cur, pmoves[i], &nx)) { ok = 0; break; }
            cur = nx;
            int tot = cur.w0.n + cur.w1.n;
            if (tot > peak) peak = tot;
            work += tot;
        }
        if (ok && !(cur.w0.n == 1 && cur.w0.a[0] == 1 && cur.w1.n == 1 && cur.w1.a[0] == 2)) ok = 0;

        clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &ts1);
        clock_gettime(CLOCK_MONOTONIC, &tw1);
        double cpu = (double)(ts1.tv_sec - ts0.tv_sec) + 1e-9 * (double)(ts1.tv_nsec - ts0.tv_nsec);
        double wall = (double)(tw1.tv_sec - tw0.tv_sec) + 1e-9 * (double)(tw1.tv_nsec - tw0.tv_nsec);
        fprintf(fo, "%s\t%d\t%d\t%.3f\t%.3f\t%d\t%ld\t%ld\t%d\t", id, ok ? 1 : 0, ok ? plen : 0,
                cpu, wall, peak, ok ? work : -1L, states, floor_tot);
        for (int i = 0; i < plen; i++) fprintf(fo, "%s%d", i ? "," : "", pmoves[i]);
        fputc('\n', fo);
        fflush(fo);
    }
    fclose(fi);
    fclose(fo);
    return 0;
}
