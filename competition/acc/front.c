/* Exhaustive forward prefix plus corpus suffix.
 *
 * Breadth first search from the presentation to a fixed radius, checked at every
 * state against an index of every state on every recorded path. If a reached
 * state lies on a recorded path at position p of a path of length L, then the
 * prefix followed by that path's tail from p is a complete solution of length
 * depth + (L - p). Taking the minimum over the whole ball is exhaustive: it
 * covers every solution of the form "any prefix of length at most R, then a
 * recorded tail".
 *
 *   front SCORED BEST WORKLIST OUT RADIUS
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 256
typedef struct { int16_t l0, l1; int8_t w0[MAXLEN], w1[MAXLEN]; } State;
static const int8_t G[4] = {1,-1,2,-2};

static int fred(int8_t*w,int n){int t=0;for(int i=0;i<n;i++){int c=w[i];if(t>0&&w[t-1]==-c)t--;else w[t++]=(int8_t)c;}return t;}
static int apply(const State*s,int m,State*o){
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
static uint64_t hsh(const State*s){
    uint64_t h=1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;
    h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++)h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++)h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;
    return h;
}
static int is_goal(const State*s){return s->l0==1&&s->l1==1&&s->w0[0]==1&&s->w1[0]==2;}

/* corpus index: hash -> (remaining, path, pos) */
typedef struct { uint64_t k; int32_t rem; int32_t path; int32_t pos; uint8_t u; } Ent;
static Ent *ct; static size_t cmask;
static void cput(uint64_t h,int32_t rem,int32_t path,int32_t pos){
    size_t i=h&cmask;
    while(ct[i].u){ if(ct[i].k==h){ if(rem<ct[i].rem){ct[i].rem=rem;ct[i].path=path;ct[i].pos=pos;} return; } i=(i+1)&cmask; }
    ct[i].u=1; ct[i].k=h; ct[i].rem=rem; ct[i].path=path; ct[i].pos=pos;
}
static int cget(uint64_t h,int32_t*rem,int32_t*path,int32_t*pos){
    size_t i=h&cmask;
    while(ct[i].u){ if(ct[i].k==h){*rem=ct[i].rem;*path=ct[i].path;*pos=ct[i].pos;return 1;} i=(i+1)&cmask; }
    return 0;
}

int main(int argc,char**argv){
    if(argc<6){fprintf(stderr,"usage: %s SCORED BEST WORKLIST OUT RADIUS\n",argv[0]);return 2;}
    int R=atoi(argv[5]);

    static char *sid[12000]; static State sinit[12000]; int ns=0;
    FILE*fs=fopen(argv[1],"r"); if(!fs){perror(argv[1]);return 1;}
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

    /* store corpus paths compactly */
    int np=0; static int32_t plen[12000]; static int8_t *pmv[12000]; static int32_t pstart[12000];
    FILE*fb=fopen(argv[2],"r"); if(!fb){perror(argv[2]);return 1;}
    size_t capc=1u<<25; ct=calloc(capc,sizeof(Ent)); cmask=capc-1;
    while(fgets(line,sizeof line,fb)){
        if(!strncmp(line,"id\t",3))continue;
        char*t1=strchr(line,'\t'); if(!t1)continue; *t1=0;
        char*t2=strchr(t1+1,'\t'); if(!t2)continue; *t2=0;
        char*t3=strchr(t2+1,'\t'); if(!t3)continue; *t3=0;
        char*t4=strchr(t3+1,'\t'); if(!t4)continue; *t4=0;
        char*mv=strchr(t4+1,'['); if(!mv)continue;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],line)){si=i;break;}
        if(si<0)continue;
        if(np>=12000)break;
        int8_t *buf=malloc(20000); int n=0; const char*q=mv+1;
        while(*q&&*q!=']'){ while(*q==','||*q==' ')q++; if(*q==']'||!*q)break; char*e; long m=strtol(q,&e,10); if(e==q)break; buf[n++]=(int8_t)m; q=e; }
        pmv[np]=buf; plen[np]=n; pstart[np]=si;
        State s=sinit[si];
        cput(hsh(&s), n, np, 0);
        for(int i=0;i<n;i++){ apply(&s,buf[i],&s); cput(hsh(&s), n-i-1, np, i+1); }
        np++;
    }
    fclose(fb);
    fprintf(stderr,"corpus: %d paths indexed\n",np);

    FILE*fi=fopen(argv[3],"r"); if(!fi){perror(argv[3]);return 1;}
    FILE*fo=fopen(argv[4],"w"); if(!fo){perror(argv[4]);return 1;}

    size_t vcap=1u<<23; Ent *vt=calloc(vcap,sizeof(Ent)); size_t vmask=vcap-1;
    static int8_t vmv[1u<<23]; static int32_t vpar[1u<<23];
    State *cur=malloc(sizeof(State)*4000000);
    int32_t *curi=malloc(sizeof(int32_t)*4000000);
    State *nxt=malloc(sizeof(State)*4000000);
    int32_t *nxti=malloc(sizeof(int32_t)*4000000);

    long tried=0, wins=0;
    while(fgets(line,sizeof line,fi)){
        char*nl=strchr(line,'\n'); if(nl)*nl=0;
        if(!line[0]||line[0]=='#')continue;
        char*f[8]; int nf=0; char*p=line; f[nf++]=p;
        while(*p&&nf<8){ if(*p=='\t'){*p=0; f[nf++]=p+1;} p++; }
        const char*id=(nf>=6)?f[2]:f[0];
        int target=(nf>=6)?atoi(f[5]):-1;
        int si=-1; for(int i=0;i<ns;i++) if(!strcmp(sid[i],id)){si=i;break;}
        if(si<0)continue;
        tried++;
        memset(vt,0,vcap*sizeof(Ent));
        int besttot=1<<30, besttail=0, bestidx=-1;
        State s0=sinit[si];
        { uint64_t h=hsh(&s0); size_t j=h&vmask;
          while(vt[j].u){j=(j+1)&vmask;} vt[j].u=1; vt[j].k=h; vt[j].path=-1;
          int32_t rem,pth,pos; if(cget(h,&rem,&pth,&pos)&&rem<besttot){besttot=rem;besttail=pth;bestidx=-2;} }
        if(is_goal(&s0)){besttot=0;bestidx=-2;}
        cur[0]=s0; curi[0]=-1; int nc=1;
        for(int d=1; d<=R && besttot>(target>0?target:0); d++){
            int nn=0;
            for(int i=0;i<nc;i++){
                for(int m=0;m<14;m++){
                    State t; if(!apply(&cur[i],m,&t)) continue;
                    uint64_t h=hsh(&t); size_t j=h&vmask;
                    int dup=0;
                    while(vt[j].u){ if(vt[j].k==h){dup=1;break;} j=(j+1)&vmask; }
                    if(dup)continue;
                    vt[j].u=1; vt[j].k=h; vt[j].path=curi[i];
                    if(nn<(int)4e6){ nxt[nn]=t; nxti[nn]=nn; vmv[nn]=(int8_t)m; vpar[nn]=curi[i]; }
                    nn++;
                    if(is_goal(&t)){ if(d<besttot){besttot=d;bestidx=-3;} }
                    int32_t rem,pth,pos;
                    if(cget(h,&rem,&pth,&pos) && d+rem<besttot){ besttot=d+rem; besttail=pth; }
                }
            }
            memcpy(cur,nxt,sizeof(State)*(size_t)(nn<4000000?nn:4000000));
            for(int i=0;i<nn&&i<4000000;i++) curi[i]=i;
            nc=nn<4000000?nn:4000000;
            if(!nc)break;
        }
        if(target>0 && besttot<=target){ wins++; fprintf(fo,"%s\t%d\t%d\tWIN\n",id,besttot,target); }
        else fprintf(fo,"%s\t%d\t%d\t-\n",id,besttot<(1<<30)?besttot:-1,target);
        fflush(fo);
    }
    fclose(fi); fclose(fo);
    fprintf(stderr,"front: tried %ld, reached target %ld\n",tried,wins);
    return 0;
}
