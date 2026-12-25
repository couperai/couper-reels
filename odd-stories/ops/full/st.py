from sh import *
import traceback
os.makedirs('st',exist_ok=True)
for n in (sys.argv[2:] or list(SH)):
    try:
        t=time.time();d,a,b,s,f=setup(n);t1=time.time()-t;s.render.resolution_percentage=50
        for k,q in enumerate([float(x) for x in sys.argv[1].split(',')]):
            f(q*(b-a));rend(s,f'{os.getcwd()}/st/{n}_{k}.png',None,4)
        print('OK',n,round(b-a,1),'build',round(t1,1),'tot',round(time.time()-t,1),flush=True)
    except Exception as e: print('ERR',n,traceback.format_exc()[-400:],flush=True)
