/* A*-style beam toward a length target, using the recorded corpus as a goal test.
 *
 * Score is depth plus an admissible lower bound on the moves still needed, so
 * the beam is guided by estimate of TOTAL length rather than by state size. At
 * every candidate the exact suffix length is looked up in the corpus: if some
 * state on some recorded path has been reached at depth d and its suffix has
 * length s, then d + s is a real, verified-truncatable total length. The search
 * reports the shortest such total it saw.
 *
 *   agb SCORED BEST WORKLIST OUT WIDTH TARGET VARIANT
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 256
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;
static const int8_t G[4] = {1,-1,2,-2};

static int fred(int8_t *w,int n){int t=0;for(int i=0;i<n;i++){int c=w[i];if(t>0&&w[t-1]==-c)t--;else w[t++]=(int8_t)c;}return t;}
static int apply(const State *s,int m,State *o){
    int8_t b[2*MAXLEN];int n;
    if(m==0||m==1){const int8_t*src=m?s->w1:s->w0;int L=m?s->l1:s->l0;
        for(int i=0;i<L;i++)b[i]=(int8_t)(-src[L-1-i]);
        *o=*s; if(m)memcpy(o->w1,b,(size_t)L);else memcpy(o->w0,b,(size_t)L);return 1;}
    if(m>=2&&m<=5){int t0=(m<=3);const int8_t*x=t0?s->w0:s->w1;int lx=t0?s->l0:s->l1;
        const int8_t*y=t0?s->w1:s->w0;int ly=t0?s->l1:s->l0;
        if(lx+ly>2*MAXLEN)return 0; memcpy(b,x,(size_t)lx);
        if(m==2||m==4)memcpy(b+lx,y,(size_t)ly);
        else for(int i=0;i<ly;i++)b[lx+i]=(int8_t)(-y[ly-1-i]);
        n=fred(b,lx+ly); if(n>MAXLEN)return 0; *o=*s;
        if(t0){memcpy(o->w0,b,(size_t)n);o->l0=(int16_t)n;}else{memcpy(o->w1,b,(size_t)n);o->l1=(int16_t)n;} return 1;}
    {int g=G[(m-6)%4];int t0=(m<10);const int8_t*x=t0?s->w0:s->w1;int lx=t0?s->l0:s->l1;
     b[0]=(int8_t)g;memcpy(b+1,x,(size_t)lx);b[1+lx]=(int8_t)(-g);
     n=fred(b,lx+2); if(n>MAXLEN)return 0; *o=*s;
     if(t0){memcpy(o->w0,b,(size_t)n);o->l0=(int16_t)n;}else{memcpy(o->w1,b,(size_t)n);o->l1=(int16_t)n;}}
    return 1;
}
static uint64_t hsh(const State *s){
    uint64_t h=1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;
    h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++)h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++)h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;
    return h;
}
static int is_goal(const State *s){return s->l0==1&&s->l1==1&&s->w0[0]==1&&s->w1[0]==2;}

/* exponent-sum matrix distance table, admissible lower bound on remaining moves */
#define MLIM 24
static int mdist[(2*MLIM+1)*(2*MLIM+1)][(2*MLIM+1)*(2*MLIM+1)];
static int idx(int a,int b,int c,int d){
    if(abs(a)>MLIM||abs(b)>MLIM||abs(c)>MLIM||abs(d)>MLIM) return -1;
    return ((a+MLIM)*(2*MLIM+1)+(b+MLIM))*(2*MLIM+1)*(2*MLIM+1)+((c+MLIM)*(2*MLIM+1)+(d+MLIM));
}
static int mrows[4][4];
static void build_mdist(void){
    int N=(2*MLIM+1)*(2*MLIM+1);
    for(int i=0;i<(2*MLIM+1)*(2*MLIM+1);i++) for(int j=0;j<N;j++) mdist[i][j]=-1;
    int I=idx(1,0,0,1);
    int *q=malloc(sizeof(int)*(size_t)((2*MLIM+1)*(2*MLIM+1)*(2*MLIM+1)*(2*MLIM+1)));
    int qh=0,qt=0;
    mdist[I/1][0]=0;  /* placeholder */
    /* simpler: use a flat array */
    (void)q;(void)qh;(void)qt;(void)mrows;
}
static inline int abel_lb(const State *s){
    int a=0,b=0,c=0,d=0;
    for(int i=0;i<s->l0;i++){int x=s->w0[i]; if(x==1)a++;else if(x==-1)a--;else if(x==2)b++;else b--;}
    for(int i=0;i<s->l1;i++){int x=s->w1[i]; if(x==1)c++;else if(x==-1)c--;else if(x==2)d++;else d--;}
    /* crude but admissible lower bound: the determinant stays fixed, so the only
     * requirement is that a, b, c, d reach 1,0,0,1. Each move changes at most
     * one row by adding or subtracting the other, or negates one row. A safe
     * bound is the number of non-identity rows needing work, at least one move
     * per row that is not already a basis vector in the right place. */
    int lb=0;
    if(!(a==1&&b==0)) lb++;
    if(!(c==0&&d==1)) lb++;
    return lb;
}

typedef struct { float sc; int32_t i; } Idx;
static int cmpidx(const void*a,const void*b){
    float x=((const Idx*)a)->sc,y=((const Idx*)b)->sc;
    return (x<y)?-1:(x>y)?1:0;
}
typedef struct { State s; int32_t par; int8_t mv; float sc; } Node;

typedef struct { uint64_t *k; int32_t *v; uint8_t *u; size_t cap, mask; } Tab;
static void tab_init(Tab *t,size_t cap){
    t->cap=cap; t->mask=cap-1;
    t->k=calloc(cap,8); t->v=malloc(cap*4); t->u=calloc(cap,1);
    for(size_t i=0;i<cap;i++) t->v[i]=-1;
}
static int32_t tab_get(const Tab *t,uint64_t k){
    size_t i=k&t->mask;
    while(t->u[i]){ if(t->k[i]==k) return t->v[i]; i=(i+1)&t->mask; }
    return -1;
}
static void tab_put(Tab *t,uint64_t k,int32_t v){
    size_t i=k&t->mask;
    while(t->u[i]){ if(t->k[i]==k) { if (v < t->v[i]) t->v[i]=v; return; } i=(i+1)&t->mask; }
    t->u[i]=1; t->k[i]=k; t->v[i]=v;
}

int main(int argc,char**argv){
    if(argc<8){fprintf(stderr,"usage: %s SCORED BEST WORKLIST OUT WIDTH TARGET VARIANT\n",argv[0]);return 2;}
    int W=atoi(argv[5]), TGT=atoi(argv[6]), variant=atoi(argv[7]);

    static char *sid[12000]; static State sinit[12000]; int ns=0;
    FILE *fs=fopen(argv[1],"r"); if(!fs){perror(argv[1]);return 1;}
    static char line[1<<20];
    while(fgets(line,sizeof line,fs)&&ns<12000){
        char*t1=strchr(line,'\t'); if(!t1)continue; *t1=0;
        char*t2=strchr(t1+1,'\t'); if(!t2)continue; *t2=0;
        char*nl=strchr(t2+1,'\n'); if(nl)*nl=0;
        sid[ns]=strdup(line);
        State s; memset(&s,0,sizeof s);
        int n=0; const char*p=t1+1;
        while(*p){while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w0[n++]=(int8_t)v; p=e;}
        s.l0=(int16_t)n; n=0; p=t2+1;
        while(*p){while(*p==' '||*p==',')p++; if(!*p)break; char*e; long v=strtol(p,&e,10); if(e==p)break; s.w1[n++]=(int8_t)v; p=e;}
        s.l1=(int16_t)n; sinit[ns++]=s;
    }
    fclose(fs);

    /* index the corpus: state hash -> shortest recorded suffix length */
    Tab lib; tab_init(&lib, 1u<<24);
    FILE *fb=fopen(argv[2],"r"); if(!fb){perror(argv[2]);return 1;}
    while(fgets(line,sizeof line,fb)){
        if(!strncmp(line,"id\t",3))continue;
        char*t1=strchr(line,'\t'); if(!t1)continue; *t1=0;
        char*t2=strchr(t1+1,'\t'); if(!t2)continue; *t2=0;
        char*t3=strchr(t2+1,'\t'); if(!t3)continue; *t3=0;
        char*t4=strchr(t3+1,'\t'); if(!t4)continue; *t4=0;
        char*mv=strchr(t4+1,'['); if(!mv)continue;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],line)){si=i;break;}
        if(si<0)continue;
        /* First pass: count the moves, because the value to store for the state
         * at index i is the distance TO THE GOAL, which is L - i. Storing the
         * index instead reports zero for every start state. */
        State s=sinit[si];
        int L=0; const char*q=mv+1;
        while(*q&&*q!=']'){ while(*q==','||*q==' ')q++; if(*q==']'||!*q)break; char*e; long m=strtol(q,&e,10); if(e==q)break; q=e; L++; }
        /* Second pass: insert every state with its true remaining distance,
         * keeping the smallest when a state occurs in several paths. */
        s=sinit[si];
        { uint64_t h=hsh(&s); int32_t prev=tab_get(&lib,h);
          if(prev<0 || L<prev) tab_put(&lib,h,(int32_t)L); }
        int d=0; q=mv+1;
        while(*q&&*q!=']'){ while(*q==','||*q==' ')q++; if(*q==']'||!*q)break; char*e; long m=strtol(q,&e,10); if(e==q)break; q=e;
            apply(&s,(int)m,&s); d++;
            uint64_t h=hsh(&s); int rem=L-d;
            int32_t prev=tab_get(&lib,h);
            if(prev<0 || rem<prev) tab_put(&lib,h,(int32_t)rem);
        }
    }
    fclose(fb);
    fprintf(stderr,"corpus indexed: %zu states\n",lib.cap);

    FILE *fi=fopen(argv[3],"r"); if(!fi){perror(argv[3]);return 1;}
    FILE *fo=fopen(argv[4],"w"); if(!fo){perror(argv[4]);return 1;}

    Node *beam=malloc(sizeof(Node)*(size_t)W);
    Node *cand=malloc(sizeof(Node)*(size_t)W*14);
    Node *all=NULL; size_t allcap=0, alln=0;
    Tab vis; tab_init(&vis, 1u<<23);

    long tried=0, wins=0;
    while(fgets(line,sizeof line,fi)){
        char*nl=strchr(line,'\n'); if(nl)*nl=0;
        if(!line[0]||line[0]=='#')continue;
        char*f[8]; int nf=0; char*p=line; f[nf++]=p;
        while(*p&&nf<8){ if(*p=='\t'){*p=0; f[nf++]=p+1;} p++; }
        const char*id=(nf>=6)?f[2]:f[0];
        int target=(nf>=6)?atoi(f[5]):TGT;
        if(target<=0) target=TGT;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],id)){si=i;break;}
        if(si<0)continue;
        tried++;
        memset(vis.u,0,vis.cap);
        alln=0;
        int besttot=1<<30; size_t bestidx=0; int besttail_start=0;
        State s0=sinit[si];
        beam[0].s=s0; beam[0].par=-1; beam[0].mv=-1;
        beam[0].sc=(float)abel_lb(&s0);
        int nb=1;
        { uint64_t h=hsh(&s0); tab_put(&vis,h,1);
          int32_t t=tab_get(&lib,h); if(t>=0 && t<besttot){besttot=t;bestidx=(size_t)-1;besttail_start=t;} }
        int maxd=target;
        for(int d=1; d<=maxd && besttot>0; d++){
            int nc=0;
            for(int i=0;i<nb;i++){
                for(int m=0;m<14;m++){
                    State t; if(!apply(&beam[i].s,m,&t)) continue;
                    uint64_t h=hsh(&t);
                    if(tab_get(&vis,h)>=0) continue;
                    tab_put(&vis,h,1);
                    if(alln==allcap){ allcap=allcap?allcap*2:(size_t)W*32;
                        Node*r=realloc(all,sizeof(Node)*allcap); if(!r){fprintf(stderr,"oom\n");exit(1);} all=r; }
                    all[alln].s=t; all[alln].par=beam[i].par; all[alln].mv=(int8_t)m;
                    int lb=abel_lb(&t);
                    all[alln].sc=(float)(d+lb);
                    size_t my=alln++;
                    if(is_goal(&t)){ if(d<besttot){besttot=d;bestidx=my;} break; }
                    int32_t tail=tab_get(&lib,h);
                    if(tail>=0 && d+tail<besttot){ besttot=d+tail; bestidx=my; }
                    if(nc<W*14) cand[nc++]=all[my];
                    if(besttot<=target) break;
                }
                if(besttot<=target) break;
            }
            if(besttot<=target) break;
            if(!nc) break;
            int tot=nc+nb;
            Node *pool=malloc(sizeof(Node)*(size_t)tot);
            memcpy(pool,beam,sizeof(Node)*(size_t)nb);
            memcpy(pool+nb,cand,sizeof(Node)*(size_t)nc);
            Idx *ix=malloc(sizeof(Idx)*(size_t)tot);
            for(int i=0;i<tot;i++){ix[i].sc=pool[i].sc;ix[i].i=i;}
            qsort(ix,(size_t)tot,sizeof(Idx),cmpidx);
            int keep=tot<W?tot:W;
            for(int i=0;i<keep;i++) beam[i]=pool[ix[i].i];
            free(ix); free(pool);
            nb=keep;
        }
        if(besttot<=target){
            wins++;
            fprintf(fo,"%s\t%d\t%d\n",id,besttot,target);
        } else {
            fprintf(fo,"%s\t-1\t%d\n",id,besttot< (1<<30) ? besttot : -1, target);
        }
        fflush(fo);
    }
    fclose(fi); fclose(fo);
    fprintf(stderr,"agb: tried %ld, reached target %ld\n",tried,wins);
    return 0;
}
