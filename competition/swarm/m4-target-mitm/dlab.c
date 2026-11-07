/* dlab.c -- direction D lab, swarm smw3oz0yy / m4.
 *
 * Target-side meet in the middle.  Backwards-to-target information is
 * harvested from the 3426 stored paths of runs/best.tsv: every state on
 * every stored path carries a known suffix of real ac-r2-v1 moves that
 * reaches the exact target (x, y).  Those states are id independent, so a
 * forward beam on any other presentation can stop the moment it lands on
 * one of them, and prefix + stored suffix is a path to the target.
 *
 * Modes:
 *   build    build the library, print statistics
 *   splice   shorten a stored path when a state on it has a shorter
 *            library suffix
 *   beam     forward beam on a list of ids, terminating on a library hit
 *
 * Moves follow upstream/competition/tools/verifier/core.py exactly.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define NM 14
#define SLOT 1024
#define PEAKMAX 9000              /* bytes per beam state slot */

static const int GENS[4] = {1, -1, 2, -2};

static double now_cpu(void) {
    struct timespec ts;
    clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &ts);
    return (double)ts.tv_sec + 1e-9 * (double)ts.tv_nsec;
}

static void die(const char *msg) { fprintf(stderr, "fatal: %s\n", msg); exit(2); }

/* ------------------------------------------------------------------ */
/* state byte layout: [u16 l0][u16 l1][i8 w0 l0][i8 w1 l1]           */
static inline int st_l(const uint8_t *p, int which) {
    return which == 0 ? (p[0] | (p[1] << 8)) : (p[2] | (p[3] << 8));
}
static inline const int8_t *st_w(const uint8_t *p, int which) {
    return (const int8_t *)(p + 4) + (which ? st_l(p, 0) : 0);
}
static inline int st_total(const uint8_t *p) { return st_l(p, 0) + st_l(p, 1); }
static inline void st_set_len(uint8_t *p, int l0, int l1) {
    p[0] = (uint8_t)(l0 & 0xff); p[1] = (uint8_t)(l0 >> 8);
    p[2] = (uint8_t)(l1 & 0xff); p[3] = (uint8_t)(l1 >> 8);
}

static int red_concat(int8_t *out, const int8_t *a, int la, const int8_t *b, int lb) {
    int n = 0;
    for (int i = 0; i < la; i++) {
        if (n && out[n - 1] == -a[i]) n--; else out[n++] = a[i];
    }
    for (int i = 0; i < lb; i++) {
        if (n && out[n - 1] == -b[i]) n--; else out[n++] = b[i];
    }
    return n;
}

static int8_t tmpa[32768], tmpb[32768];

static void apply_move(const uint8_t *p, int m, uint8_t *out) {
    const int8_t *w0 = st_w(p, 0), *w1 = st_w(p, 1);
    int l0 = st_l(p, 0), l1 = st_l(p, 1);
    switch (m) {
    case 0:
        for (int i = 0; i < l0; i++) tmpa[i] = (int8_t)(-w0[l0 - 1 - i]);
        st_set_len(out, l0, l1);
        memcpy(out + 4, tmpa, l0);
        memcpy(out + 4 + l0, w1, l1);
        return;
    case 1:
        for (int i = 0; i < l1; i++) tmpa[i] = (int8_t)(-w1[l1 - 1 - i]);
        st_set_len(out, l0, l1);
        memcpy(out + 4, w0, l0);
        memcpy(out + 4 + l0, tmpa, l1);
        return;
    case 2: {
        int n = red_concat(tmpa, w0, l0, w1, l1);
        st_set_len(out, n, l1);
        memcpy(out + 4, tmpa, n);
        memcpy(out + 4 + n, w1, l1);
        return; }
    case 3: {
        for (int i = 0; i < l1; i++) tmpb[i] = (int8_t)(-w1[l1 - 1 - i]);
        int n = red_concat(tmpa, w0, l0, tmpb, l1);
        st_set_len(out, n, l1);
        memcpy(out + 4, tmpa, n);
        memcpy(out + 4 + n, w1, l1);
        return; }
    case 4: {
        int n = red_concat(tmpa, w1, l1, w0, l0);
        st_set_len(out, l0, n);
        memcpy(out + 4, w0, l0);
        memcpy(out + 4 + l0, tmpa, n);
        return; }
    case 5: {
        for (int i = 0; i < l0; i++) tmpb[i] = (int8_t)(-w0[l0 - 1 - i]);
        int n = red_concat(tmpa, w1, l1, tmpb, l0);
        st_set_len(out, l0, n);
        memcpy(out + 4, w0, l0);
        memcpy(out + 4 + l0, tmpa, n);
        return; }
    default:
        break;
    }
    if (m >= 6 && m <= 9) {
        int g = GENS[m - 6];
        tmpb[0] = (int8_t)g;
        int n = red_concat(tmpa, tmpb, 1, w0, l0);
        tmpb[0] = (int8_t)(-g);
        n = red_concat(tmpa, tmpa, n, tmpb, 1);
        st_set_len(out, n, l1);
        memcpy(out + 4, tmpa, n);
        memcpy(out + 4 + n, w1, l1);
        return;
    }
    int g = GENS[m - 10];
    tmpb[0] = (int8_t)g;
    int n = red_concat(tmpa, tmpb, 1, w1, l1);
    tmpb[0] = (int8_t)(-g);
    n = red_concat(tmpa, tmpa, n, tmpb, 1);
    st_set_len(out, l0, n);
    memcpy(out + 4, w0, l0);
    memcpy(out + 4 + l0, tmpa, n);
}

static const int SUF_LEN[8] = {0, 1, 1, 2, 4, 4, 4, 5};
static const int SUF[8][5] = {
    {0}, {1}, {0}, {0, 1}, {2, 5, 2, 8}, {3, 4, 3, 10}, {2, 0, 4, 3}, {0, 2, 5, 2, 8}
};
static int canon_index(const uint8_t *p) {
    if (st_l(p, 0) != 1 || st_l(p, 1) != 1) return -1;
    int a = st_w(p, 0)[0], b = st_w(p, 1)[0];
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

static inline uint64_t hash_st(const uint8_t *p) {
    int n = 4 + st_l(p, 0) + st_l(p, 1);
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
    h ^= h >> 29; h *= 0xbf58476d1ce4e5b9ULL; h ^= h >> 32;
    return h ? h : 1;
}

/* abelianised length: sum over relators of |#x - #x^-1| + |#y - #y^-1| */
static long abelian_len(const uint8_t *p) {
    long v = 0;
    for (int which = 0; which < 2; which++) {
        const int8_t *w = st_w(p, which);
        int l = st_l(p, which);
        long a = 0, b = 0;
        for (int i = 0; i < l; i++) {
            int c = w[i];
            if (c == 1) a++; else if (c == -1) a--; else if (c == 2) b++; else b--;
        }
        if (a < 0) a = -a;
        if (b < 0) b = -b;
        v += a + b;
    }
    return v;
}

/* ------------------------------------------------------------------ */
static char (*init_id)[32]; static uint8_t **init_st; static int n_inits;
static int8_t *mv_all; static size_t mv_len, mv_cap;
static uint32_t *path_start, *path_len; static char (*path_id)[32]; static int n_paths, path_cap;
static int grow_library = 0;
static int score_variant = 0;
static int lib_added_paths = 0;

static uint8_t *init_state_of(const char *id) {
    /* linear scan is fine for 10k entries and a few thousand lookups */
    for (int i = 0; i < n_inits; i++)
        if (strcmp(init_id[i], id) == 0) return init_st[i];
    return NULL;
}

static void load_inits(const char *fn) {
    FILE *f = fopen(fn, "r");
    if (!f) die(fn);
    char line[1 << 16];
    int cap = 16384;
    init_id = malloc(32 * cap); init_st = malloc(sizeof(uint8_t *) * cap);
    n_inits = 0;
    while (fgets(line, sizeof line, f)) {
        char *t1 = strchr(line, '\t'); if (!t1) continue;
        *t1 = 0;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue;
        *t2 = 0;
        static int8_t w0[32768], w1[32768];
        int l0 = 0, l1 = 0;
        for (char *q = strtok(t1 + 1, ",\n"); q; q = strtok(NULL, ",\n")) w0[l0++] = (int8_t)atoi(q);
        for (char *q = strtok(t2 + 1, ",\n"); q; q = strtok(NULL, ",\n")) w1[l1++] = (int8_t)atoi(q);
        uint8_t *st = malloc(4 + l0 + l1);
        st_set_len(st, l0, l1);
        memcpy(st + 4, w0, l0); memcpy(st + 4 + l0, w1, l1);
        if (n_inits == cap) {
            cap *= 2;
            init_id = realloc(init_id, 32 * cap);
            init_st = realloc(init_st, sizeof(uint8_t *) * cap);
        }
        strncpy(init_id[n_inits], line, 31); init_id[n_inits][31] = 0;
        init_st[n_inits] = st; n_inits++;
    }
    fclose(f);
}

static void mv_push(int8_t m) {
    if (mv_len == mv_cap) {
        mv_cap = mv_cap ? mv_cap * 2 : (1 << 20);
        mv_all = realloc(mv_all, mv_cap);
    }
    mv_all[mv_len++] = m;
}

static void load_paths(const char *fn) {
    FILE *f = fopen(fn, "r");
    if (!f) die(fn);
    static char line[1 << 23];
    if (!fgets(line, sizeof line, f)) die("empty best.tsv");
    int cap = 4096;
    path_start = malloc(sizeof(uint32_t) * cap);
    path_len = malloc(sizeof(uint32_t) * cap);
    path_id = malloc(32 * cap);
    path_cap = cap;
    n_paths = 0;
    while (fgets(line, sizeof line, f)) {
        char *t1 = strchr(line, '\t'); if (!t1) continue;
        *t1 = 0;
        char *t2 = strchr(t1 + 1, '\t'); if (!t2) continue;
        char *t3 = strchr(t2 + 1, '\t'); if (!t3) continue;
        char *t4 = strchr(t3 + 1, '\t'); if (!t4) continue;
        char *br = strchr(t4 + 1, '['); if (!br) continue;
        if (n_paths == path_cap) {
            path_cap *= 2;
            path_start = realloc(path_start, sizeof(uint32_t) * path_cap);
            path_len = realloc(path_len, sizeof(uint32_t) * path_cap);
            path_id = realloc(path_id, 32 * path_cap);
        }
        strncpy(path_id[n_paths], line, 31); path_id[n_paths][31] = 0;
        path_start[n_paths] = (uint32_t)mv_len;
        int n = 0;
        char *q = br + 1;
        while (*q && *q != ']') {
            while (*q == ' ' || *q == ',' || *q == '\t') q++;
            if (*q == ']' || !*q) break;
            int v = (int)strtol(q, &q, 10);
            mv_push((int8_t)v); n++;
        }
        path_len[n_paths] = (uint32_t)n;
        n_paths++;
    }
    fclose(f);
}

/* ------------------------------------------------------------------ */
/* library                                                            */
static uint8_t *lib_arena; static size_t lib_len, lib_cap;
static uint32_t *lib_off, *lib_path, *lib_pos, *peak_tab;
static int lib_n, lib_max;
static uint32_t *lib_tab; static uint32_t lib_mask, lib_slots;

static void lib_init(void) {
    lib_cap = (size_t)1 << 26;
    lib_arena = malloc(lib_cap);
    lib_max = 1 << 22;
    lib_off = malloc(sizeof(uint32_t) * lib_max);
    lib_path = malloc(sizeof(uint32_t) * lib_max);
    lib_pos = malloc(sizeof(uint32_t) * lib_max);
    peak_tab = malloc(sizeof(uint32_t) * lib_max);
    lib_n = 0;
    lib_slots = 1 << 22;
    lib_mask = lib_slots - 1;
    lib_tab = calloc(lib_slots, sizeof(uint32_t));
}

static int lib_find(const uint8_t *p) {
    uint64_t h = hash_st(p) & lib_mask;
    int n = 4 + st_l(p, 0) + st_l(p, 1);
    for (;;) {
        uint32_t v = lib_tab[h];
        if (v == 0) return -1;
        if (memcmp(lib_arena + lib_off[v - 1], p, n) == 0) return (int)(v - 1);
        h = (h + 1) & lib_mask;
    }
}

static void lib_grow(void) {
    uint32_t ncap = lib_slots * 2;
    uint32_t *nt = calloc(ncap, sizeof(uint32_t));
    for (uint32_t i = 0; i < lib_slots; i++) {
        if (!lib_tab[i]) continue;
        const uint8_t *q = lib_arena + lib_off[lib_tab[i] - 1];
        uint64_t h = hash_st(q) & (ncap - 1);
        while (nt[h]) h = (h + 1) & (ncap - 1);
        nt[h] = lib_tab[i];
    }
    free(lib_tab); lib_tab = nt; lib_slots = ncap; lib_mask = ncap - 1;
}

/* insert keeping the shortest suffix seen for this state */
static void lib_insert(const uint8_t *p, uint32_t pid, uint32_t pos, int pk) {
    int e = lib_find(p);
    if (e >= 0) {
        uint32_t s_new = path_len[pid] - pos, s_old = path_len[lib_path[e]] - lib_pos[e];
        uint32_t k_new = peak_tab[e];
        if (s_new < s_old && (uint32_t)pk <= k_new) { lib_path[e] = pid; lib_pos[e] = pos; peak_tab[e] = pk; }
        return;
    }
    int n = 4 + st_l(p, 0) + st_l(p, 1);
    if (lib_len + (size_t)n > lib_cap) return;
    if (lib_n == lib_max) return;
    lib_off[lib_n] = (uint32_t)lib_len;
    memcpy(lib_arena + lib_len, p, n);
    lib_len += (size_t)n;
    lib_path[lib_n] = pid; lib_pos[lib_n] = pos; peak_tab[lib_n] = (uint32_t)pk;
    if ((uint32_t)(lib_n + 1) * 10 > lib_slots * 7) lib_grow();
    uint64_t h = hash_st(p) & lib_mask;
    while (lib_tab[h]) h = (h + 1) & lib_mask;
    lib_tab[h] = (uint32_t)(lib_n + 1);
    lib_n++;
}

/* register a solved path as a new suffix source and harvest its states */
static void add_path_and_harvest(const char *idstr, const int8_t *moves, int n) {
    if (n_paths == path_cap) {
        path_cap *= 2;
        path_start = realloc(path_start, sizeof(uint32_t) * path_cap);
        path_len = realloc(path_len, sizeof(uint32_t) * path_cap);
        path_id = realloc(path_id, 32 * path_cap);
    }
    strncpy(path_id[n_paths], idstr, 31); path_id[n_paths][31] = 0;
    path_start[n_paths] = (uint32_t)mv_len;
    for (int i = 0; i < n; i++) mv_push(moves[i]);
    path_len[n_paths] = (uint32_t)n;
    uint8_t *st = init_state_of(idstr);
    if (!st) { n_paths++; return; }
    uint8_t cur[32768], nxt[32768];
    int *tot = malloc(sizeof(int) * (n + 1));
    int *peak = malloc(sizeof(int) * (n + 1));
    memcpy(cur, st, 4 + st_l(st, 0) + st_l(st, 1));
    for (int k = 0;; k++) {
        tot[k] = st_total(cur);
        if (k == n) break;
        apply_move(cur, moves[k], nxt);
        memcpy(cur, nxt, 4 + st_l(nxt, 0) + st_l(nxt, 1));
    }
    int pk = tot[n]; peak[n] = pk;
    for (int k = n - 1; k >= 0; k--) { if (tot[k] > pk) pk = tot[k]; peak[k] = pk; }
    memcpy(cur, st, 4 + st_l(st, 0) + st_l(st, 1));
    for (int k = 0;; k++) {
        if (peak[k] <= PEAKMAX) lib_insert(cur, (uint32_t)n_paths, (uint32_t)k, peak[k]);
        if (k == n) break;
        apply_move(cur, moves[k], nxt);
        memcpy(cur, nxt, 4 + st_l(nxt, 0) + st_l(nxt, 1));
    }
    free(tot); free(peak);
    n_paths++;
    lib_added_paths++;
}

/* ------------------------------------------------------------------ */
int main(int argc, char **argv) {
    const char *root = ".", *mode = "build", *idfile = NULL, *outfile = NULL;
    const char *inits_file = NULL, *best_file = NULL;
    int width = 200, depth = 1600, lmax = 64, verbose = 1, capbits = 24;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--root")) root = argv[++i];
        else if (!strcmp(argv[i], "--mode")) mode = argv[++i];
        else if (!strcmp(argv[i], "--ids")) idfile = argv[++i];
        else if (!strcmp(argv[i], "--out")) outfile = argv[++i];
        else if (!strcmp(argv[i], "--width")) width = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--depth")) depth = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--lmax")) lmax = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--capbits")) capbits = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--inits")) inits_file = argv[++i];
        else if (!strcmp(argv[i], "--best")) best_file = argv[++i];
        else if (!strcmp(argv[i], "--quiet")) verbose = 0;
        else if (!strcmp(argv[i], "--v2")) verbose = 2;
        else if (!strcmp(argv[i], "--grow")) grow_library = 1;
        else if (!strcmp(argv[i], "--score")) score_variant = atoi(argv[++i]);
        else die("bad arg");
    }
    char buf[4096], buf2[4096];
    if (inits_file) snprintf(buf, sizeof buf, "%s", inits_file); else snprintf(buf, sizeof buf, "%s/data/scored.in", root);
    load_inits(buf);
    if (best_file) snprintf(buf, sizeof buf, "%s", best_file); else snprintf(buf, sizeof buf, "%s/runs/best.tsv", root);
    load_paths(buf);
    if (verbose) fprintf(stderr, "inits %d paths %d moves %zu\n", n_inits, n_paths, mv_len);

    double t0 = now_cpu();
    lib_init();
    {
        uint8_t cur[32768], nxt[32768];
        int missing = 0, dropped = 0, used = 0;
        size_t maxp = 0;
        for (int i = 0; i < n_paths; i++) if (path_len[i] > maxp) maxp = path_len[i];
        int *tot = malloc(sizeof(int) * (maxp + 1));
        int *peak = malloc(sizeof(int) * (maxp + 1));
        for (int i = 0; i < n_paths; i++) {
            uint8_t *st = init_state_of(path_id[i]);
            if (!st) { missing++; continue; }
            memcpy(cur, st, 4 + st_l(st, 0) + st_l(st, 1));
            for (uint32_t k = 0;; k++) {
                tot[k] = st_total(cur);
                if (k == path_len[i]) break;
                apply_move(cur, mv_all[path_start[i] + k], nxt);
                memcpy(cur, nxt, 4 + st_l(nxt, 0) + st_l(nxt, 1));
            }
            int pk = tot[path_len[i]];
            peak[path_len[i]] = pk;
            for (int k = (int)path_len[i] - 1; k >= 0; k--) {
                if (tot[k] > pk) pk = tot[k];
                peak[k] = pk;
            }
            memcpy(cur, st, 4 + st_l(st, 0) + st_l(st, 1));
            for (uint32_t k = 0;; k++) {
                if (peak[k] <= PEAKMAX) { lib_insert(cur, (uint32_t)i, k, peak[k]); used++; }
                else dropped++;
                if (k == path_len[i]) break;
                apply_move(cur, mv_all[path_start[i] + k], nxt);
                memcpy(cur, nxt, 4 + st_l(nxt, 0) + st_l(nxt, 1));
            }
        }
        free(tot); free(peak);
        if (verbose)
            fprintf(stderr, "library: %d unique states (%zu bytes), %d paths without initial"
                    " state, %d states inserted, %d dropped for peak > %d, %.1f s\n",
                    lib_n, lib_len, missing, used, dropped, PEAKMAX, now_cpu() - t0);
    }
    if (!strcmp(mode, "build")) return 0;

    if (!strcmp(mode, "splice")) {
        FILE *cf = outfile ? fopen(outfile, "w") : stdout;
        if (!cf) die("cannot open out");
        uint8_t cur[32768], nxt[32768];
        int nshort = 0; long saved = 0;
        for (int i = 0; i < n_paths; i++) {
            uint8_t *st = init_state_of(path_id[i]);
            if (!st) continue;
            memcpy(cur, st, 4 + st_l(st, 0) + st_l(st, 1));
            int best = (int)path_len[i], bi = -1;
            for (uint32_t k = 0; k < path_len[i]; k++) {
                int e = lib_find(cur);
                if (e >= 0) {
                    int cand = (int)k + (int)(path_len[lib_path[e]] - lib_pos[e]);
                    if (cand < best) { best = cand; bi = e; }
                }
                apply_move(cur, mv_all[path_start[i] + k], nxt);
                memcpy(cur, nxt, 4 + st_l(nxt, 0) + st_l(nxt, 1));
            }
            if (bi >= 0) {
                nshort++; saved += (long)path_len[i] - best;
                fprintf(cf, "%s\t%d\t%d\t[", path_id[i], best, (int)path_len[i]);
                for (uint32_t k = 0; k < (uint32_t)bi; k++)
                    fprintf(cf, "%s%d", k ? "," : "", mv_all[path_start[i] + k]);
                uint32_t p2 = lib_path[bi], q2 = lib_pos[bi];
                for (uint32_t k = q2; k < path_len[p2]; k++)
                    fprintf(cf, "%s%d", (bi || k > q2) ? "," : "", mv_all[path_start[p2] + k]);
                fputs("]\n", cf);
            }
        }
        if (cf != stdout) fclose(cf);
        if (verbose)
            fprintf(stderr, "splice: %d of %d paths shortened, %ld moves saved, %.1f s\n",
                    nshort, n_paths, saved, now_cpu() - t0);
        return 0;
    }

    if (!strcmp(mode, "beam")) {
        if (!idfile) die("beam needs --ids");
        FILE *f = fopen(idfile, "r");
        if (!f) die(idfile);
        FILE *out = outfile ? fopen(outfile, "w") : stdout;
        if (!out) die("cannot open out");
        uint32_t vslots = 1u << capbits, vmask = vslots - 1;
        uint64_t *vis = calloc(vslots, sizeof(uint64_t));
        if (!vis) die("no memory for visited set");
        size_t maxstates = (size_t)depth * (size_t)width + 16;
        uint32_t *par = malloc(sizeof(uint32_t) * maxstates);
        int8_t *pmv = malloc(maxstates);
        uint8_t *lv = malloc((size_t)width * SLOT);
        uint8_t *nx = malloc((size_t)width * NM * SLOT);
        int *nx_sc = malloc(sizeof(int) * width * NM);
        uint32_t *nx_par = malloc(sizeof(uint32_t) * width * NM);
        int8_t *nx_pmv = malloc(width * NM);
        uint32_t *keep = malloc(sizeof(uint32_t) * width * NM);
        uint32_t *lvl_g = malloc(sizeof(uint32_t) * width);
        int *hist = calloc(16384, sizeof(int));
        int8_t *recon = malloc(1 << 20);
        if (!par || !pmv || !lv || !nx || !nx_sc || !hist || !recon) die("no memory");
        char id[256];
        long tried = 0, goal = 0, libhits = 0, canonhit = 0;
        double tsum = 0;
        int solve_level_last = -1, solve_len_last = -1;
        while (fgets(id, sizeof id, f)) {
            int L = (int)strlen(id);
            while (L && (id[L - 1] == '\n' || id[L - 1] == '\r')) id[--L] = 0;
            if (!L || id[0] == '#') continue;
            uint8_t *st = init_state_of(id);
            if (!st) { fprintf(stderr, "unknown id %s\n", id); continue; }
            tried++;
            double t1 = now_cpu();
            memset(vis, 0, (size_t)vslots * sizeof(uint64_t));
            uint32_t vused = 0;
            size_t nstates = 0;
            int nlev = 1;
            memcpy(lv, st, 4 + st_l(st, 0) + st_l(st, 1));
            par[0] = 0xffffffffu; pmv[0] = -1; nstates = 1; lvl_g[0] = 0;
            {
                uint64_t hv = hash_st(st);
                uint32_t hh = (uint32_t)(hv & vmask);
                while (vis[hh] && vis[hh] != hv) hh = (hh + 1) & vmask;
                if (!vis[hh]) { vis[hh] = hv; vused++; }
            }
            int solved_len = -1, solved_kind = 0, solved_level = -1, solved_extra = -1;
            uint32_t solved_g = 0;
            int level = 0;
            for (level = 0; level < depth; level++) {
                int nn = 0;
                int stop = 0;
                for (int i = 0; i < nlev && !stop; i++) {
                    const uint8_t *base = lv + (size_t)i * SLOT;
                    int ci = canon_index(base);
                    if (ci >= 0) {
                        solved_len = level + SUF_LEN[ci];
                        solved_kind = 2; solved_level = level; solved_g = lvl_g[i];
                        for (int j = 0; j < SUF_LEN[ci]; j++) recon[j] = (int8_t)SUF[ci][j];
                        canonhit++;
                        stop = 1;
                        break;
                    }
                    for (int m = 0; m < NM; m++) {
                        uint8_t *dst = nx + (size_t)nn * SLOT;
                        apply_move(base, m, dst);
                        int tot = st_total(dst);
                        if (tot > 900) continue;
                        uint64_t hv = hash_st(dst);
                        uint32_t hh = (uint32_t)(hv & vmask);
                        int dup = 0;
                        while (vis[hh]) {
                            if (vis[hh] == hv) { dup = 1; break; }
                            hh = (hh + 1) & vmask;
                        }
                        if (dup) continue;
                        vis[hh] = hv;
                        if (++vused * 10 > vslots * 7) {
                            memset(vis, 0, (size_t)vslots * sizeof(uint64_t));
                            vis[hh] = hv; vused = 1;
                        }
                        nx_par[nn] = lvl_g[i];
                        nx_pmv[nn] = (int8_t)m;
                        {
                            int ab = (int)abelian_len(dst);
                            switch (score_variant) {
                            case 0: nx_sc[nn] = 4 * tot + ab; break;
                            case 1: nx_sc[nn] = tot; break;
                            case 2: nx_sc[nn] = ab; break;
                            case 3: nx_sc[nn] = 4 * tot + 2 * ab; break;
                            case 4: nx_sc[nn] = 8 * tot + ab; break;
                            case 5: nx_sc[nn] = 2 * tot + ab; break;
                            default: nx_sc[nn] = 4 * tot + ab; break;
                            }
                        }
                        if (tot <= lmax) {
                            int e = lib_find(dst);
                            if (e >= 0) {
                                solved_len = (level + 1) + (int)(path_len[lib_path[e]] - lib_pos[e]);
                                solved_kind = 1; solved_level = level + 1;
                                solved_g = nx_par[nn]; solved_extra = nx_pmv[nn];
                                int k = 0;
                                uint32_t p2 = lib_path[e], q2 = lib_pos[e];
                                for (uint32_t t = q2; t < path_len[p2]; t++)
                                    recon[k++] = mv_all[path_start[p2] + t];
                                libhits++;
                                if (verbose == 2)
                                    fprintf(stderr, "  hit id %s level %d from %s pos %u suffix %u\n",
                                            id, level + 1, path_id[lib_path[e]], lib_pos[e],
                                            path_len[lib_path[e]] - lib_pos[e]);
                                nn++;
                                stop = 1;
                                break;
                            }
                        }
                        nn++;
                    }
                }
                if (stop) break;
                if (nn == 0) break;
                memset(hist, 0, 16384 * sizeof(int));
                for (int i = 0; i < nn; i++) {
                    int s = nx_sc[i];
                    if (s < 0) s = 0;
                    if (s > 16383) s = 16383;
                    hist[s]++;
                }
                int thr = 0, below = 0, need = width;
                while (thr < 16384 && hist[thr] < need) { need -= hist[thr]; below += hist[thr]; thr++; }
                if (thr >= 16384) { thr = 16383; need = 0; }
                if (below > width) below = width;
                int nk = 0;
                for (int i = 0; i < nn && nk < width; i++) {
                    int s = nx_sc[i];
                    if (s < 0) s = 0;
                    if (s > 16383) s = 16383;
                    if (s < thr) keep[nk++] = (uint32_t)i;
                }
                need = width - nk;
                for (int i = 0; i < nn && need > 0; i++) {
                    int s = nx_sc[i];
                    if (s < 0) s = 0;
                    if (s > 16383) s = 16383;
                    if (s == thr) { keep[nk++] = (uint32_t)i; need--; }
                }
                for (int i = 0; i < nk; i++) {
                    uint32_t ci = keep[i];
                    uint32_t g = (uint32_t)nstates++;
                    par[g] = nx_par[ci];
                    pmv[g] = nx_pmv[ci];
                    memcpy(lv + (size_t)i * SLOT, nx + (size_t)ci * SLOT, SLOT);
                    lvl_g[i] = g;
                }
                nlev = nk;
            }
            if (solved_kind) {
                /* rebuild the prefix from the parent chain of solved_g */
                static int8_t chain[200000];
                int k = 0;
                uint32_t p = solved_g;
                while (par[p] != 0xffffffffu && k < 200000) { chain[k++] = pmv[p]; p = par[p]; }
                /* internal replay: endpoint must be the target and the limits must hold */
                int tailn0 = solved_len - solved_level;
                {
                    static uint8_t s1[32768], s2[32768];
                    memcpy(s1, st, 4 + st_l(st, 0) + st_l(st, 1));
                    long peak = st_total(s1), work = peak;
                    int okp = 1;
                    for (int i = k - 1; i >= 0 && okp; i--) {
                        apply_move(s1, chain[i], s2);
                        memcpy(s1, s2, 4 + st_l(s2, 0) + st_l(s2, 1));
                        long t = st_total(s1);
                        if (t > peak) peak = t;
                        work += t;
                        if (t > 9900 || work > 4900000) okp = 0;
                    }
                    if (solved_extra >= 0 && okp) {
                        apply_move(s1, solved_extra, s2);
                        memcpy(s1, s2, 4 + st_l(s2, 0) + st_l(s2, 1));
                        long t = st_total(s1);
                        if (t > peak) peak = t;
                        work += t;
                        if (t > 9900 || work > 4900000) okp = 0;
                    }
                    for (int i = 0; i < tailn0 && okp; i++) {
                        apply_move(s1, recon[i], s2);
                        memcpy(s1, s2, 4 + st_l(s2, 0) + st_l(s2, 1));
                        long t = st_total(s1);
                        if (t > peak) peak = t;
                        work += t;
                        if (t > 9900 || work > 4900000) okp = 0;
                    }
                    int endok = (st_l(s1, 0) == 1 && st_l(s1, 1) == 1 &&
                                 st_w(s1, 0)[0] == 1 && st_w(s1, 1)[0] == 2);
                    if (!okp || !endok) {
                        fprintf(stderr, "REJECT %s kind %d peak %ld work %ld endok %d k %d tail %d\n",
                                id, solved_kind, peak, work, endok, k, tailn0);
                        solved_kind = 0;
                    } else if (verbose == 2) {
                        fprintf(stderr, "  ok %s kind %d peak %ld work %ld k %d tail %d\n",
                                id, solved_kind, peak, work, k, tailn0);
                    }
                }
                if (!solved_kind) goto nextid;
                goal++;
                static int8_t comp[200000];
                int cn = 0;
                for (int i = k - 1; i >= 0; i--) comp[cn++] = chain[i];
                if (solved_extra >= 0) comp[cn++] = (int8_t)solved_extra;
                int tailn = solved_len - solved_level;
                for (int i = 0; i < tailn; i++) comp[cn++] = recon[i];
                fprintf(out, "%s\t%d\t[", id, cn);
                for (int i = 0; i < cn; i++) fprintf(out, "%s%d", i ? "," : "", comp[i]);
                fputs("]\n", out);
                if (grow_library && cn < 200000) add_path_and_harvest(id, comp, cn);
                solve_level_last = solved_level;
                solve_len_last = cn;
            } else {
                solve_level_last = -1; solve_len_last = -1;
            }
        nextid:;
            tsum += now_cpu() - t1;
            if (verbose)
                fprintf(stderr, "id %s kind %d level %d len %d cpu %.2f\n",
                        id, solved_kind, solve_level_last, solve_len_last, now_cpu() - t1);
        }
        if (verbose)
            fprintf(stderr, "beam: tried %ld solved %ld (library hits %ld, canonical %ld)"
                    " %.1f cpu s, library now %d states from %d added paths\n",
                    tried, goal, libhits, canonhit, tsum, lib_n, lib_added_paths);
        fclose(f);
        if (out != stdout) fclose(out);
        free(recon);
        return 0;
    }
    return 0;
}
