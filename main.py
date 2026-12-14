import glob,re
f=glob.glob('/input/*')[0];o=open('/output/'+f[7:-2]+'out','w')
for b in re.split('\d+',open(f).read())[3::2]:
 W=b.find('\n',1);m=sum(1<<i for i,c in enumerate(b)if c>'#');q,e=[1<<b.find(c)for c in'SE'];d=0
 while q&e<1<q:m-=q;q=(q*2|q//2|q<<W|q>>W)&m;d+=1
 print(d*(q&e>0)or-1,file=o)