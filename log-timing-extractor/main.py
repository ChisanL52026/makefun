import os,re
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0]
s=sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(i+'/'+n,'rb').read())))
os.makedirs(o,exist_ok=1);open(o+'/'+n[:-3]+'.out','w').write(str(s))
