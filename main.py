from bisect import*
from glob import*
f,=glob('/input/*')
for s in[*open(f)][2::2]:
 a=[]
 for n in map(int,s.split()):i=bisect_left(a,n);a[i:i+1]=n,
 print(len(a),file=open(f.replace('in','out'),'a'))