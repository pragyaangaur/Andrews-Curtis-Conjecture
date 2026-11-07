/* Beam from A that stops inside a small ball around B.
 *
 * For an id that no team has solved, path length does not matter: any verified
 * path scores a full point. So instead of searching for the exact 14-move step,
 * which is too deep for breadth first search here, build a small ball around the
 * target and run a beam that only has to reach its rim.
 *
 *   beam2 PAIRS OUT R W S
 * PAIRS: id <TAB> "r0|r1" <TAB> "r0|r1"
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXLEN 64
typedef struct { int16_t l0,l1; int8_t w0[MAXLEN],w1[MAXLEN]; } State;
static const int INVM[14]={0,1,3,2,5,4,7,6,9,8,11,10,13,12};

static int fred(int8_t*w,int n){int t=0;for(int i=0;i<n;i++){int c=w[i];if(t>0&&w[t-1]==-c)t--;else w[t++]=(int8_t)c;}return t;}
static void apply(State*s,int m){
    static const int8_t G[4]={1,-1,2,-2};
    int8_t b[2*MAXLEN];int n;
    if(m==0||m==1){const int8_t*src=m?s->w1:s->w0;int L=m?s->l1:s->l0;
        for(int i=0;i<L;i++)b[i]=(int8_t)(-src[L-1-i]);
        if(m)memcpy(s->w1,b,(size_t)L);else memcpy(s->w0,b,(size_t)L);return;}
    if(m>=2&&m<=5){int t0=(m<=3);const int8_t*x=t0?s->w0:s->w1;int lx=t0?s->l0:s->l1;
        const int8_t*y=t0?s->w1:s->w0;int ly=t0?s->l1:s->l0;
        memcpy(b,x,(size_t)lx);
        if(m==2||m==4)memcpy(b+lx,y,(size_t)ly);
        else for(int i=0;i<ly;i++)b[lx+i]=(int8_t)(-y[ly-1-i]);
        n=fred(b,lx+ly);
        if(t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}else{memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;}
        return;}
    {int g=G[(m-6)%4];int t0=(m<10);const int8_t*x=t0?s->w0:s->w1;int lx=t0?s->l0:s->l1;
     b[0]=(int8_t)g;memcpy(b+1,x,(size_t)lx);b[1+lx]=(int8_t)(-g);
     n=fred(b,lx+2);
     if(t0){memcpy(s->w0,b,(size_t)n);s->l0=(int16_t)n;}else{memcpy(s->w1,b,(size_t)n);s->l1=(int16_t)n;}}
}
static uint64_t hsh(const State*s){uint64_t h=1469598103934665603ULL;
    h=(h^(uint64_t)(uint16_t)s->l0)*1099511628211ULL;h=(h^(uint64_t)(uint16_t)s->l1)*1099511628211ULL;
    for(int i=0;i<s->l0;i++)h=(h^(uint64_t)(uint8_t)(s->w0[i]+3))*1099511628211ULL;
    for(int i=0;i<s->l1;i++)h=(h^(uint64_t)(uint8_t)(s->w1[i]+3))*1099511628211ULL;return h;}

static int parse(const char*s,State*o){
    memset(o,0,sizeof *o);int first=1,n=0;const char*p=s;
    while(*p&&*p!='\t'){while(*p==','||*p==' ')p++;if(!*p||*p=='\t')break;
        if(*p=='|'){if(first){o->l0=(int16_t)n;n=0;first=0;}p++;continue;}
        char*e;long v=strtol(p,&e,10);if(e==p)break;(first?o->w0:o->w1)[n++]=(int8_t)v;p=e;}
    if(first)return 0;o->l1=(int16_t)n;return 1;}

#define BALLMAX 400000
static State *ball; static int nb; static uint64_t *bh; static size_t bm;

int main(int argc,char**argv){
    if(argc<6){fprintf(stderr,"usage: %s PAIRS OUT R W S\n",argv[0]);return 2;}
    int R=atoi(argv[3]),W=atoi(argv[4]),S=atoi(argv[5]);
    ball=malloc(sizeof(State)*BALLMAX); bh=calloc(1<<22,8); bm=(1<<22)-1;
    FILE*fi=fopen(argv[1],"r");if(!fi){perror(argv[1]);return 1;}
    FILE*fo=fopen(argv[2],"w");if(!fo){perror(argv[2]);return 1;}
    typedef struct { State s; int16_t n; int8_t mv[600]; } Node;
    Node *A=malloc(sizeof(Node)*W), *N=malloc(sizeof(Node)*(size_t)W*14);
    long solved=0,tried=0; char line[8192];
    while(fgets(line,sizeof line,fi)){
        char*nl=strchr(line,'\n');if(nl)*nl=0;if(!line[0]||line[0]=='#')continue;
        char*f[3];int nf=0;char*p=line;f[nf++]=p;
        while(*p&&nf<3){if(*p=='\t'){*p=0;f[nf++]=p+1;}p++;}
        if(nf<3)continue;
        State a,b; if(!parse(f[1],&a)||!parse(f[2],&b))continue; tried++;
        nb=0; memset(bh,0,(1<<22)*8);
        State cur[6000],nxt[6000]; int nc=1; cur[0]=b;
        ball[nb++]=b; bh[hsh(&b)&bm]=hsh(&b);
        for(int d=0;d<R;d++){
            int nn=0;
            for(int i=0;i<nc;i++)for(int m=0;m<14;m++){
                State t=cur[i]; apply(&t,m);
                uint64_t h=hsh(&t); size_t j=h&bm; int dup=0;
                while(bh[j]){if(bh[j]==h){dup=1;break;}j=(j+1)&bm;}
                if(dup)continue;
                if(nb<BALLMAX){ball[nb++]=t;bh[j]=h;}
                if(nn<6000)nxt[nn++]=t;
            }
            memcpy(cur,nxt,sizeof(State)*(size_t)nn); nc=nn;
            if(!nc)break;
        }
        int nw=1; A[0].s=a; A[0].n=0;
        int found=0; Node win; win.n=-1;
        for(int s2=0;s2<=S&&!found;s2++){
            int nn=0;
            for(int i=0;i<nw&&!found;i++){
                for(int m=0;m<14;m++){
                    State t=A[i].s; apply(&t,m);
                    uint64_t h=hsh(&t); size_t j=h&bm; int hit=0;
                    while(bh[j]){if(bh[j]==h){hit=1;break;}j=(j+1)&bm;}
                    if(nn<(size_t)W*14){
                        N[nn].s=t; N[nn].n=A[i].n;
                        memcpy(N[nn].mv,A[i].mv,(size_t)A[i].n);
                        N[nn].mv[N[nn].n++]=(int8_t)m;
                    }
                    if(hit){ win=N[nn]; found=1; nn++; break; }
                    nn++;
                }
            }
            if(found)break;
            if(!nn)break;
            for(int i=0;i<nn;i++){
                int bi=i;
                for(int j2=i+1;j2<nn&&j2<i+64;j2++)
                    if(N[j2].s.l0+N[j2].s.l1<N[bi].s.l0+N[bi].s.l1)bi=j2;
                Node tmp=N[i];N[i]=N[bi];N[bi]=tmp;
            }
            int keep=nn<W?nn:W;
            for(int i=0;i<keep;i++)A[i]=N[i];
            nw=keep;
        }
        if(found && win.n>0){
            fprintf(fo,"%s\t%d\t",f[0],win.n);
            for(int i=0;i<win.n;i++)fprintf(fo,"%d%s",(int)win.mv[i],i+1==win.n?"\n":" ");
            solved++;
        } else {
            fprintf(fo,"%s\t-1\n",f[0]);
        }
        fflush(fo);
    }
    fclose(fi);fclose(fo);
    fprintf(stderr,"beam2: tried %ld solved %ld\n",tried,solved);
    return 0;
}
