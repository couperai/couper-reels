# rebuilds hum/ (the walking people) from data/ - runs once from setup.sh
import numpy as np,lzma,json,os
os.makedirs('hum',exist_ok=True); h=json.load(open('data/h.json')); nv=h['nv']; json.dump(h,open('hum/h.json','w'))
for f in('i.bin','rest.bin'): open('hum/'+f,'wb').write(lzma.decompress(open('data/'+f+'.x','rb').read()))
I=np.fromfile('hum/i.bin','<u4').reshape(-1,3)
for c in h['clips']:
    b=np.frombuffer(lzma.decompress(open(f'data/{c}.x','rb').read()),np.uint8); n=len(b)//2; a=np.empty(len(b),np.uint8); a[::2]=b[:n]; a[1::2]=b[n:]
    q=np.frombuffer(a.tobytes(),'<i2').reshape(3,-1,nv).transpose(1,2,0); q=np.cumsum(np.cumsum(q,axis=1,dtype=np.int16),axis=0,dtype=np.int16); P=(q*4).astype('<i2'); P.tofile(f'hum/{c}.p16.bin'); N=np.empty(P.shape,np.int8)
    for k,v in enumerate(P.astype(np.float32)):
        f=np.cross(v[I[:,1]]-v[I[:,0]],v[I[:,2]]-v[I[:,0]]); m=np.stack([sum(np.bincount(I[:,j],f[:,x],nv) for j in range(3)) for x in range(3)],1); m/=np.linalg.norm(m,axis=1)[:,None]+1e-9; N[k]=(np.clip(m,-1,1)*127).astype(np.int8)
    N.tofile(f'hum/{c}.n.bin')
print('people ready:',', '.join(h['clips']))
