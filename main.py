import glob
from bisect import*
f=glob.glob('/input/*.in')[0]
a=list(map(int,open(f).read().split()))
i=1;o=[]
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect_left(t,x);t[j:j+1]=[x]
 i+=n;o+=len(t),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(map(str,o)))
