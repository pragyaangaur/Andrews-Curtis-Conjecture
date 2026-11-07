/* beam.c -- member m3, direction C: deep beam over the 14 ac-r2-v1 moves.
 *
 * State: ordered pair (r0, r1) of freely reduced words over letters +-1, +-2.
 * Moves: the 14 numbered moves of ac-r2-v1, from the table in
 *        upstream/competition/tools/verifier/README.md.
 * Score: 4*(|r0|+|r1|) + |ab(r0)|_1 + |ab(r1)|_1.
 * Beam : width W, expand every state by all 14 moves, drop states already
 *        generated in this run (64-bit state hash kept as a 32-bit fingerprint
 *        in an open addressing table), keep the W best by score, ties broken by
 *        the low byte of the state hash.
 * Goal : state is a signed permutation of (x, y); the published shortest
 *        suffix from the verifier README is appended so the path ends on the
 *        exact ordered target [[1],[2]].
 *
 * Usage:
 *   beam --in FILE --out FILE --width W --depth D
 *        [--shard K --of N] [--skip-existing] [--max-seconds S] [--quiet]
 *
 * Input  lines: id<TAB>r0<TAB>r1, comma separated signed integers.
 * Output lines (tab separated, appended, flushed per line):
 *   id<TAB>status<TAB>length<TAB>cpu<TAB>peak<TAB>work<TAB>states<TAB>floor<TAB>moves
 *   status 1 = path found and replayed to [[1],[2]], 0 = no path,
 *          2 = stopped by --max-seconds.
 * With --skip-existing, ids already present in --out are not retried.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXL 2048

typedef struct { int n; int8_t a[MAXL]; } Word;
typedef struct { Word w0, w1; } State;
typedef struct { int32_t parent; int8_t move; } Node;

static void die(const char *m) { fprintf(stderr, "beam: %s\n", m); exit(2); }

static inline void reduce_word(Word *w)
{
    int j = 0;
    const int8_t *a = w->a;
    for (int i = 0; i < w->n; i++) {
        int8_t c = a[i];
        if (j > 0 && (int)a[j - 1] == -((int)c)) j--;
        else w->a[j++] = c;
    }
    w->n = j;
}

static inline void word_inv(const Word *s, Word *o)
{
    int n = s->n;
    o->n = n;
    for (int i = 0; i < n; i++) o->a[i] = (int8_t)(-s->a[n - 1 - i]);
}

static inline int concat(const Word *a, const Word *b, Word *o)
{
    int n = a->n + b->n;
    if (n > MAXL) return 0;
    memcpy(o->a, a->a, (size_t)a->n);
    memcpy(o->a + a->n, b->a, (size_t)b->n);
    o->n = n;
    reduce_word(o);
    return 1;
}

static inline int conj(const Word *w, int g, int eps, Word *o)
{
    int n = w->n + 2;
    if (n > MAXL) return 0;
    o->a[0] = (int8_t)(eps * g);
    memcpy(o->a + 1, w->a, (size_t)w->n);
    o->a[n - 1] = (int8_t)(-eps * g);
    o->n = n;
    reduce_word(o);
    return 1;
}

static int apply_move(const State *s, int m, State *o)
{
    Word t;
    switch (m) {
    case 0: word_inv(&s->w0, &o->w0); o->w1 = s->w1; return 1;
    case 1: o->w0 = s->w0; word_inv(&s->w1, &o->w1); return 1;
    case 2: o->w1 = s->w1; return concat(&s->w0, &s->w1, &o->w0);
    case 3: o->w1 = s->w1; word_inv(&s->w1, &t); return concat(&s->w0, &t, &o->w0);
    case 4: o->w0 = s->w0; return concat(&s->w1, &s->w0, &o->w1);
    case 5: o->w0 = s->w0; word_inv(&s->w0, &t); return concat(&s->w1, &t, &o->w1);
    case 6:  o->w1 = s->w1; return conj(&s->w0, 1,  1, &o->w0);
    case 7:  o->w1 = s->w1; return conj(&s->w0, 1, -1, &o->w0);
    case 8:  o->w1 = s->w1; return conj(&s->w0, 2,  1, &o->w0);
    case 9:  o->w1 = s->w1; return conj(&s->w0, 2, -1, &o->w0);
    case 10: o->w0 = s->w0; return conj(&s->w1, 1,  1, &o->w1);
    case 11: o->w0 = s->w0; return conj(&s->w1, 1, -1, &o->w1);
    case 12: o->w0 = s->w0; return conj(&s->w1, 2,  1, &o->w1);
    case 13: o->w0 = s->w0; return conj(&s->w1, 2, -1, &o->w1);
    }
    return 0;
}

/* published shortest suffixes, verifier README canonicalization_table */
static const int8_t SUF[7][5] = {
    {1,0,0,0,0},        /* (x, y^-1)        */
    {0,0,0,0,0},        /* (x^-1, y)        */
    {0,1,0,0,0},        /* (x^-1, y^-1)     */
    {2,5,2,8,0},        /* (y^-1, x)        */
    {3,4,3,10,0},       /* (y, x^-1)        */
    {2,0,4,3,0},        /* (y^-1, x^-1)     */
    {0,2,5,2,8}         /* (y, x)           */
};
static const int8_t SUFLEN[7] = {1,1,2,4,4,4,5};

/* 0 for the exact target, 1..5 for another signed permutation, -1 otherwise */
static int suffix_for(const State *s, int8_t *out)
{
    if (s->w0.n != 1 || s->w1.n != 1) return -1;
    int a = s->w0.a[0], b = s->w1.a[0];
    int row;
    if (a == 1 && b == 2) return 0;
    else if (a == 1 && b == -2) row = 0;
    else if (a == -1 && b == 2) row = 1;
    else if (a == -1 && b == -2) row = 2;
    else if (a == -2 && b == 1) row = 3;
    else if (a == 2 && b == -1) row = 4;
    else if (a == -2 && b == -1) row = 5;
    else if (a == 2 && b == 1) row = 6;
    else return -1;
    for (int i = 0; i < SUFLEN[row]; i++) out[i] = SUF[row][i];
    return SUFLEN[row];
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
    return 4 * t + ab;
}

static inline uint64_t hash_state(const State *s)
{
    uint64_t h = 1469598103934665603ULL;
    h = (h ^ (uint64_t)(uint32_t)s->w0.n) * 1099511628211ULL;
    for (int i = 0; i < s->w0.n; i++) h = (h ^ (uint64_t)(uint8_t)(s->w0.a[i] + 8)) * 1099511628211ULL;
    h = (h ^ (uint64_t)(uint32_t)s->w1.n) * 1099511628211ULL;
    for (int i = 0; i < s->w1.n; i++) h = (h ^ (uint64_t)(uint8_t)(s->w1.a[i] + 8)) * 1099511628211ULL;
    h ^= h >> 29;
    h *= 0x9E3779B97F4A7C15ULL;
    h ^= h >> 32;
    return h | 1ULL;
}

/* visited set: 32-bit fingerprints, 0 means empty, cleared by generation stamp */
static uint32_t *VKEY;
static uint8_t *VSTAMP;
static uint32_t VGEN;
static size_t VSLOTS, VMASK;
static long VUSED;

static inline int visited_put(uint32_t fp)
{
    size_t i = (size_t)fp & VMASK;
    while (VSTAMP[i] == (uint8_t)VGEN) {
        if (VKEY[i] == fp) return 0;
        i = (i + 1) & VMASK;
    }
    VSTAMP[i] = (uint8_t)VGEN;
    VKEY[i] = fp;
    VUSED++;
    return 1;
}

static int parse_word(const char *s, Word *w)
{
    w->n = 0;
    const char *q = s;
    while (*q) {
        char *e;
        long v = strtol(q, &e, 10);
        if (e == q) break;
        if (w->n >= MAXL) return 0;
        w->a[w->n++] = (int8_t)v;
        q = e;
        if (*q == ',') q++;
    }
    reduce_word(w);
    return 1;
}

static double now_cpu(void)
{
    struct timespec t;
    clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &t);
    return (double)t.tv_sec + 1e-9 * (double)t.tv_nsec;
}

static double now_wall(void)
{
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return (double)t.tv_sec + 1e-9 * (double)t.tv_nsec;
}

int main(int argc, char **argv)
{
    const char *inpath = NULL, *outpath = NULL, *donepath = NULL;
    int width = 200, depth = 6400, skipexisting = 0, quiet = 0;
    int shard = 0, of = 1;
    double maxsec = -1.0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--in") && i + 1 < argc) inpath = argv[++i];
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) outpath = argv[++i];
        else if (!strcmp(argv[i], "--width") && i + 1 < argc) width = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--depth") && i + 1 < argc) depth = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--shard") && i + 1 < argc) shard = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--of") && i + 1 < argc) of = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--max-seconds") && i + 1 < argc) maxsec = atof(argv[++i]);
        else if (!strcmp(argv[i], "--max-states") && i + 1 < argc) VSLOTS = (size_t)atol(argv[++i]);
        else if (!strcmp(argv[i], "--done") && i + 1 < argc) donepath = argv[++i];
        else if (!strcmp(argv[i], "--skip-existing")) skipexisting = 1;
        else if (!strcmp(argv[i], "--quiet")) quiet = 1;
        else die("bad argument");
    }
    if (!inpath || !outpath) die("need --in and --out");
    if (width < 1 || width > 8192 || depth < 0 || depth > 40000) die("bad width or depth");
    if (of < 1 || shard < 0 || shard >= of) die("bad shard");

    if (VSLOTS == 0) VSLOTS = 1u << 25;
    VMASK = VSLOTS - 1;
    VKEY = calloc(VSLOTS, sizeof(uint32_t));
    VSTAMP = calloc(VSLOTS, sizeof(uint8_t));
    if (!VKEY || !VSTAMP) die("out of memory for the visited set");

    FILE *fi = fopen(inpath, "r");
    if (!fi) die("cannot open input");

    char **done = NULL;
    size_t ndone = 0, capdone = 0;
    for (int pass = 0; pass < 2; pass++) {
        FILE *fp = NULL;
        if (pass == 0 && donepath) fp = fopen(donepath, "r");
        else if (pass == 1 && skipexisting) fp = fopen(outpath, "r");
        if (fp) {
            char *l = NULL; size_t c = 0;
            ssize_t got;
            while ((got = getline(&l, &c, fp)) > 0) {
                (void)got;
                char *t = strchr(l, '\t');
                if (!t) continue;
                *t = 0;
                if (ndone == capdone) {
                    capdone = capdone ? capdone * 2 : 256;
                    done = realloc(done, capdone * sizeof(char *));
                    if (!done) die("out of memory");
                }
                done[ndone++] = strdup(l);
            }
            free(l);
            fclose(fp);
        }
    }
    FILE *fo = fopen(outpath, "a");
    if (!fo) die("cannot open output");

    State *beam = malloc((size_t)width * sizeof(State));
    State *nbeam = malloc((size_t)width * sizeof(State));
    size_t ncmax = (size_t)width * 14 + 4;
    State *cand = malloc(ncmax * sizeof(State));
    int32_t *cscore = malloc(ncmax * sizeof(int32_t));
    int32_t *cparent = malloc(ncmax * sizeof(int32_t));
    int8_t *cmove = malloc(ncmax);
    uint32_t *chash = malloc(ncmax * sizeof(uint32_t));
    int32_t *sel = malloc(ncmax * sizeof(int32_t));
    size_t nnode = (size_t)(depth + 2) * (size_t)width + 8;
    Node *nodes = malloc(nnode * sizeof(Node));
    int8_t *pmoves = malloc((size_t)depth + 64);
    if (!beam || !nbeam || !cand || !cscore || !cparent || !cmove || !chash || !sel ||
        !nodes || !pmoves) die("out of memory");
    const int SCORECAP = 4 * MAXL + 64;
    int32_t *bcnt = malloc((size_t)(SCORECAP + 2) * sizeof(int32_t));
    int32_t bcnt2[256];
    if (!bcnt) die("out of memory");

    double wall0 = now_wall();
    long nids_done = 0, nfound = 0;
    char *line = NULL;
    size_t linecap = 0;
    ssize_t got;
    long lineno = -1;
    while ((got = getline(&line, &linecap, fi)) > 0) {
        (void)got;
        lineno++;
        if ((lineno % of) != shard) continue;
        char *p = line;
        while (*p && *p != '\n' && *p != '\r') p++;
        *p = 0;
        if (line[0] == 0) continue;
        char *t1 = strchr(line, '\t');
        if (!t1) continue;
        *t1 = 0;
        char *id = line;
        char *s0 = t1 + 1;
        char *t2 = strchr(s0, '\t');
        if (!t2) continue;
        *t2 = 0;
        char *s1 = t2 + 1;

        int skip = 0;
        for (size_t z = 0; z < ndone && !skip; z++) if (!strcmp(done[z], id)) skip = 1;
        if (skip) continue;

        if (maxsec > 0 && now_wall() - wall0 > maxsec) {
            if (!quiet) fprintf(stderr, "beam: time budget reached after %ld ids\n", nids_done);
            break;
        }

        State st;
        if (!parse_word(s0, &st.w0) || !parse_word(s1, &st.w1)) {
            fprintf(stderr, "beam: bad word %s\n", id);
            continue;
        }

        double c0 = now_cpu();
        int found = 0, goal_level = -1, goal_parent = -1, goal_move = -1, suflen = 0;
        int8_t sufbuf[8];
        long nstates = 0;
        int floor_tot = st.w0.n + st.w1.n;
        int l0 = suffix_for(&st, sufbuf);
        if (l0 >= 0) { found = 1; goal_level = 0; suflen = l0; }
        beam[0] = st;
        int bn = 1;
        nodes[0].parent = -1;
        nodes[0].move = -1;
        memset(VSTAMP, 0, VSLOTS);
        VGEN = 1;
        VUSED = 0;
        visited_put((uint32_t)hash_state(&st));

        for (int d = 1; d <= depth && !found; d++) {
            size_t ncand = 0;
            for (int i = 0; i < bn; i++) {
                for (int m = 0; m < 14; m++) {
                    State *o = &cand[ncand];
                    if (!apply_move(&beam[i], m, o)) continue;
                    int tot = o->w0.n + o->w1.n;
                    if (tot == 0) continue;
                    if (tot < floor_tot) floor_tot = tot;
                    int lg = suffix_for(o, sufbuf);
                    if (lg >= 0) {
                        found = 1; goal_level = d; goal_parent = i; goal_move = m; suflen = lg;
                        break;
                    }
                    uint64_t hh = hash_state(o);
                    if (!visited_put((uint32_t)hh)) continue;
                    cscore[ncand] = score_state(o);
                    cparent[ncand] = i;
                    cmove[ncand] = (int8_t)m;
                    chash[ncand] = (uint32_t)hh;
                    ncand++;
                    nstates++;
                }
                if (found) break;
            }
            if (found) break;
            if (ncand == 0) break;
            if (maxsec > 0 && (d & 63) == 0 && now_wall() - wall0 > maxsec) { goal_level = -2; break; }

            memset(bcnt, 0, (size_t)(SCORECAP + 2) * sizeof(int32_t));
            for (size_t i = 0; i < ncand; i++) {
                int s = cscore[i];
                if (s < 0) s = 0;
                if (s > SCORECAP) s = SCORECAP;
                bcnt[s]++;
            }
            int acc = 0, T = SCORECAP + 1;
            for (int s = 0; s <= SCORECAP; s++) {
                if (bcnt[s] == 0) continue;
                if (acc + bcnt[s] >= width) { T = s; break; }
                acc += bcnt[s];
            }
            int fill = 0;
            for (size_t i = 0; i < ncand; i++) if (cscore[i] < T) sel[fill++] = (int32_t)i;
            int need = width - fill;
            if (need > 0) {
                memset(bcnt2, 0, sizeof(bcnt2));
                for (size_t i = 0; i < ncand; i++)
                    if (cscore[i] == T) bcnt2[chash[i] & 255]++;
                int acc2 = 0, T2 = 256;
                for (int b = 0; b < 256; b++) {
                    if (bcnt2[b] == 0) continue;
                    if (acc2 + bcnt2[b] >= need) { T2 = b; break; }
                    acc2 += bcnt2[b];
                }
                for (size_t i = 0; i < ncand && need > 0; i++)
                    if (cscore[i] == T && (int)(chash[i] & 255) < T2) { sel[fill++] = (int32_t)i; need--; }
                for (size_t i = 0; i < ncand && need > 0; i++)
                    if (cscore[i] == T && (int)(chash[i] & 255) == T2) { sel[fill++] = (int32_t)i; need--; }
            }
            if (fill == 0) break;
            /* parents index the previous level's node block, so shift the node rows */
            for (int j = 0; j < fill; j++) {
                int32_t ci = sel[j];
                Node *nd = &nodes[(size_t)d * (size_t)width + (size_t)j];
                nd->parent = cparent[ci];
                nd->move = cmove[ci];
                nbeam[j] = cand[ci];
            }
            memcpy(beam, nbeam, (size_t)fill * sizeof(State));
            bn = fill;
        }

        int status = found ? 1 : 0;
        int plen = 0;
        if (goal_level == -2) status = 2;
        if (status == 1 && goal_level > 0) {
            pmoves[plen++] = (int8_t)goal_move;
            int j = goal_parent;
            for (int d = goal_level - 1; d >= 1; d--) {
                Node *nd = &nodes[(size_t)d * (size_t)width + (size_t)j];
                pmoves[plen++] = nd->move;
                j = nd->parent;
            }
            for (int a = 0, b = plen - 1; a < b; a++, b--) {
                int8_t t = pmoves[a]; pmoves[a] = pmoves[b]; pmoves[b] = t;
            }
        }
        if (status == 1) for (int i = 0; i < suflen; i++) pmoves[plen++] = sufbuf[i];

        /* replay with the same move function before reporting */
        State cur = st;
        int peak = cur.w0.n + cur.w1.n;
        long work = peak;
        int ok = (status == 1);
        for (int i = 0; i < plen && ok; i++) {
            State nx;
            if (!apply_move(&cur, pmoves[i], &nx)) { ok = 0; break; }
            cur = nx;
            int tot = cur.w0.n + cur.w1.n;
            if (tot > peak) peak = tot;
            work += tot;
        }
        if (ok && !(cur.w0.n == 1 && cur.w0.a[0] == 1 && cur.w1.n == 1 && cur.w1.a[0] == 2)) ok = 0;
        if (status == 1 && !ok) status = 0;

        double cpu = now_cpu() - c0;
        fprintf(fo, "%s\t%d\t%d\t%.4f\t%d\t%ld\t%ld\t%d\t", id, status, status == 1 ? plen : 0,
                cpu, peak, status == 1 ? work : -1L, nstates, floor_tot);
        for (int i = 0; i < plen; i++) fprintf(fo, "%s%d", i ? "," : "", pmoves[i]);
        fputc('\n', fo);
        fflush(fo);
        nids_done++;
        if (status == 1) nfound++;
        if (!quiet && (nids_done % 10) == 0)
            fprintf(stderr, "beam[%d/%d]: %ld ids, %ld found, %.0f wall s\n",
                    shard, of, nids_done, nfound, now_wall() - wall0);
    }
    fclose(fi);
    fclose(fo);
    if (!quiet) fprintf(stderr, "beam[%d/%d]: finished, %ld ids, %ld found, %.0f wall s\n",
                        shard, of, nids_done, nfound, now_wall() - wall0);
    return 0;
}
