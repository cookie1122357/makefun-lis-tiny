import bisect,glob
f=glob.glob('/input/*')[0];w=open('/output/'+f.split('/')[-1][:-2]+'out','w')
for s in [*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):
  j=bisect.bisect_left(t,x);t[j:j+1]=[x]
 print(len(t),file=w)
