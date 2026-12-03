// Rank-n quotient search (n=2,3): balanced tuples of cyclic words modulo Out(F_n), inversion, permutation.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <string>
#include <vector>
#include <set>
#include <unordered_map>
#include <algorithm>
#include <atomic>
#include <thread>
using namespace std;
typedef vector<uint8_t> W;
static int N=3; static inline uint8_t iv(uint8_t c){return c<N?c+N:c-N;}
static const char*LET3="abcABC"; static const char*LET2="abAB";
static W fromS(const string&s){W w;for(char c:s){int g=tolower(c)-'a';w.push_back(islower(c)?g:g+N);}return w;}
static string toS(const W&w){string s;for(auto c:w)s.push_back((N==3?LET3:LET2)[c]);return s;}
static void cycred(W&w){ size_t n=0; for(size_t i=0;i<w.size();i++){ if(n&&w[n-1]==iv(w[i]))n--; else w[n++]=w[i]; }
  size_t i=0,j=n; while(j-i>=2&&w[i]==iv(w[j-1])){i++;j--;} w=W(w.begin()+i,w.begin()+j); }
static W winv(const W&w){W r(w.rbegin(),w.rend());for(auto&c:r)c=iv(c);return r;}
static int booth(const uint8_t*s,int n){ int i=0,j=1,k=0; while(i<n&&j<n&&k<n){int a=s[(i+k)%n],b=s[(j+k)%n]; if(a==b){k++;continue;} if(a>b)i+=k+1; else j+=k+1; if(i==j)j++; k=0;} return min(i,j); }
static W cmin(const W&w){ int n=w.size(); if(n==0)return w; int r=booth(w.data(),n); W a(n); for(int i=0;i<n;i++)a[i]=w[(r+i)%n];
  W v=winv(w); r=booth(v.data(),n); W b(n); for(int i=0;i<n;i++)b[i]=v[(r+i)%n]; return min(a,b); }
typedef vector<W> T;
static vector<vector<uint8_t>> SPs; // image of each letter 0..2N-1
static void mkSP(){ vector<int> perm(N); for(int i=0;i<N;i++)perm[i]=i; do{ for(int s=0;s<(1<<N);s++){ vector<uint8_t> m(2*N); for(int i=0;i<N;i++){uint8_t g=perm[i]; if(s>>i&1)g=iv(g); m[i]=g; m[i+N]=iv(g);} SPs.push_back(m);} }while(next_permutation(perm.begin(),perm.end())); }
static bool lessW(const W&a,const W&b){ if(a.size()!=b.size())return a.size()<b.size(); return a<b; }
static W pk(vector<W> ws){ sort(ws.begin(),ws.end(),lessW); W r; for(auto&w:ws){ r.push_back(200+w.size()); r.insert(r.end(),w.begin(),w.end()); } return r; }
static T unpk(const W&k){ T t; size_t i=0; while(i<k.size()){int l=k[i]-200; t.push_back(W(k.begin()+i+1,k.begin()+i+1+l)); i+=1+l;} return t; }
static W skey(const T&t){ W best; bool f=true; for(auto&m:SPs){ vector<W> ws; for(auto&w:t){W x(w.size()); for(size_t i=0;i<w.size();i++)x[i]=m[w[i]]; ws.push_back(cmin(x));} W k=pk(ws); if(f||k<best){best=k;f=false;} } return best; }
// Whitehead automorphisms: multiplier m (letter), option per generator g != gen(m): 0 fixed,1 g->g m,2 g->m^-1 g,3 g->m^-1 g m
struct WA{uint8_t m; uint8_t opt[3];}; static vector<WA> WAs;
static void mkWA(){ for(int m=0;m<2*N;m++){ int gm=m%N; int others=N-1; for(int c=0;c<(1<<(2*others));c++){ WA a; a.m=m; int k=0; bool allz=true,all3=true; for(int g=0;g<N;g++){ if(g==gm){a.opt[g]=0;continue;} a.opt[g]=(c>>(2*k))&3; k++; if(a.opt[g]!=0)allz=false; if(a.opt[g]!=3)all3=false; } if(allz||all3)continue; WAs.push_back(a);} } }
static W appWA(const W&w,const WA&a){ W r; r.reserve(3*w.size()); uint8_t m=a.m, mi=iv(m);
  for(uint8_t c:w){ int g=c%N; bool pos=c<N; int o=a.opt[g]; if(g==m%N){r.push_back(c);continue;}
    if(pos){ if(o&2)r.push_back(mi); r.push_back(c); if(o&1)r.push_back(m); }
    else { if(o&1)r.push_back(mi); r.push_back(c); if(o&2)r.push_back(m); } }
  cycred(r); return r; }
static size_t tlen(const T&t){size_t L=0;for(auto&w:t)L+=w.size();return L;}
static int LSMAX=400;
struct Canon{ unordered_map<string,string> cache; int cap=1000;
  W canon(T t){ for(auto&w:t)cycred(w); size_t L=tlen(t); bool imp=true;
    while(imp){imp=false; for(auto&a:WAs){ T u; size_t l2=0; for(auto&w:t){u.push_back(appWA(w,a)); l2+=u.back().size(); if(l2>=L)break;} if(u.size()==t.size()&&l2<L){t=u;L=l2;imp=true;break;} } }
    if((int)L>cap){return W(L+N,0);}
    W k0=skey(t); string ks(k0.begin(),k0.end()); auto it=cache.find(ks); if(it!=cache.end())return W(it->second.begin(),it->second.end());
    set<W> seen; seen.insert(k0); vector<W> st{k0};
    while(!st.empty()&&(int)seen.size()<LSMAX){ W k=st.back(); st.pop_back(); T q=unpk(k);
      for(auto&a:WAs){ T u; size_t l2=0; for(auto&w:q){u.push_back(appWA(w,a)); l2+=u.back().size(); if(l2>L)break;} if(u.size()==q.size()&&l2==L){ W k2=skey(u); if(seen.insert(k2).second)st.push_back(k2);} } }
    W best=*seen.begin(); string bs(best.begin(),best.end()); if(cache.size()>300000)cache.clear(); for(auto&k:seen)cache[string(k.begin(),k.end())]=bs; return best; }
};
static string show(const W&k){T t=unpk(k); string s; for(size_t i=0;i<t.size();i++){if(i)s+=",";s+=toS(t[i]);} return s;}
static int SLACK=8;
static void neigh(const W&k,Canon&C,int cap,vector<W>&out){ T t=unpk(k); int n=t.size(); int L=tlen(t);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){ if(i==j)continue; const W&u=t[i]; W vi=winv(t[j]);
    for(size_t a=0;a<u.size();a++){ W x(u.begin()+a,u.end()); x.insert(x.end(),u.begin(),u.begin()+a);
      for(int o=0;o<2;o++){ const W&y0=o?vi:t[j]; for(size_t b=0;b<y0.size();b++){ W w=x; w.insert(w.end(),y0.begin()+b,y0.end()); w.insert(w.end(),y0.begin(),y0.begin()+b); cycred(w);
        if(L-(int)u.size()+(int)w.size()>cap+SLACK)continue; T q=t; q[i]=w; W k1=C.canon(q); if((int)k1.size()-n<=cap)out.push_back(k1); } } } }
}
static inline uint64_t hs(const W&k){ uint64_t h=1469598103934665603ULL; for(auto c:k){h^=c;h*=1099511628211ULL;} h^=h>>29; h*=0xBF58476D1CE4E5B9ULL; h^=h>>32; return h; }
int main(int argc,char**argv){
  if(argc<6){fprintf(stderr,"usage: qsn RANK CAP MAXSTATES THREADS start(comma words) [more starts]\n");return 1;}
  N=atoi(argv[1]); int cap=atoi(argv[2]); size_t maxs=atoll(argv[3]); int nt=atoi(argv[4]); if(getenv("SLACK"))SLACK=atoi(getenv("SLACK")); if(getenv("LSMAX"))LSMAX=atoi(getenv("LSMAX"));
  mkSP(); mkWA(); fprintf(stderr,"rank %d: %zu signed perms, %zu Whitehead automorphisms\n",N,SPs.size(),WAs.size());
  Canon C0; unordered_map<string,uint32_t> idx; vector<string> keys; vector<uint32_t> par; vector<uint32_t> fr;
  auto parse=[&](string s){ T t; size_t p=0; while(true){size_t c=s.find(',',p); t.push_back(fromS(s.substr(p,c==string::npos?c:c-p))); if(c==string::npos)break; p=c+1;} return t; };
  set<string> targets; const char*tg=getenv("TARGETS"); if(tg){ string s=tg; size_t p=0; while(true){size_t c=s.find(';',p); W k=C0.canon(parse(s.substr(p,c==string::npos?c:c-p))); targets.insert(string(k.begin(),k.end())); if(c==string::npos)break; p=c+1;} }
  for(int i=5;i<argc;i++){ W k=C0.canon(parse(argv[i])); string ks(k.begin(),k.end()); if(!idx.count(ks)){idx[ks]=keys.size();keys.push_back(ks);par.push_back(0xffffffffu);fr.push_back(keys.size()-1);printf("start %s -> %s\n",argv[i],show(k).c_str());} }
  vector<Canon> Cs(nt); for(auto&c:Cs)c.cap=cap; int depth=0; bool stop=false;
  auto report=[&](uint32_t id,const char*what){ vector<uint32_t> path; for(uint32_t x=id;x!=0xffffffffu;x=par[x])path.push_back(x);
    printf("HIT %s at depth %d states %zu: pathlen %zu\nPATH",what,depth,keys.size(),path.size()); for(int j=path.size()-1;j>=0;j--)printf(" %s",show(W(keys[path[j]].begin(),keys[path[j]].end())).c_str()); printf("\n"); fflush(stdout); };
  size_t minlen=1000;
  while(!fr.empty()&&!stop){ depth++; vector<uint32_t> nf; const size_t CH=5000;
    for(size_t c0=0;c0<fr.size()&&!stop;c0+=CH){ size_t c1=min(fr.size(),c0+CH);
      vector<vector<pair<string,uint32_t>>> outs(nt); atomic<size_t> next(c0);
      vector<thread> th; for(int t=0;t<nt;t++)th.emplace_back([&,t]{ vector<W> o; for(;;){size_t i=next++; if(i>=c1)break; o.clear(); neigh(W(keys[fr[i]].begin(),keys[fr[i]].end()),Cs[t],cap,o); sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end()); for(auto&k:o){string ks(k.begin(),k.end()); if(!idx.count(ks))outs[t].push_back({ks,fr[i]});}}});
      for(auto&t:th)t.join();
      for(int t=0;t<nt&&!stop;t++)for(auto&kp:outs[t]){ if(idx.count(kp.first))continue; uint32_t id=keys.size(); idx[kp.first]=id; keys.push_back(kp.first); par.push_back(kp.second); nf.push_back(id);
        size_t L=kp.first.size()-N; if(L<minlen){minlen=L; fprintf(stderr,"new min length %zu: %s\n",L,show(W(kp.first.begin(),kp.first.end())).c_str());}
        if((int)L==N){report(id,"TRIVIAL");stop=true;break;}
        if(targets.count(kp.first)){report(id,"TARGET");stop=true;break;}
        if(keys.size()>=maxs){stop=true;printf("BUDGET\n");break;} } }
    fr.swap(nf); fprintf(stderr,"depth %d states %zu frontier %zu\n",depth,keys.size(),fr.size()); }
  if(!stop)printf("EXHAUSTED rank %d cap %d slack %d states %zu depth %d\n",N,cap,SLACK,keys.size(),depth);
}
