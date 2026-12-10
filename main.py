import os
from bisect import*
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
d=[*map(int,open(I+'/'+f).read().split())]
i=1
o=[]
while i<len(d):
 n=d[i];i+=1
 a=[]
 for x in d[i:i+n]:
  j=bisect_left(a,x)
  a[j:j+1]=[x]
 i+=n
 o+=[len(a)]
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,o))+'\n')
