from shots import *
for k in (sys.argv[1:] or SH): run(k,None,(1280,720),5,'fr')
print('ALLDONE',flush=True)
