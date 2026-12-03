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
    if(cache.size()>2000000)cache.clear();
    for(auto&k:seen)cache[string((const char*)k.data(),k.size())]=bs;
    return best;
  }
};
static string show(const W&k){P p=unpk(k);return toS(p.u)+","+toS(p.v);}
static void neigh(const W&k,Canon&C,int cap,vector<W>&out){
  P p=unpk(k); int nu=p.u.size(),nv=p.v.size(); W vi=winv(p.v);
  for(int i=0;i<nu;i++){ W x=p.u.substr(i)+p.u.substr(0,i);
    for(int o=0;o<2;o++){const W&y0=o?vi:p.v;
      for(int j=0;j<nv;j++){ W w=x+y0.substr(j)+y0.substr(0,j); cycred(w);
        W k1=C.canon(P{w,p.v}); if((int)k1.size()-1<=cap)out.push_back(k1);
        W k2=C.canon(P{p.u,w}); if((int)k2.size()-1<=cap)out.push_back(k2);
      }}}
}
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: qs CAP MAXSTATES THREADS census.txt start1 [start2..]\n");return 1;}
  int cap=atoi(argv[1]); size_t maxs=atoll(argv[2]); int nt=atoi(argv[3]);
  Canon C0; unordered_map<string,int> status; // 1 trivial 2 ak3 4 resist 8 nontrivial
  {ifstream f(argv[4]); string line; while(getline(f,line)){ size_t a=line.find('|'),b=line.find('|',a+1); string st=line.substr(a+2,b-a-3), pr=line.substr(b+2);
     size_t c=pr.find(','); W k=C0.canon(P{fromS(pr.substr(0,c)),fromS(pr.substr(c+1))}); int bit=st[0]=='a'&&st[1]=='c'?1:st[0]=='a'?2:st[0]=='r'?4:8;
     status[string((const char*)k.data(),k.size())]|=bit; }}
  fprintf(stderr,"census classes %zu\n",status.size());
  unordered_map<string,int> idx; vector<W> keys; vector<int> par; vector<int> src;
  vector<int> fr;
  for(int i=5;i<argc;i++){string pr=argv[i];size_t c=pr.find(',');W k=C0.canon(P{fromS(pr.substr(0,c)),fromS(pr.substr(c+1))});
    string ks((const char*)k.data(),k.size()); if(!idx.count(ks)){idx[ks]=keys.size();keys.push_back(k);par.push_back(-1);fr.push_back(keys.size()-1);printf("start %s -> %s\n",argv[i],show(k).c_str());}}
  set<string> startset; for(auto&k:keys)startset.insert(string((const char*)k.data(),k.size()));
  vector<Canon> Cs(nt); for(auto&c:Cs)c.cap=cap; int depth=0; bool stop=false;
  auto report=[&](int id,const char*what){ printf("HIT %s at depth %d states %zu: ",what,depth,keys.size()); vector<int> path; for(int x=id;x>=0;x=par[x])path.push_back(x);
     printf("pathlen %zu\nPATH",path.size()); for(int j=path.size()-1;j>=0;j--)printf(" %s",show(keys[path[j]]).c_str()); printf("\n"); fflush(stdout); };
  set<int> hitroots;
  while(!fr.empty()&&!stop){
    depth++; vector<vector<pair<W,int>>> outs(nt); atomic<size_t> next(0);
    vector<thread> th; for(int t=0;t<nt;t++)th.emplace_back([&,t]{ vector<W> o; for(;;){size_t i=next++; if(i>=fr.size())break; o.clear(); neigh(keys[fr[i]],Cs[t],cap,o); sort(o.begin(),o.end()); o.erase(unique(o.begin(),o.end()),o.end()); for(auto&k:o)outs[t].push_back({k,fr[i]});}});
    for(auto&t:th)t.join();
    vector<int> nf;
    for(int t=0;t<nt&&!stop;t++)for(auto&kp:outs[t]){ string ks((const char*)kp.first.data(),kp.first.size()); if(idx.count(ks))continue;
      int id=keys.size(); idx[ks]=id; keys.push_back(kp.first); par.push_back(kp.second); nf.push_back(id);
      P p=unpk(kp.first); int L=p.u.size()+p.v.size();
      if(p.u.size()<=1&&(!getenv("FULL")||L==2)){report(id,"TRIVIAL-primitive");stop=true;break;}
      auto it=status.find(ks);
      if(it!=status.end()){ if((it->second&1)&&!getenv("FULL")){report(id,"TRIVIAL-census");stop=true;break;} if((it->second&2)&&!getenv("NOSTOP_AK3")){report(id,"AK3");stop=true;break;} if(it->second&8){report(id,"NONTRIVIAL?!");} if((it->second&4)&&!startset.count(ks)){report(id,"MERGE-resister");} }
      else if(L<=13){report(id,"LEN<=13-unknown");}
      if(keys.size()>=maxs){stop=true;printf("BUDGET\n");break;}
    }
    fr.swap(nf); fprintf(stderr,"depth %d states %zu frontier %zu\n",depth,keys.size(),fr.size());
  }
  if(!stop)printf("EXHAUSTED cap %d states %zu depth %d\n",cap,keys.size(),depth);
}
