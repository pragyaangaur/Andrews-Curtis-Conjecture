#include "core.h"

typedef struct { St s; int key; } Ent;
static int cmp_ent(const void *a, const void *b){
    const Ent *x=a,*y=b;
    if(x->key!=y->key) return x->key<y->key?-1:1;
    return 0;
}

/* greedy first-improvement descent on score_of(.,variant) */
static int descend(St *cur, int variant, int rotmode, int cap, int *bestminp, int *besttotp){
    int sc = score_of(cur,variant);
    for(int it=0; it<2000; it++){
        St cand[8192];
        int n=children(cur,cand,4096,rotmode,cap);
        int bi=-1, bk=sc;
        for(int i=0;i<n;i++){
            int t=tot(&cand[i]); if(t<*besttotp) *besttotp=t;
            int ms=minsing(&cand[i]); if(ms<*bestminp) *bestminp=ms;
            int k=score_of(&cand[i],variant);
            if(k<bk){bk=k;bi=i;}
        }
        if(bi<0) break;
        *cur=cand[bi]; sc=bk;
    }
    return sc;
}

int main(int argc, char **argv){
    const char *mode = argc>1?argv[1]:"bf";
    int p1 = argc>2?atoi(argv[2]):2000;
    int p2 = argc>3?atoi(argv[3]):0;
    int variant = argc>4?atoi(argv[4]):0;
    int rotmode = argc>5?atoi(argv[5]):1;
    int cap = argc>6?atoi(argv[6]):60;
    unsigned seed = argc>7?(unsigned)atoi(argv[7]):12345u;

    char line[8192];
    while(fgets(line,sizeof line,stdin)){
        char *id=strtok(line,"\t\n"); if(!id) continue;
        char *t0=strtok(NULL,"\t\n"); char *t1=strtok(NULL,"\t\n");
        if(!t0||!t1) continue;
        St s0; if(parse_word(t0,&s0.r[0])<0) continue;
        if(parse_word(t1,&s0.r[1])<0) continue;
        int L0=tot(&s0);
        int besttot=L0, bestmin=minsing(&s0); int solved=isperm(&s0);
        size_t visits=0;

        if(!strcmp(mode,"bf")){
            int budget=p1;
            size_t hcap=1; while(hcap < (size_t)budget*(size_t)(rotmode?64:8)+1024) hcap<<=1;
            HSet H; hs_init(&H,hcap);
            size_t heapcap=(size_t)budget*8+256;
            Ent *heap=malloc(heapcap*sizeof(Ent)); size_t hn=0;
            heap[hn].s=s0; heap[hn].key=score_of(&s0,variant); hn++;
            hs_add(&H,&s0,hashst(&s0));
            St *cbuf=malloc(sizeof(St)*8192);
            for(int pops=0; pops<budget && hn>0; pops++){
                Ent top=heap[0]; heap[0]=heap[--hn];
                { size_t i=0; while(1){ size_t l=2*i+1,r=l+1,m=i; int mk=heap[i].key;
                    if(l<hn&&heap[l].key<mk){mk=heap[l].key;m=l;}
                    if(r<hn&&heap[r].key<mk){mk=heap[r].key;m=r;}
                    if(m==i)break; Ent t=heap[i];heap[i]=heap[m];heap[m]=t; i=m; } }
                visits++;
                if(isperm(&top.s)){ solved=1; break; }
                int n=children(&top.s,cbuf,8192,rotmode,cap);
                for(int i=0;i<n;i++){
                    int t=tot(&cbuf[i]); if(t<besttot) besttot=t;
                    int ms=minsing(&cbuf[i]); if(ms<bestmin) bestmin=ms;
                    if(isperm(&cbuf[i])) solved=1;
                    uint64_t hv=hashst(&cbuf[i]);
                    if(hs_add(&H,&cbuf[i],hv)==1 && hn<heapcap){
                        heap[hn].s=cbuf[i]; heap[hn].key=score_of(&cbuf[i],variant); hn++;
                        size_t j=hn-1; while(j>0){ size_t pa=(j-1)/2; if(heap[pa].key<=heap[j].key)break; Ent tt=heap[pa];heap[pa]=heap[j];heap[j]=tt; j=pa; }
                    }
                }
                if(solved) break;
            }
            printf("%s\t%d\t%d\t%d\t%d\t%d\t%zu\n",id,L0,besttot,bestmin,solved,variant,visits);
            hs_free(&H); free(heap); free(cbuf);
        }
        else if(!strcmp(mode,"ils")){
            int iters=p1, burst=p2;
            int bmode = argc>8?atoi(argv[8]):0;   /* 0 uniform, 1 non-decreasing */
            int restart = argc>9?atoi(argv[9]):0; /* restart period, 0 = never */
            srand(seed ^ (unsigned)(hashst(&s0)&0xffffffffu));
            St cur=s0;
            descend(&cur,variant,rotmode,cap,&bestmin,&besttot);
            if(isperm(&cur)) solved=1;
            St gbest=cur;
            St *cbuf=malloc(sizeof(St)*8192);
            for(int it=0; it<iters && !solved; it++){
                St z=gbest;
                if(restart && it>0 && (it%restart)==0) z=s0;
                int k = 1 + (int)(rand()%(unsigned)(burst?burst:1));
                for(int q=0;q<k;q++){
                    int n=children(&z,cbuf,8192,rotmode,cap);
                    if(n==0) break;
                    if(bmode==1){
                        int ct=tot(&z), pick=-1, seen=0;
                        for(int e=0;e<n;e++){ if(tot(&cbuf[e])>=ct){ seen++; if(rand()%seen==0) pick=e; } }
                        if(pick<0) pick=rand()%n;
                        z=cbuf[pick];
                    } else z=cbuf[rand()%n];
                    int t=tot(&z); if(t<besttot) besttot=t;
                    int ms=minsing(&z); if(ms<bestmin) bestmin=ms;
                    if(isperm(&z)){ solved=1; break; }
                }
                if(solved) break;
                int sc=descend(&z,variant,rotmode,cap,&bestmin,&besttot);
                if(minsing(&z)<bestmin) bestmin=minsing(&z);
                if(isperm(&z)) solved=1;
                if(score_of(&gbest,variant) > sc && tot(&z)<=tot(&gbest)) gbest=z;
                else if(tot(&z)<tot(&gbest)) gbest=z;
            }
            printf("%s\t%d\t%d\t%d\t%d\t%d\t%d\n",id,L0,besttot,bestmin,solved,variant,iters);
            free(cbuf);
        }
        else if(!strcmp(mode,"beam")){
            int W=p1, D=p2;
            size_t hcap=1; while(hcap<(size_t)W*(size_t)D*70+1024) hcap<<=1;
            HSet H; hs_init(&H,hcap);
            Ent *cur=malloc(sizeof(Ent)*W), *nxt=malloc(sizeof(Ent)*(size_t)W*(rotmode?200:8)+8192);
            int cn=1; cur[0].s=s0; cur[0].key=score_of(&s0,variant);
            hs_add(&H,&s0,hashst(&s0));
            size_t ncap=(size_t)W*(rotmode?200:8)+8192;
            St *cbuf=malloc(sizeof(St)*8192);
            for(int d=0; d<D && !solved; d++){
                size_t nn=0;
                for(int i=0;i<cn;i++){
                    int n=children(&cur[i].s,cbuf,8192,rotmode,cap);
                    for(int q=0;q<n;q++){
                        int t=tot(&cbuf[q]); if(t<besttot) besttot=t;
                        int ms=minsing(&cbuf[q]); if(ms<bestmin) bestmin=ms;
                        if(isperm(&cbuf[q])) solved=1;
                        uint64_t hv=hashst(&cbuf[q]);
                        if(hs_add(&H,&cbuf[q],hv)==1 && nn<ncap){ nxt[nn].s=cbuf[q]; nxt[nn].key=score_of(&cbuf[q],variant); nn++; }
                    }
                }
                if(nn==0) break;
                qsort(nxt,nn,sizeof(Ent),cmp_ent);
                if(nn>(size_t)W) nn=W;
                memcpy(cur,nxt,sizeof(Ent)*nn); cn=(int)nn;
                if(solved) break;
            }
            printf("%s\t%d\t%d\t%d\t%d\t%zu\n",id,L0,besttot,bestmin,solved,H.cnt);
            hs_free(&H); free(cur); free(nxt); free(cbuf);
        }
        fflush(stdout);
    }
    return 0;
}
