from glob import*
from re import*
f,=glob('/input/*')
print(sum(map(int,findall(r'took=(\d{1,30})ms',open(f).read()))),file=open(f.replace('input','output')[:-2]+'out','w'))
