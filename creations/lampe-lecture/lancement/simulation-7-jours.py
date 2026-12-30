import sys,random,math
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__file__),'../../../systeme'))
from finance import calcul
d=calcul(44.99,14.97,0,mode='taxes_comprises',retours=.10); 
print({k:round(v,2) for k,v in d['couts'].items()}, round(d['reste_avant_pub'],2))
print('sans retours',round(calcul(44.99,14.97,0,mode='taxes_comprises',retours=0)['reste_avant_pub'],2))
m=d['reste_avant_pub'];pub=259.56
def pois(l,k): return math.exp(-l)*l**k/math.factorial(k)
print('seuil',pub/m)
for n in (525,700):
  for t in (.003,.005,.01,.015,.02,.03):
    l=n*t;P=lambda k:1-sum(pois(l,i) for i in range(k))
    print(n,t,'moy',round(l,1),'resultat',round(l*m-pub,2),[round(100*P(k)) for k in (1,3,5,8,16)])
r=random.Random(1)
for med in (.005,.008,.012):
  N=200000;S=[]
  for _ in range(N):
    t=med*math.exp(r.gauss(0,.7)); c=r.uniform(350,650)
    l=t*c; # poisson
    k=0;p=math.exp(-l);s=p;u=r.random()
    while u>s: k+=1;p*=l/k;s+=p
    S.append(k)
  S.sort()
  print(med,'moy',sum(S)/N,'P10-50-90',S[N//10],S[N//2],S[9*N//10],{k:round(100*sum(x>=k for x in S)/N,1) for k in (1,2,3,4,5,6,8,10,16)})
for k in (0,1,3,5,8,10,16,20): print(k,round(k*m-pub,2))
