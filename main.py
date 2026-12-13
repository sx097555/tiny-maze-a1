from glob import*
p,=glob('/input/*');t=open(p).read().split()[1:];q=t.pop;o=''
while t:
 R=int(q(0));w=int(q(0))+1;g='#'.join(map(q,[0]*R))+'#'*w;h=g.find;e=h('E');v=f={h('S')};d=0
 while e not in f and f:f={n for x in f for z in(1,-1,w,-w)if g[n:=x+z]>'#'}-v;v|=f;d+=1
 o+=f'{d*(e in f)or-1}\n'
open('/output'+p[6:-2]+'out','w').write(o)