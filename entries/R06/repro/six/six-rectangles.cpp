// Exact paired-rectangle curvature for every six-word support in two and three samples.
// Compile with an x86-64 C++17 GCC or Clang. All intermediate minors fit in signed 128 bits.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using Six = std::array<int,6>;
using Wide = __int128;
using Mat = std::array<std::array<Wide,6>,6>;
using Count = std::int64_t;
int tags[64][64], choose_[65][7];
const int T[4][4]={{0,1,2,3},{1,0,4,5},{6,7,0,-1},{8,9,-1,1}};

// Rank of a PSD matrix, or -1 when not PSD. After a zero diagonal a nonzero
// off-diagonal entry witnesses a negative two-dimensional minor.
int psd_rank(Mat m,int n) {
    Wide previous=1;int rank=0;
    for(int k=0;k<n;k++){
        const Wide pivot=m[k][k];
        if(pivot<0)return -1;
        if(pivot==0){
            for(int j=k+1;j<n;j++)if(m[k][j])return -1;
            continue;
        }
        for(int i=k+1;i<n;i++)for(int j=i;j<n;j++){
            const Wide numerator=pivot*m[i][j]-m[k][i]*m[k][j];
            if(numerator%previous)throw std::logic_error("inexact minor");
            m[i][j]=m[j][i]=numerator/previous;
        }
        previous=pivot;rank++;
    }
    return rank;
}

std::pair<int,int> check(const Six& a){
    int labels[36],rm[36]={},cm[36]={},count=0,degree[6]={},weight[6][6]={},mass=0;
    static int position[1000],epoch[1000],serial=0;
    serial++;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        const int z=tags[a[i]][a[j]];
        if(z<0)continue;
        if(epoch[z]!=serial){
            epoch[z]=serial;position[z]=count;labels[count++]=z;
        }
        const int k=position[z];
        rm[k]|=1<<i;cm[k]|=1<<j;degree[i]++;mass++;weight[i][j]=1;
    }
    int xx[6][6]={},xy[6][6]={};
    for(int k=0;k<count;k++){
        const int nr=__builtin_popcount(static_cast<unsigned>(rm[k]));
        if(nr!=__builtin_popcount(static_cast<unsigned>(cm[k])))throw std::logic_error("not a matching");
        const int v=60/nr;
        for(int i=0;i<6;i++)if(rm[k]>>i&1)for(int j=0;j<6;j++){
            if(rm[k]>>j&1)xx[i][j]+=v;
            if(cm[k]>>j&1)xy[i][j]+=v;
        }
    }
    Mat plus{},border{};
    for(int i=0;i<6;i++){
        int plus_sum=0,minus_sum=0;
        for(int j=0;j<6;j++){
            if(xy[i][j]!=xy[j][i])throw std::logic_error("asymmetric conditional cross");
            int pp=xx[i][j]+xy[i][j]-120*weight[i][j];
            int mm=xx[i][j]-xy[i][j]+120*weight[i][j];
            plus_sum+=pp;minus_sum+=mm;
            if(i<5 && j<5){plus[i][j]=pp;border[i][j]=mm;}
        }
        if(plus_sum!=0 || minus_sum!=120*degree[i])throw std::logic_error("gauge");
        if(i<5)border[i][5]=border[5][i]=60*degree[i];
    }
    border[5][5]=30*mass;
    const int p=psd_rank(plus,5),b=psd_rank(border,6);
    return {p<0?-1:5-p,b<0?-1:6-b};
}

int rank_of(Six a){
    std::sort(a.begin(),a.end());int r=0;
    for(int i=0;i<6;i++)r+=choose_[a[i]][i+1];
    return r;
}

void run(int n,std::ostream& out){
    const int N=1<<(2*n);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        int z=0;
        for(int t=n-1;t>=0;t--){
            int h=T[(i>>(2*t))&3][(j>>(2*t))&3];
            if(h<0){z=-1;break;}z=10*z+h;
        }
        tags[i][j]=z;
    }
    std::vector<std::array<int,64>> group;
    std::array<int,3> perm={0,1,2};
    do{
        for(int flags=0;flags<(1<<n);flags++){
            std::array<int,64> row{};
            for(int i=0;i<N;i++){
                int y=0;
                for(int t=0;t<n;t++){
                    int v=(i>>(2*perm[t]))&3;
                    if(v<2)v^=(flags>>t)&1;
                    y|=v<<(2*t);
                }
                row[i]=y;
            }
            group.push_back(row);
        }
    }while(std::next_permutation(perm.begin(),perm.begin()+n));
    const int total=choose_[N][6];
    std::vector<unsigned char> seen(total,0);
    int next=0,orbits=0;
    Count checked=0,hist[6][6]={},failures=0;
    Six first={-1,-1,-1,-1,-1,-1};
    for(int f=5;f<N;f++)for(int e=4;e<f;e++)for(int d=3;d<e;d++)
    for(int c=2;c<d;c++)for(int b=1;b<c;b++)for(int a=0;a<b;a++,next++){
        if(seen[next])continue;
        const Six set={a,b,c,d,e,f};
        if(rank_of(set)!=next)throw std::logic_error("rank index");
        int size=0;
        for(const auto& map:group){
            Six image{};
            for(int i=0;i<6;i++)image[i]=map[set[i]];
            int r=rank_of(image);
            if(r<next)throw std::logic_error("canonical representative");
            if(!seen[r]){seen[r]=1;size++;}
        }
        if(size<1 || group.size()%size)throw std::logic_error("orbit size");
        const auto [x,y]=check(set);
        if(x<0 || y<0){
            failures+=size;
            if(first[0]<0)first=set;
        }else hist[x][y]+=size;
        checked+=size;orbits++;
    }
    if(checked!=total || next!=total)throw std::logic_error("coverage");
    out<<"{\"samples\":"<<n<<",\"supports\":"<<checked<<",\"orbits\":"<<orbits
       <<",\"group_order\":"<<group.size()<<",\"strict_curvature_supports\":"<<failures
       <<",\"first_strict\":[";
    if(first[0]>=0)for(int j=0;j<6;j++)out<<(j?",":"")<<first[j];
    out<<"],\"additional_nullity_plus_minus\":[";
    for(int i=0;i<6;i++){
        out<<(i?",[":"[");
        for(int j=0;j<6;j++)out<<(j?",":"")<<hist[i][j];
        out<<"]";
    }
    out<<"]}";
    std::cerr<<"n="<<n<<" supports="<<checked<<" orbits="<<orbits<<" strict="<<failures<<"\n";
}

int main(int argc,char** argv){
    if(argc!=2){std::cerr<<"supply output JSON path\n";return 2;}
    for(int n=0;n<=64;n++){
        choose_[n][0]=1;
        for(int j=1;j<=std::min(n,6);j++)
            choose_[n][j]=choose_[n-1][j-1]+choose_[n-1][j];
    }
    std::ofstream out(argv[1]);if(!out)return 3;
    out<<"{\"results\":[";
    run(2,out);out<<",\n";run(3,out);out<<"],\"integer_arithmetic\":true}\n";
    out.close();return out?0:4;
}
