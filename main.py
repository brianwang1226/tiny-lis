from bisect import*
import os
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];a=map(int,open(I+'/'+f).read().split())
g=open(O+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):j=bisect_left(d,x:=next(a));d[j:j+1]=[x]
 print(len(d),file=g)