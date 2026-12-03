// Quotient search: AC moves on pairs of cyclic words modulo Out(F2), inversion, swap.
// letters: a=0 b=1 A=2 B=3 ; inverse = x^2
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <string>
#include <vector>
#include <set>
#include <unordered_map>
#include <algorithm>
#include <fstream>
#include <atomic>
#include <thread>
#include <cstring>
#include <thread>
using namespace std;
typedef basic_string<uint8_t> W;
static inline uint8_t inv1(uint8_t c){return c^2;}
static W fromS(const string&s){W w;for(char c:s){w.push_back(c=='a'?0:c=='b'?1:c=='A'?2:3);}return w;}
static string toS(const W&w){string s;for(auto c:w)s.push_back("abAB"[c]);return s;}
static void cycred(W&w){ // free + cyclic reduction in place
  size_t n=0; for(size_t i=0;i<w.size();i++){ if(n&&w[n-1]==inv1(w[i]))n--; else w[n++]=w[i]; }
  size_t i=0,j=n; while(j-i>=2&&w[i]==inv1(w[j-1])){i++;j--;}
  w=w.substr(i,j-i);
}
static W winv(const W&w){W r(w.rbegin(),w.rend());for(auto&c:r)c^=2;return r;}
// least rotation (Booth)
static int booth(const uint8_t*s,int n){
  int i=0,j=1,k=0;
  while(i<n&&j<n&&k<n){int a=s[(i+k)%n],b=s[(j+k)%n]; if(a==b){k++;continue;} if(a>b)i+=k+1; else j+=k+1; if(i==j)j++; k=0;}
  return min(i,j);
}
static W cmin(const W&w){ // w cyclically reduced
  int n=w.size(); if(n==0)return w;
  int r=booth(w.data(),n); W a(n,0); for(int i=0;i<n;i++)a[i]=w[(r+i)%n];
  W v=winv(w); r=booth(v.data(),n); W b(n,0); for(int i=0;i<n;i++)b[i]=v[(r+i)%n];
  return min(a,b);
}
struct P{W u,v;};
// signed perms: images of a,b
static const uint8_t SPm[8][2]={{0,1},{2,1},{0,3},{2,3},{1,0},{3,0},{1,2},{3,2}};
static W mapsp(const W&w,int s){W r(w.size(),0);for(size_t i=0;i<w.size();i++){uint8_t c=w[i];uint8_t g=SPm[s][c&1];r[i]=(c&2)?inv1(g):g;}return r;}
static W pk(const W&a,const W&b){ // pack sorted pair with separator 9
  const W*x=&a,*y=&b; if(a.size()>b.size()||(a.size()==b.size()&&b<a))swap(x,y);
  W r=*x; r.push_back(9); r+=*y; return r;
}
static W skey(const P&p){ W best; bool f=true;
  for(int s=0;s<8;s++){ W k=pk(cmin(mapsp(p.u,s)),cmin(mapsp(p.v,s))); if(f||k<best){best=k;f=false;} }
  return best; }
static P unpk(const W&k){size_t i=k.find((uint8_t)9);return P{k.substr(0,i),k.substr(i+1)};}
// transvections: t=0: a->ab, 1: a->aB, 2: b->ba, 3: b->bA
static W trans(const W&w,int t){ W r; r.reserve(2*w.size());
  uint8_t x=(t<2)?0:1; uint8_t m=(t==0)?1:(t==1)?3:(t==2)?0:2;
  for(uint8_t c:w){ if(c==x){r.push_back(x);r.push_back(m);} else if(c==inv1(x)){r.push_back(inv1(m));r.push_back(inv1(x));} else r.push_back(c);}
  cycred(r); return r; }
struct Canon{
  unordered_map<string,string> cache;
  int cap=1000;
  W canon(P p){
    cycred(p.u);cycred(p.v); size_t L=p.u.size()+p.v.size();
    bool imp=true;
    while(imp){imp=false; for(int t=0;t<4;t++){W a=trans(p.u,t),b=trans(p.v,t); if(a.size()+b.size()<L){p.u=a;p.v=b;L=a.size()+b.size();imp=true;break;}}}
    if((int)L>cap){W big(L+1,0);return big;}
    W k0=skey(p); string ks((const char*)k0.data(),k0.size());
    auto it=cache.find(ks); if(it!=cache.end()){return W((const uint8_t*)it->second.data(),it->second.size());}
    set<W> seen; seen.insert(k0); vector<W> st{k0};
    while(!st.empty()){W k=st.back();st.pop_back();P q=unpk(k);
      for(int t=0;t<4;t++){W a=trans(q.u,t),b=trans(q.v,t); if(a.size()+b.size()==L){W k2=skey(P{a,b}); if(seen.insert(k2).second)st.push_back(k2);}}}
    W best=*seen.begin(); string bs((const char*)best.data(),best.size());
    if(cache.size()>300000)cache.clear();
    for(auto&k:seen)cache[string((const char*)k.data(),k.size())]=bs;
    return best;
  }
};
static string show(const W&k){P p=unpk(k);return toS(p.u)+","+toS(p.v);}
static int SLACK=8;
vector<W> gs;
static int GCONJ=0;
static void neigh(const W&k,Canon&C,int cap,vector<W>&out){
  P p=unpk(k); int nu=p.u.size(),nv=p.v.size(); W vi=winv(p.v);
    extern vector<W> gs;
  for(int i=0;i<nu;i++){ W x=p.u.substr(i)+p.u.substr(0,i);
    for(int o=0;o<2;o++){const W&y0=o?vi:p.v;
      for(int j=0;j<nv;j++){ W y=y0.substr(j)+y0.substr(0,j);
        for(const W&g:gs){
          if(!g.empty()){ if(g.back()==inv1(y[0])||g.back()==y.back())continue; if(g[0]==inv1(x.back())||g[0]==x[0])continue; }
          W w=x+g+y+winv(g); cycred(w); if((int)w.size()+min(nu,nv)>cap+SLACK)continue;
          if((int)w.size()+nv<=cap+SLACK){W k1=C.canon(P{w,p.v}); if((int)k1.size()-1<=cap)out.push_back(k1);}
          if((int)w.size()+nu<=cap+SLACK){W k2=C.canon(P{p.u,w}); if((int)k2.size()-1<=cap)out.push_back(k2);}
        }
      }}}
}
typedef unsigned __int128 K;
static K packk(const W&k){ P p=unpk(k); K r=((K)p.u.size()<<6)|p.v.size(); for(auto c:p.u)r=(r<<2)|c; for(auto c:p.v)r=(r<<2)|c; return r; }
static W unpackk(K r){ // need lens: stored at top; recover by trying
  // lens are located above 2*(lu+lv) bits
  for(int tot=2;tot<=58;tot++){ K top=r>>(2*tot); int lu=(int)(top>>6), lv=(int)(top&63); if((top>>12)==0 && lu+lv==tot && lu>=0){ W u(lu,0),v(lv,0); for(int i=lv-1;i>=0;i--){v[i]=r&3;r>>=2;} for(int i=lu-1;i>=0;i--){u[i]=r&3;r>>=2;} W k=u; k.push_back(9); k+=v; return k; } }
  return W(); }
static inline uint64_t hk(K k){ uint64_t a=(uint64_t)k,b=(uint64_t)(k>>64); a^=b*0x9E3779B97F4A7C15ULL; a^=a>>29; a*=0xBF58476D1CE4E5B9ULL; a^=a>>32; a*=0x94D049BB133111EBULL; a^=a>>29; return a; }
struct Table{ vector<uint32_t> t; vector<K> keys; vector<uint32_t> par; size_t mask;
  Table(){t.assign(1<<20,0xffffffffu);mask=(1<<20)-1;}
  void grow(){ vector<uint32_t> n(t.size()*2,0xffffffffu); size_t m=n.size()-1; for(uint32_t i=0;i<keys.size();i++){size_t h=hk(keys[i])&m; while(n[h]!=0xffffffffu)h=(h+1)&m; n[h]=i;} t.swap(n); mask=m; }
  long find(K k){ size_t h=hk(k)&mask; while(t[h]!=0xffffffffu){ if(keys[t[h]]==k)return t[h]; h=(h+1)&mask;} return -1; }
  bool insert(K k,uint32_t p){ size_t h=hk(k)&mask; while(t[h]!=0xffffffffu){ if(keys[t[h]]==k)return false; h=(h+1)&mask;} t[h]=keys.size(); keys.push_back(k); par.push_back(p); if(keys.size()*2>t.size())grow(); return true; }
};
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: qs3 CAP MAXSTATES THREADS census.txt start1 [start2..]\n");return 1;}
  int cap=atoi(argv[1]); size_t maxs=atoll(argv[2]); int nt=atoi(argv[3]); if(getenv("SLACK"))SLACK=atoi(getenv("SLACK")); if(getenv("GCONJ"))GCONJ=atoi(getenv("GCONJ"));
  { gs.push_back(W()); vector<W> cur{W()}; for(int d=0;d<GCONJ;d++){ vector<W> nx; for(auto&g:cur)for(uint8_t c=0;c<4;c++){ if(!g.empty()&&g.back()==inv1(c))continue; W h=g; h.push_back(c); nx.push_back(h); gs.push_back(h);} cur=nx; } }
  Canon C0; unordered_map<string,int> status;
  {ifstream f(argv[4]); string line; while(getline(f,line)){ size_t a=line.find('|'),b=line.find('|',a+1); string st=line.substr(a+2,b-a-3), pr=line.substr(b+2);
     size_t c=pr.find(','); W k=C0.canon(P{fromS(pr.substr(0,c)),fromS(pr.substr(c+1))}); int bit=st[0]=='a'&&st[1]=='c'?1:st[0]=='a'?2:st[0]=='r'?4:8;
     status[string((const char*)k.data(),k.size())]|=bit; }}
  unordered_map<string,string> tgt; if(getenv("TARGETFILE")){ ifstream f(getenv("TARGETFILE")); string lab,pr; while(f>>lab>>pr){ size_t c=pr.find(','); W k=C0.canon(P{fromS(pr.substr(0,c)),fromS(pr.substr(c+1))}); string ks((const char*)k.data(),k.size()); if(!tgt.count(ks))tgt[ks]=lab; } fprintf(stderr,"targets %zu\n",tgt.size()); }
  Table T; vector<uint32_t> fr; set<string> startset;
  for(int i=5;i<argc;i++){string pr=argv[i];size_t c=pr.find(',');W k=C0.canon(P{fromS(pr.substr(0,c)),fromS(pr.substr(c+1))});
    if(T.insert(packk(k),0xffffffffu)){fr.push_back(T.keys.size()-1);printf("start %s -> %s\n",argv[i],show(k).c_str());startset.insert(string((const char*)k.data(),k.size()));}}
  vector<Canon> Cs(nt); for(auto&c:Cs)c.cap=cap; int depth=0; bool stop=false;
  auto report=[&](uint32_t id,const char*what){ vector<uint32_t> path; for(uint32_t x=id;x!=0xffffffffu;x=T.par[x])path.push_back(x);
     printf("HIT %s at depth %d states %zu: pathlen %zu\nPATH",what,depth,T.keys.size(),path.size()); for(int j=path.size()-1;j>=0;j--)printf(" %s",show(unpackk(T.keys[path[j]])).c_str()); printf("\n"); fflush(stdout); };
  bool full=getenv("FULL"), nostopak=getenv("NOSTOP_AK3"), quietmerge=getenv("QUIETMERGE");
  while(!fr.empty()&&!stop){
    depth++; vector<uint32_t> nf; const size_t CH=20000;
    for(size_t c0=0;c0<fr.size()&&!stop;c0+=CH){ size_t c1=min(fr.size(),c0+CH);
      vector<vector<pair<K,uint32_t>>> outs(nt); atomic<size_t> next(c0);
      vector<thread> th; for(int t=0;t<nt;t++)th.emplace_back([&,t]{ vector<W> o; for(;;){size_t i=next++; if(i>=c1)break; o.clear(); neigh(unpackk(T.keys[fr[i]]),Cs[t],cap,o); sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end()); for(auto&k:o){K kk=packk(k); if(T.find(kk)<0)outs[t].push_back({kk,fr[i]});}}});
      for(auto&t:th)t.join();
      for(int t=0;t<nt&&!stop;t++)for(auto&kp:outs[t]){ if(!T.insert(kp.first,kp.second))continue; uint32_t id=T.keys.size()-1; nf.push_back(id);
        W kw=unpackk(kp.first); P p=unpk(kw); int L=p.u.size()+p.v.size();
        if(!tgt.empty()){ string ks((const char*)kw.data(),kw.size()); auto it=tgt.find(ks); if(it!=tgt.end())printf("TGT %s\n",it->second.c_str()); }
        if(p.u.size()<=1&&(!full||L==2)){report(id,"TRIVIAL-primitive");stop=true;break;}
        if(L<=14){ string ks((const char*)kw.data(),kw.size()); auto it=status.find(ks);
          if(it!=status.end()){ if((it->second&1)&&!full){report(id,"TRIVIAL-census");stop=true;break;} if((it->second&2)&&!nostopak){report(id,"AK3");stop=true;break;} if(it->second&8){report(id,"NONTRIVIAL?!");} if((it->second&4)&&!startset.count(ks)&&!quietmerge){report(id,"MERGE-resister");} }
          else if(L<=13&&!full){report(id,"LEN<=13-unknown");stop=true;break;} }
        if(T.keys.size()>=maxs){stop=true;printf("BUDGET\n");break;}
      }
    }
    fr.swap(nf); fprintf(stderr,"depth %d states %zu frontier %zu\n",depth,T.keys.size(),fr.size());
  }
  if(!stop)printf("EXHAUSTED gconj %d cap %d slack %d states %zu depth %d\n",GCONJ,cap,SLACK,T.keys.size(),depth);
}
