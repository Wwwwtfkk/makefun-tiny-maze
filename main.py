import glob
p=glob.glob('/input/*')[0]
t=open(p).read().split();i=1;o=''
while t[i:]:
 R,C=map(int,t[i:i+2]);i+=2;C+=2
 h='#'*(C+1);g=h+'##'.join(t[i:i+R])+h;i+=R
 s,e=map(g.index,'SE');v=f={s};d=0
 while f and e not in f:
  d+=1;f={j for x in f for j in(x-1,x+1,x-C,x+C)if g[j]!='#'}-v;v|=f
 o+=f'{d*(e in f)or-1}\n'
open('/output/'+p[7:-3]+'.out','w').write(o)
