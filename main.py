from glob import*
from re import*
f,=glob('/in*/*')
print(sum(map(int,findall(r'took=(\d{1,30})ms',open(f).read()))),file=open(f.replace('/in','/out')[:-2]+'out','w'))
