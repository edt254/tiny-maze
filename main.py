import os
os.chdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'));e=os.listdir()[0]
d=iter(open(e).read().split());a=''
for x in range(int(next(d))):
 r,c=int(next(d)),int(next(d));w=c+1;g='#'*w+'\n'.join(next(d)for x in range(r))+'#'*w;s={g.find('S')};v=s;t=g.find('E');n=0
 while t not in s and s:
  s={p+o for p in s for o in(1,-1,w,-w)if g[p+o]>'#'}-v;v|=s;n+=1
 a+=str(n*(t in v)or-1)+'\n'
os.chdir(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'));open(e[:-2]+'out','w').write(a)