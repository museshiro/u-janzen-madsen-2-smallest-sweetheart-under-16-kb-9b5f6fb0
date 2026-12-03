import json,re,glob
f=re.findall
W=lambda s:f(r'[^\W_]+',s)
p=glob.glob('/input/*.in')[0]
d=json.load(open(p))
n=d['name'];h=d['history'];g=d['message']
N=lambda s:[x for x in W(s)if x[0].isupper()and x!='I']
M={x.lower()for x in W(g)if len(x)>2}
U=[x[6:]for x in h if x[:6]=='user: ']
B=[x for x in U if any(y.lower()in M for y in W(x))]
R=list(dict.fromkeys(y for x in B for y in N(x)))
w='yay sorry rest breathe vent thrilling company game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(d['mood'])]
r=f"{n}, {w}! Tell me"+(" about "+" ".join(R)if R else"")+". I'm here."
C=[x[11:]for x in h if x[:11]=='companion: ']
if C and[x.lower()for x in W(r)]==[x.lower()for x in W(C[-1])]:r+=' Again.'
G=N(g)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[' '.join(G)]if G else[]})+'\n')
