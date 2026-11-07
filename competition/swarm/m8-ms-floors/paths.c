/* Path-producing search in the abstract AC graph (see core.h).
 * Mode bf: best-first by score, budget = pops.
 * Prints id, L0, depth, solved, abstract path, visits.
 * Abstract path step = "i,sign,s,t" separated by ';'.
 */
#include "core.h"

typedef struct { int key; int idx; } HEnt;
static St *P_st; static int *P_par; static int *P_code; static int pool_n=0, pool_cap=0;

static int *ht=NULL; static uint64_t *hv=NULL; static int htcap=0;
static void pool_init(int cap){
    pool_cap=cap; pool_n=0;
    P_st=malloc(sizeof(St)*(size_t)cap); P_par=malloc(sizeof(int)*(size_t)cap); P_code=malloc(sizeof(int)*(size_t)cap);
    if(!P_st||!P_par||!P_code){fprintf(stderr,"oom\n");exit(2);}
}
static void ht_init(int cap){ htcap=cap; ht=calloc(cap,sizeof(int)); hv=calloc(cap,sizeof(uint64_t));
    for(int i=0;i<cap;i++) ht[i]=-1; }
static int pool_add(const St *s,int par,int code){
    uint64_t h=hashst(s);
    int i=(int)(h&(uint64_t)(htcap-1));
    while(ht[i]>=0){ if(hv[i]==h && steq(&P_st[ht[i]],s)) return ht[i]; i=(i+1)&(htcap-1); }
    if(pool_n>=pool_cap) return -2;
    int id=pool_n++;
    P_st[id]=*s; P_par[id]=par; P_code[id]=code;
    ht[i]=id; hv[i]=h;
    return id;
}

static int children_codes(const St *s, St *out, int *codes, int maxout, int rotmode, int cap){
    int n=0;
    for(int i=0;i<2;i++){
        const Word *A=&s->r[i], *B=&s->r[1-i];
        int a=A->n, b=B->n;
        if(a==0||b==0) continue;
        int as=rotmode?a:1, bs=rotmode?b:1;
        for(int sign=1; sign>=-1; sign-=2)
        for(int si=0; si<as; si++)
        for(int ti=0; ti<bs; ti++){
            Word t; mkprod(A,si,B,ti,sign,&t);
            St o=*s; o.r[i]=t;
            if(cap && tot(&o)>cap) continue;
            if(n<maxout){ out[n]=o; codes[n]=((i*2+(sign<0?1:0))*MAXLEN+si)*MAXLEN+ti; n++; }
        }
    }
    return n;
}

static void emit(const char *cid,int L0,int idx,int solved,int visits){
    int n=0; int c=idx; int pathm[20000]; 
    while(P_par[c]>=0 && n<20000){ pathm[n++]=P_code[c]; c=P_par[c]; }
    printf("%s\t%d\t%d\t%d\t",cid,L0,n,solved);
    for(int i=n-1;i>=0;i--){
        int code=pathm[i]; int t=code%MAXLEN; code/=MAXLEN; int si=code%MAXLEN; code/=MAXLEN;
        int sg=code%2; int ii=code/2;
        printf("%d,%d,%d,%d%s",ii,sg?-1:1,si,t, i?";":"");
    }
    printf("\t%d\n",visits);
}

int main(int argc,char**argv){
    const char *mode=argc>1?argv[1]:"bf";
    int budget=argc>2?atoi(argv[2]):2000;
    int variant=argc>3?atoi(argv[3]):0;
    int rotmode=argc>4?atoi(argv[4]):1;
    int cap=argc>5?atoi(argv[5]):60;
    char line[8192];
    while(fgets(line,sizeof line,stdin)){
        char *id=strtok(line,"\t\n"); if(!id) continue;
        char *t0=strtok(NULL,"\t\n"); char *t1=strtok(NULL,"\t\n");
        if(!t0||!t1) continue;
        St s0; if(parse_word(t0,&s0.r[0])<0) continue;
        if(parse_word(t1,&s0.r[1])<0) continue;
        int L0=tot(&s0);
        int hcap=1; while(hcap<budget*10) hcap<<=1;
        pool_init(hcap); ht_init(hcap*2);
        HEnt *heap=malloc(sizeof(HEnt)*(size_t)(budget*8+256)); int hn=0;
        St *cbuf=malloc(sizeof(St)*8192); int *ccode=malloc(sizeof(int)*8192);
        int r=pool_add(&s0,-1,0);
        heap[hn].key=score_of(&s0,variant); heap[hn].idx=r; hn++;
        int solved=0, sol=-1;
        for(int pops=0;pops<budget&&hn>0;pops++){
            HEnt top=heap[0]; heap[0]=heap[--hn];
            { int i=0; while(1){ int l=2*i+1,rr=l+1,m=i,mk=heap[i].key;
                if(l<hn&&heap[l].key<mk){mk=heap[l].key;m=l;}
                if(rr<hn&&heap[rr].key<mk){mk=heap[rr].key;m=rr;}
                if(m==i)break; HEnt t=heap[i];heap[i]=heap[m];heap[m]=t; i=m; } }
            if(isperm(&P_st[top.idx])){ solved=1; sol=top.idx; break; }
            int n=children_codes(&P_st[top.idx],cbuf,ccode,8192,rotmode,cap);
            for(int i=0;i<n;i++){
                int id2=pool_add(&cbuf[i],top.idx,ccode[i]);
                if(id2>=0 && id2!=top.idx && hn<(int)(budget*8+256)){
                    heap[hn].key=score_of(&cbuf[i],variant); heap[hn].idx=id2; hn++;
                    int j=hn-1; while(j>0){ int pa=(j-1)/2; if(heap[pa].key<=heap[j].key)break; HEnt t=heap[pa];heap[pa]=heap[j];heap[j]=t; j=pa; }
                }
            }
        }
        emit(id,L0,solved?sol:0,solved,pool_n);
        fflush(stdout);
        free(heap); free(cbuf); free(ccode); free(P_st); free(P_par); free(P_code); free(ht); free(hv);
    }
    return 0;
}
