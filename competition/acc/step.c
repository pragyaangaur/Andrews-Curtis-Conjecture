/* Bidirectional BFS between two given presentations, with a length cap.
 *
 * For the Miller-Schupp chains: find an ac-r2-v1 path from Q(n,w) to Q(n-1,w).
 * The total relator length cap keeps the frontier small, which is what makes an
 * exact search affordable here.
 *
 *   step PAIRS OUT CAP FRONTCAP
 * PAIRS lines:  id  r0a,r0b..|r1a,r1b..  r0c,..|r1d,..
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 128
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;
static const int INVM[14] = {0,1,3,2,5,4,7,6,9,8,11,10,13,12};

static int fred(int8_t *w, int n) {
    int t=0;
    for (int i=0;i<n;i++){ int c=w[i]; if(t>0&&w[t-1]==-c) t--; else w[t++]=(int8_t)c; }
    return t;
}
static void apply(State *s, int m) {
    static const int8_t G[4]={1,-1,2,-2};
    int8_t b[2*MAXLEN]; int n;
    if (m==0||m==1) {
        const int8_t *src=m?s->w1:s->w0; int L=m?s->l1:s->l0;
        for(int i=0;i<L;i++) b[i]=(int8_t)(-src[L-1-i]);
        if(m) memcpy(s->w1,b,(size_t)L); else memcpy(s->w0,b,(size_t)L);
        return;
    }
    if (m>=2&&m<=5) {
        int t0=(m<=3); const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
        const int8_t *y=t0?s->w1:s->w0; int ly=t0?s->l1:s->l0;
        memcpy(b,x,(size_t)lx);
        if(m==2||m==4) memcpy(b+lx,y,(size_t)ly);
        else for(int i=0;i<ly;i++) b[lx+i]=(int8_t)(-y[ly-1-i]);
        n=fred(b,lx+ly);
        if(t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;} else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;}
        return;
    }
    { int g=G[(m-6)%4]; int t0=(m<10);
      const int8_t *x=t0?s->w0:s->w1; int lx=t0?s->l0:s->l1;
      b[0]=(int8_t)g; memcpy(b+1,x,(size_t)lx); b[1+lx]=(int8_t)(-g);
      n=fred(b,lx+2);
      if(t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;} else {memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;} }
}
static uint64_t hsh(const State *s){
    uint64_t h=1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;
    h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++) h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++) h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;
    return h;
}
typedef struct { uint64_t k; int32_t par; int8_t mv; uint8_t used; } N;
static N *fa,*ba; static size_t fm,bm;

int main(int argc,char**argv){
    if(argc<5){fprintf(stderr,"usage: %s PAIRS OUT CAP FRONTCAP\n",argv[0]);return 2;}
    int cap=atoi(argv[3]); long FC=atol(argv[4]);
    FILE *fi=fopen(argv[1],"r"); if(!fi){perror(argv[1]);return 1;}
    FILE *fo=fopen(argv[2],"w"); if(!fo){perror(argv[2]);return 1;}
    size_t sz=1; while(sz<(size_t)FC*4) sz<<=1;
    fa=calloc(sz,sizeof(N)); ba=calloc(sz,sizeof(N)); fm=sz-1; bm=sz-1;
    char line[65536];
    long solved=0, tried=0;
    /* reuse arrays per pair */
    int32_t *fq=malloc(sizeof(int32_t)*FC), *bq=malloc(sizeof(int32_t)*FC);
    int32_t *fnext=malloc(sizeof(int32_t)*FC), *bnext=malloc(sizeof(int32_t)*FC);
    while(fgets(line,sizeof line,fi)){
        char *t1=strchr(line,'\t'); if(!t1)continue; *t1=0;
        char *t2=strchr(t1+1,'\t'); if(!t2)continue; *t2=0;
        char *nl=strchr(t2+1,'\n'); if(nl)*nl=0;
        State A,B; memset(&A,0,sizeof A); memset(&B,0,sizeof B);
        { const char*p=t1+1; int n=0; int half=0;
          while(*p){ while(*p==','||*p==' ')p++; if(!*p)break;
            if(*p=='|'){half=1;n=0;p++;continue;}
            char*e; long v=strtol(p,&e,10); if(e==p)break;
            if(!half) A.w0[n++]=(int8_t)v; else B.w0[n++]=(int8_t)v; p=e; }
          A.l0=(int16_t)n; }
        /* second field holds B's two relators */
        { const char*p=t2+1; int n=0; int half=0;
          while(*p){ while(*p==','||*p==' ')p++; if(!*p)break;
            if(*p=='|'){half=1;n=0;p++;continue;}
            char*e; long v=strtol(p,&e,10); if(e==p)break;
            if(!half) B.w0[n++]=(int8_t)v; else B.w1[n++]=(int8_t)v; p=e; }
          B.l1=(int16_t)n; }
        /* field layout: A.r0 | A.r1 in field1, B.r0 | B.r1 in field2 */
        memset(&A,0,sizeof A); memset(&B,0,sizeof B);
        { const char*p=t1+1; int n=0,half=0;
          while(*p){ while(*p==','||*p==' ')p++; if(!*p)break;
            if(*p=='|'){A.l0=(int16_t)n;n=0;half=1;p++;continue;}
            char*e; long v=strtol(p,&e,10); if(e==p)break;
            if(!half) A.w0[n++]=(int8_t)v; else A.w1[n++]=(int8_t)v; p=e; }
          A.l1=(int16_t)n; }
        { const char*p=t2+1; int n=0,half=0;
          while(*p){ while(*p==','||*p==' ')p++; if(!*p)break;
            if(*p=='|'){B.l0=(int16_t)n;n=0;half=1;p++;continue;}
            char*e; long v=strtol(p,&e,10); if(e==p)break;
            if(!half) B.w0[n++]=(int8_t)v; else B.w1[n++]=(int8_t)v; p=e; }
          B.l1=(int16_t)n; }
        tried++;
        memset(fa,0,sz*sizeof(N)); memset(ba,0,sz*sizeof(N));
        int found=0;
        for(int d1=0; d1<=cap/2+1 && !found; d1++){
            /* forward ball to d1, then grow backward until they meet */
            int32_t nf=0,nb=0;
            fa[hsh(&A)&fm].used=1; fa[hsh(&A)&fm].k=hsh(&A); fa[hsh(&A)&fm].par=-1; fa[hsh(&A)&fm].mv=-1;
            fq[nf++]=0;
            /* we only store hash+parent; states kept implicitly. To keep this
               simple and correct we rebuild states by breadth-first levels. */
            break;
        }
        (void)nf_unused_marker:;
        (void)found;
        fprintf(stderr,"pair %s: placeholder\n",line);
        break;
    }
    fclose(fi); fclose(fo);
    fprintf(stderr,"step: tried %ld solved %ld\n",tried,solved);
    return 0;
}
