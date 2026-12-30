using System;using System.IO;using System.Linq;using System.Collections.Generic;using System.Globalization;using System.Threading.Tasks;
public struct T3{public double x,y,z;public T3(double a,double b,double c){x=a;y=b;z=c;}
 public static T3 operator+(T3 a,T3 b){return new T3(a.x+b.x,a.y+b.y,a.z+b.z);}public static T3 operator-(T3 a,T3 b){return new T3(a.x-b.x,a.y-b.y,a.z-b.z);}public static T3 operator*(T3 a,double k){return new T3(a.x*k,a.y*k,a.z*k);}
 public static double D(T3 a,T3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}public static T3 X(T3 a,T3 b){return new T3(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}public double L(){return Math.Sqrt(D(this,this));}public T3 U(){double l=L();return l<1e-9?new T3(0,0,0):this*(1/l);}}
public class Tri{public T3 a,b,c,n,lo,hi;public int o;}
public class Act{public string l,cls,m,mat;public T3 lo,hi,pos,nrm;public List<Tri> t=new List<Tri>();}
public class Pruef{
 static double N(string s){return double.Parse(s,CultureInfo.InvariantCulture);}
 static T3 Mn(T3 a,T3 b){return new T3(Math.Min(a.x,b.x),Math.Min(a.y,b.y),Math.Min(a.z,b.z));}static T3 Mx(T3 a,T3 b){return new T3(Math.Max(a.x,b.x),Math.Max(a.y,b.y),Math.Max(a.z,b.z));}
 static bool Ov(T3 l,T3 h,T3 l2,T3 h2,double e){return l.x<=h2.x+e&&h.x>=l2.x-e&&l.y<=h2.y+e&&h.y>=l2.y-e&&l.z<=h2.z+e&&h.z>=l2.z-e;}
 static double Hit(T3 o,T3 d,Tri t){T3 e1=t.b-t.a,e2=t.c-t.a,p=T3.X(d,e2);double q=T3.D(e1,p);if(Math.Abs(q)<1e-9)return -1;T3 s=o-t.a;double u=T3.D(s,p)/q;if(u<0||u>1)return -1;T3 r=T3.X(s,e1);double v=T3.D(d,r)/q;if(v<0||u+v>1)return -1;return T3.D(e2,r)/q;}
 static double Clip(Tri A,Tri B){ // gemeinsame Flaeche zweier Dreiecke in einer Ebene
  T3 u=(A.b-A.a).U(),v=T3.X(A.n,u);Func<T3,double[]> p=q=>new[]{T3.D(q-A.a,u),T3.D(q-A.a,v)};var P=new List<double[]>{p(B.a),p(B.b),p(B.c)};var C=new[]{p(A.a),p(A.b),p(A.c)};
  for(int i=0;i<3;i++){var a=C[i];var b=C[(i+1)%3];var Q=new List<double[]>();Func<double[],double> s=w=>(b[0]-a[0])*(w[1]-a[1])-(b[1]-a[1])*(w[0]-a[0]);
   for(int j=0;j<P.Count;j++){var c=P[j];var d=P[(j+1)%P.Count];double sc=s(c),sd=s(d);if(sc>=0)Q.Add(c);if(sc>=0!=sd>=0){double k=sc/(sc-sd);Q.Add(new[]{c[0]+(d[0]-c[0])*k,c[1]+(d[1]-c[1])*k});}}P=Q;if(P.Count<3)return 0;}
  double f=0;for(int j=0;j<P.Count;j++){var c=P[j];var d=P[(j+1)%P.Count];f+=c[0]*d[1]-c[1]*d[0];}return Math.Abs(f/2);}
 public static string Detail;public static List<string> Det=new List<string>();
 static List<Act> A=new List<Act>();
 public static void Load(string P){
  var M=new Dictionary<string,double[][]>();
  foreach(var l in File.ReadLines(P+"teile.txt")){var w=l.Split('\t');string m=w[2];if(!File.Exists(P+m+".tri"))continue;if(!M.ContainsKey(m))M[m]=File.ReadLines(P+m+".tri").Select(s=>s.Split(' ').Select(N).ToArray()).ToArray();
   var a=new Act{l=w[0],cls=w[1],m=m,mat=w[14],pos=new T3(N(w[3]),N(w[4]),N(w[5]))};T3 q=new T3(N(w[6]),N(w[7]),N(w[8]));double qw=N(w[9]);T3 sc=new T3(N(w[10]),N(w[11]),N(w[12]));
   Func<double,double,double,T3> f=(x,y,z)=>{var v=new T3(x*sc.x,y*sc.y,z*sc.z);var t=T3.X(q,v)*2;return v+t*qw+T3.X(q,t)+a.pos;};a.lo=new T3(1e9,1e9,1e9);a.hi=a.lo*-1;
   foreach(var d in M[m]){var t=new Tri{a=f(d[0],d[1],d[2]),b=f(d[3],d[4],d[5]),c=f(d[6],d[7],d[8]),o=A.Count};T3 x=T3.X(t.b-t.a,t.c-t.a);if(x.L()<.02)continue;t.n=x.U();a.nrm=a.nrm+x;t.lo=Mn(Mn(t.a,t.b),t.c);t.hi=Mx(Mx(t.a,t.b),t.c);a.lo=Mn(a.lo,t.lo);a.hi=Mx(a.hi,t.hi);a.t.Add(t);}
   a.nrm=a.nrm.U();A.Add(a);}
  Console.WriteLine(A.Count+" Teile, "+A.Sum(a=>a.t.Count)+" Dreiecke");}
 static string Fam(string l){return System.Text.RegularExpressions.Regex.Replace(l,@"\d+","#");}
 // Paare: gleiche Ebene (Flackern) und Durchdringung
 public static void Pairs(string outp){
  var J=new List<int[]>();for(int i=0;i<A.Count;i++)for(int j=i+1;j<A.Count;j++)if(Ov(A[i].lo,A[i].hi,A[j].lo,A[j].hi,1))J.Add(new[]{i,j});
  var R=new System.Collections.Concurrent.ConcurrentBag<string>();
  Parallel.ForEach(J,new ParallelOptions{MaxDegreeOfParallelism=8},p=>{var a=A[p[0]];var b=A[p[1]];if(a.t.Count>b.t.Count){var h=a;a=b;b=h;}
   T3 lo=Mx(a.lo,b.lo),hi=Mn(a.hi,b.hi);var ta=a.t.Where(t=>Ov(t.lo,t.hi,lo,hi,1)).ToList();var tb=b.t.Where(t=>Ov(t.lo,t.hi,lo,hi,1)).ToList();if(ta.Count==0||tb.Count==0)return;
   tb.Sort((x,y)=>x.lo.x.CompareTo(y.lo.x));double big=0;foreach(var t in tb)big=Math.Max(big,t.hi.x-t.lo.x);double fl=0;int cut=0;T3 fp=new T3(),cl=new T3(1e9,1e9,1e9),ch=cl*-1;var lx=tb.Select(t=>t.lo.x).ToArray();
   foreach(var t in ta){int s=Array.BinarySearch(lx,t.lo.x-big-1);if(s<0)s=~s;for(;s<tb.Count&&tb[s].lo.x<=t.hi.x+1;s++){var r=tb[s];if(!Ov(t.lo,t.hi,r.lo,r.hi,.8))continue;double k=T3.D(t.n,r.n);
     if(k>.9998&&Math.Abs(T3.D(r.a-t.a,t.n))<.8){double f=Clip(t,r);if(f>5){if(Detail!=null&&(a.l+b.l).Contains(Detail)&&(a.l+b.l).Contains("_1")&&!(a.l+b.l).Contains("Car"))lock(Det)Det.Add(string.Format(CultureInfo.InvariantCulture,"{0:0} n{1:0.0},{2:0.0},{3:0.0} Mitte {4:0},{5:0},{6:0}",f,t.n.x,t.n.y,t.n.z,(t.a.x+t.b.x+t.c.x)/3-2000,(t.a.y+t.b.y+t.c.y)/3+6400,(t.a.z+t.b.z+t.c.z)/3));fl+=f;fp=(t.a+t.b+t.c)*(1/3.0);}}
     else if(Math.Abs(k)<.999){foreach(var e in new[]{new[]{t.a,t.b},new[]{t.b,t.c},new[]{t.c,t.a}}){double q=Hit(e[0],e[1]-e[0],r);if(q>.0&&q<1){var z=e[0]+(e[1]-e[0])*q;cut++;cl=Mn(cl,z);ch=Mx(ch,z);}}foreach(var e in new[]{new[]{r.a,r.b},new[]{r.b,r.c},new[]{r.c,r.a}}){double q=Hit(e[0],e[1]-e[0],t);if(q>.0&&q<1){var z=e[0]+(e[1]-e[0])*q;cut++;cl=Mn(cl,z);ch=Mx(ch,z);}}}}}
   if(fl>60)R.Add(string.Format(CultureInfo.InvariantCulture,"FLACKERN\t{0}|{1}\t{2:0}\t{3} + {4}\t{5:0},{6:0},{7:0}",Fam(a.l),Fam(b.l),fl,a.l,b.l,fp.x,fp.y,fp.z));
   var g=ch-cl;if(cut>0&&(g.z>12||false))R.Add(string.Format(CultureInfo.InvariantCulture,"STECKT\t{0}|{1}\t{2}\t{3} + {4}\t{5:0},{6:0},{7:0} bis {8:0},{9:0},{10:0}",Fam(a.l),Fam(b.l),cut,a.l,b.l,cl.x,cl.y,cl.z,ch.x,ch.y,ch.z));});
  File.WriteAllLines(outp,R.OrderBy(x=>x));Console.WriteLine(J.Count+" Paare geprueft, "+R.Count+" Meldungen");}
 // Schilder: Wie viel ist aus Spielersicht verdeckt und wovon
 public static void Signs(string P,string outp){
  var L=new List<object[]>();foreach(var a in A.Where(x=>x.m=="SM_SignFace")){T3 n=a.nrm*-1,s=T3.X(new T3(0,0,1),n).U();if(Math.Abs(n.z)>.7)continue;double w=0,h=0;T3 c=(a.lo+a.hi)*.5;foreach(var t in a.t)foreach(var q in new[]{t.a,t.b,t.c}){w=Math.Max(w,Math.Abs(T3.D(q-c,s)));h=Math.Max(h,Math.Abs(T3.D(q-c,T3.X(n,s))));}L.Add(new object[]{a.l,c,n,w*.92,h*.92,a.mat});}
  foreach(var l in File.ReadLines(P+"texte.txt")){var w=l.Split('\t');if(w[10]=="0")continue;L.Add(new object[]{w[0],new T3(N(w[2]),N(w[3]),N(w[4])+N(w[9])*.28),new T3(N(w[5]),N(w[6]),N(w[7])).U(),N(w[8])*.3,N(w[9])*.2,"TEXT"});}
  var R=new System.Collections.Concurrent.ConcurrentBag<string>();
  Parallel.ForEach(L,new ParallelOptions{MaxDegreeOfParallelism=8},s=>{T3 c=(T3)s[1],n=(T3)s[2];double w=(double)s[3],h=(double)s[4];T3 r=T3.X(new T3(0,0,1),n).U(),u=T3.X(n,r);double d=Math.Max(350,Math.Min(1500,w*2*2.2));var C=new Dictionary<string,int>();int all=0,bad=0,worst=0;
   foreach(double m in new[]{1.0,1.8})foreach(double g in new[]{-22.0,0,22}){double k=g*Math.PI/180;T3 nn=n*Math.Cos(k)+r*Math.Sin(k);nn.z=0;nn=nn.U();T3 e=c+nn*d*m;e.z=Math.Max(180,Math.Min(e.z,c.z>900?c.z-300:220));T3 lo=Mn(e,c-new T3(w,w,h)),hi=Mx(e,c+new T3(w,w,h));
    var near=new List<Tri>();foreach(var a in A)if(a.l!=(string)s[0]&&Ov(a.lo,a.hi,lo,hi,0))foreach(var t in a.t)if(Ov(t.lo,t.hi,lo,hi,0))near.Add(t);int bb=0;
    for(int i=-3;i<=3;i++)for(int j=-2;j<=2;j++){T3 q=c+r*(w*i/3)+u*(h*j/2)+n*2.5,v=e-q;int best=-1;double z=.97;foreach(var t in near){double x=Hit(q,v,t);if(x>0&&x<z){z=x;best=t.o;}}all++;if(best>=0){bad++;bb++;var o=A[best].l+(z*v.L()<8?" (dicht davor)":"");C[o]=C.ContainsKey(o)?C[o]+1:1;}}worst=Math.Max(worst,bb*100/35);}
   if(bad>0)R.Add(string.Format(CultureInfo.InvariantCulture,"{0,3}%\tschlechteste Sicht {1}%\t{2}\t{3}\t{4:0},{5:0},{6:0}\t{7}",bad*100/all,worst,s[0],s[5],c.x,c.y,c.z,string.Join("; ",C.OrderByDescending(x=>x.Value).Take(4).Select(x=>x.Key+" "+x.Value))));});
  File.WriteAllLines(outp,R.OrderByDescending(x=>x));Console.WriteLine(L.Count+" Schilder, "+R.Count+" mit Verdeckung");}
}
