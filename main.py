import os
n=os.listdir('/input')[0];i=iter(open('/input/'+n).read().split());next(i);o=[]
for R in i:
 w=int(next(i))+1;g='#'*w+'#'.join(next(i)for _ in range(int(R)));g+=g[:w]
 e=g.find('E');f={g.find('S')};v=set(f);k=0
 while f and e not in f:
  f={y for x in f for y in(x-1,x+1,x-w,x+w)if y not in v and g[y]!='#'};v|=f;k+=1
 o+=[k if e in f else-1]
open('/output/'+n[:-3]+'.out','w').write('\n'.join(map(str,o)))
