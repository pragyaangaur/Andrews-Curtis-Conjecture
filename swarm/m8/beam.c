/* beam.c -- my own ac-r2-v1 beam search (member m8, direction C).
 *
 * Move semantics written from the verifier README table only; nothing from
 * acc/ is read, copied or consulted.
 *
 * state = (r0, r1): ordered pair of freely reduced words over 1=x,-1=x^-1,2=y,-2=y^-1.
 * target = ((1),(2)).
 *
 * usage: beam <instances> <width> <maxdepth> <variant> <ms_per_instance>
 * instance line: id<TAB>ints<TAB>ints   (further fields ignored)
 * output: id found pathlen starttot besttot gens ms moves
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXL 120
#define MAXNODES (4u*1024u*1024u)
#define HASHBITS 23
#define HASHSZ (1u<<HASHBITS)

typedef struct { int8_t a[MAXL]; int16_t n; } Word;
typedef struct { Word r[2]; } State;
typedef struct { int32_t parent; int8_t move; } Node;

static Node *nodes;
static int32_t nnodes = 0;
static uint64_t *visited;
static int32_t *usedlist;
static int64_t nused = 0;
static State  *cands;
static int64_t *candscore;
static int32_t *candparent;
static int8_t  *candmove;
static int32_t *candidx;
static int32_t ncand = 0;
static State *beam;
static int32_t *beamnode;

static const int INV[14] = {0,1,3,2,5,4,7,6,9,8,11,10,13,12};
static const int CONJG[14] = {0,0,0,0,0,0, 1,-1,2,-2, 1,-1,2,-2};

static int red(const int8_t *src, int n, int8_t *dst) {
    int k = 0;
    for (int i = 0; i < n; i++) {
        int8_t a = src[i];
        if (k > 0 && dst[k-1] == (int8_t)(-a)) k--;
        else dst[k++] = a;
    }
    return k;
}

static int apply(const State *in, int m, State *out) {
    int8_t buf[2*MAXL+4];
    int n0, n1, bl, k;
    switch (m) {
    case 0:
        n0 = in->r[0].n;
        for (int i = 0; i < n0; i++) out->r[0].a[i] = (int8_t)(-in->r[0].a[n0-1-i]);
        out->r[0].n = n0; out->r[1] = in->r[1]; return 1;
    case 1:
        n1 = in->r[1].n;
        for (int i = 0; i < n1; i++) out->r[1].a[i] = (int8_t)(-in->r[1].a[n1-1-i]);
        out->r[1].n = n1; out->r[0] = in->r[0]; return 1;
    case 2: case 3:
        n0 = in->r[0].n; n1 = in->r[1].n;
        if (n0 + n1 > MAXL) return 0;
        memcpy(buf, in->r[0].a, n0);
        if (m == 2) memcpy(buf+n0, in->r[1].a, n1);
        else for (int i = 0; i < n1; i++) buf[n0+i] = (int8_t)(-in->r[1].a[n1-1-i]);
        bl = n0+n1; k = red(buf, bl, out->r[0].a); out->r[0].n = k; out->r[1] = in->r[1]; return 1;
    case 4: case 5:
        n0 = in->r[0].n; n1 = in->r[1].n;
        if (n0 + n1 > MAXL) return 0;
        memcpy(buf, in->r[1].a, n1);
        if (m == 4) memcpy(buf+n1, in->r[0].a, n0);
        else for (int i = 0; i < n0; i++) buf[n1+i] = (int8_t)(-in->r[0].a[n0-1-i]);
        bl = n0+n1; k = red(buf, bl, out->r[1].a); out->r[1].n = k; out->r[0] = in->r[0]; return 1;
    default: {
        int g = CONJG[m];
        int idx = (m <= 9) ? 0 : 1;
        int n = in->r[idx].n;
        if (n + 2 > MAXL) return 0;
        buf[0] = (int8_t)g;
        memcpy(buf+1, in->r[idx].a, n);
        buf[n+1] = (int8_t)(-g);
        bl = n+2;
        k = red(buf, bl, out->r[idx].a); out->r[idx].n = k;
        out->r[1-idx] = in->r[1-idx]; return 1; }
    }
}

static inline uint64_t hstate(const State *s) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < 2; i++) {
        int n = s->r[i].n; const int8_t *p = s->r[i].a;
        for (int j = 0; j < n; j++) { h ^= (uint64_t)(uint8_t)p[j]; h *= 1099511628211ULL; }
        h *= 1099511628211ULL;   /* letters are never 0: separator */
    }
    h ^= h >> 33; h *= 0xff51afd7ed558ccdULL; h ^= h >> 29;
    return h ? h : 1;
}

static int hit_visited(uint64_t h) {
    uint32_t i = (uint32_t)(h >> (64-HASHBITS));
    for (int t = 0; t < 64; t++) {
        uint64_t v = visited[i];
        if (v == h) return 1;
        if (v == 0) { visited[i] = h; if (nused < HASHSZ) usedlist[nused++] = (int32_t)i; return 0; }
        i = (i+1) & (HASHSZ-1);
    }
    return 1;
}

static void clear_visited(void) {
    for (int64_t k = 0; k < nused; k++) visited[usedlist[k]] = 0;
    nused = 0;
}

static inline int is_target(const State *s) {
    return s->r[0].n == 1 && s->r[0].a[0] == 1 && s->r[1].n == 1 && s->r[1].a[0] == 2;
}

/* README canonicalization_table: 8 signed permutations of (x,y) and suffixes to T */
static const int8_t PFIN[8][2] = {{1,2},{1,-2},{-1,2},{-1,-2},{-2,1},{2,-1},{-2,-1},{2,1}};
static const int PSPATH[8][5] = {{0,0,0,0,0},{1,0,0,0,0},{0,0,0,0,0},{0,1,0,0,0},
                                 {2,5,2,8,0},{3,4,3,10,0},{2,0,4,3,0},{0,2,5,2,8}};
static const int PSLEN[8] = {0,1,1,2,4,4,4,5};
static int perm_finish(const State *s) {
    if (s->r[0].n != 1 || s->r[1].n != 1) return -1;
    for (int k = 0; k < 8; k++)
        if (s->r[0].a[0] == PFIN[k][0] && s->r[1].a[0] == PFIN[k][1]) return k;
    return -1;
}

static int variant = 0;
static int64_t score_of(const State *s) {
    int l0 = s->r[0].n, l1 = s->r[1].n;
    int tot = l0 + l1, mx = l0 > l1 ? l0 : l1;
    switch (variant) {
    case 0: return tot;
    case 1: return (int64_t)tot*4 + mx;
    case 2: {
        int64_t t = tot;
        if (l0 == 1) t -= 2;
        if (l1 == 1) t -= 2;
        return t*4 + mx; }
    case 3: {
        int ab = 0;
        for (int i = 0; i < 2; i++) {
            int ex = 0, ey = 0;
            for (int j = 0; j < s->r[i].n; j++) {
                int8_t a = s->r[i].a[j];
                if (a == 1) ex++; else if (a == -1) ex--; else if (a == 2) ey++; else ey--;
            }
            ab += (ex<0?-ex:ex) + (ey<0?-ey:ey);
        }
        return (int64_t)tot*4 + ab; }
    case 4: return (int64_t)tot*4 + (int64_t)l0*l0 + (int64_t)l1*l1;
    default: return tot;
    }
}

static int cmp_cand(const void *A, const void *B) {
    int32_t ia = *(const int32_t*)A, ib = *(const int32_t*)B;
    int64_t sa = candscore[ia], sb = candscore[ib];
    if (sa != sb) return sa < sb ? -1 : 1;
    return ia < ib ? -1 : 1;
}

static int init_state(const char *line, char *id, State *s) {
    const char *cp = strchr(line, '\t');
    if (!cp) return 0;
    int L = (int)(cp - line);
    if (L > 40) L = 40;
    memcpy(id, line, L); id[L] = 0;
    const char *p = cp + 1;
    for (int i = 0; i < 2; i++) {
        int8_t buf[MAXL]; int n = 0;
        while (*p && *p != '\t' && *p != '\n') {
            char *e; long v = strtol(p, &e, 10);
            if (e == p) break;
            if (n < MAXL) buf[n++] = (int8_t)v;
            p = e; if (*p == ',') p++;
        }
        s->r[i].n = red(buf, n, s->r[i].a);
        if (!*p) break;
        p++;
    }
    return 1;
}

static int64_t ms_since(struct timespec *t0) {
    struct timespec t1; clock_gettime(CLOCK_MONOTONIC, &t1);
    return (int64_t)(t1.tv_sec - t0->tv_sec)*1000 + (t1.tv_nsec - t0->tv_nsec)/1000000;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s instances width maxdepth variant ms\n", argv[0]); return 2; }
    const char *inf = argv[1];
    int width = atoi(argv[2]), maxdepth = atoi(argv[3]);
    variant = atoi(argv[4]);
    int64_t msbudget = atoll(argv[5]);
    int noisebits = (argc > 6) ? atoi(argv[6]) : 0;
    int vmode = (argc > 7) ? atoi(argv[7]) : 0;
    int64_t noisescale = (int64_t)1 << noisebits;

    nodes = malloc(sizeof(Node)*MAXNODES);
    visited = calloc(HASHSZ, sizeof(uint64_t));
    usedlist = malloc(sizeof(int32_t)*HASHSZ);
    int maxcand = width*14 + 16;
    cands = malloc(sizeof(State)*(size_t)maxcand);
    candscore = malloc(sizeof(int64_t)*(size_t)maxcand);
    candparent = malloc(sizeof(int32_t)*(size_t)maxcand);
    candmove = malloc(sizeof(int8_t)*(size_t)maxcand);
    candidx = malloc(sizeof(int32_t)*(size_t)maxcand);
    beam = malloc(sizeof(State)*(size_t)width);
    beamnode = malloc(sizeof(int32_t)*(size_t)width);
    int8_t *path = malloc(maxdepth + 16);
    if (!nodes || !visited || !cands || !beam || !path) { fprintf(stderr, "oom\n"); return 3; }

    FILE *f = fopen(inf, "r");
    if (!f) { perror("open"); return 4; }
    static char line[1<<20];
    while (fgets(line, sizeof line, f)) {
        char id[64]; State s0;
        if (!init_state(line, id, &s0)) continue;
        struct timespec t0; clock_gettime(CLOCK_MONOTONIC, &t0);
        clear_visited();
        nnodes = 0;
        int found = -1;          /* -1 no find, else suffix-table index */
        int foundlen = 0, foundfrom = -1;
        int starttot = s0.r[0].n + s0.r[1].n, besttot = starttot;
        long long gen = 0;
        int nb = 1;
        beam[0] = s0; beamnode[0] = -1;
        hit_visited(hstate(&s0));
        for (int d = 0; d < maxdepth && found == -1; d++) {
            if (ms_since(&t0) > msbudget) break;
            if (vmode == 1 && d > 0) clear_visited();  /* dedupe within level only */
            ncand = 0;
            for (int i = 0; i < nb; i++) {
                int lastmove = (beamnode[i] >= 0) ? nodes[beamnode[i]].move : -1;
                for (int m = 0; m < 14; m++) {
                    if (lastmove >= 0 && m == INV[lastmove]) continue;
                    if (ncand >= maxcand) break;
                    State o;
                    if (!apply(&beam[i], m, &o)) continue;
                    uint64_t h = hstate(&o);
                    if (hit_visited(h)) continue;
                    cands[ncand] = o;
                    candscore[ncand] = score_of(&o)*noisescale
                        + (noisebits ? (int64_t)((h >> 40) & (uint64_t)(noisescale-1)) : 0);
                    candparent[ncand] = beamnode[i];
                    candmove[ncand] = (int8_t)m;
                    ncand++;
                    gen++;
                }
            }
            if (ncand == 0) break;
            for (int j = 0; j < ncand; j++) candidx[j] = j;
            qsort(candidx, ncand, sizeof(int32_t), cmp_cand);
            int keep = ncand < width ? ncand : width;
            if (nnodes + keep >= (int32_t)MAXNODES) keep = (int32_t)MAXNODES - nnodes;
            if (keep <= 0) break;
            for (int j = 0; j < keep; j++) {
                int c = candidx[j];
                int tot = cands[c].r[0].n + cands[c].r[1].n;
                if (tot < besttot) besttot = tot;
                nodes[nnodes].parent = candparent[c];
                nodes[nnodes].move = candmove[c];
                beam[j] = cands[c];
                beamnode[j] = nnodes;
                nnodes++;
            }
            nb = keep;
            for (int j = 0; j < nb; j++) {
                if (is_target(&beam[j])) { found = 0; foundlen = d+1; foundfrom = j; break; }
                int pk = perm_finish(&beam[j]);
                if (pk >= 0) { found = pk; foundlen = d+1 + PSLEN[pk]; foundfrom = j; break; }
            }
        }
        int64_t el = ms_since(&t0);
        if (foundfrom >= 0) {
            int L0 = foundlen - PSLEN[found];
            int32_t nd = beamnode[foundfrom];
            for (int i = L0-1; i >= 0; i--) { path[i] = nodes[nd].move; nd = nodes[nd].parent; }
            for (int i = 0; i < PSLEN[found]; i++) path[L0+i] = (int8_t)PSPATH[found][i];
            printf("%s\t1\t%d\t%d\t%d\t%lld\t%lld\t", id, foundlen, starttot, besttot, gen, (long long)el);
            for (int i = 0; i < foundlen; i++) printf("%d,", path[i]);
            printf("\n");
        } else {
            printf("%s\t0\t0\t%d\t%d\t%lld\t%lld\t\n", id, starttot, besttot, gen, (long long)el);
        }
        fflush(stdout);
    }
    return 0;
}
