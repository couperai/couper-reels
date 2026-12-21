import numpy as np, cv2, sys, os, json
from scipy import ndimage
def key(img):
    b,g,r=[img[...,i].astype(np.float32) for i in range(3)]
    # greenness: g much larger than r and b
    gs = g - np.maximum(r,b)
    a = np.clip(255 - (gs-25)*255/45, 0, 255).astype(np.uint8)   # gs<=25 opaque, >=70 transparent
    # despill
    out=img.copy().astype(np.float32)
    lim=np.maximum(r,b)
    out[...,1]=np.where(g>lim, lim, g)
    return out.clip(0,255).astype(np.uint8), a
def save(img,a,path,pad=6):
    ys,xs=np.where(a>40)
    y0,y1,x0,x1=max(0,ys.min()-pad),min(a.shape[0],ys.max()+pad),max(0,xs.min()-pad),min(a.shape[1],xs.max()+pad)
    rgba=np.dstack([img[...,2],img[...,1],img[...,0],a])[y0:y1,x0:x1]
    cv2.imwrite(path, cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
    return (x1-x0,y1-y0)
NAMES=['neutral','thumbs','explain','point','shock','think','shrug','sad','angry','celebrate']
def grid(src,outdir):
    os.makedirs(outdir,exist_ok=True)
    img=cv2.imread(src); im2,a=key(img)
    m=a>128; H,W=a.shape; ch=H/2
    centers=[W*(k+0.5)/5 for k in range(5)]
    res={}
    for row in range(2):
        band=np.zeros_like(m); y0,y1=int(row*ch),int((row+1)*ch); band[y0:y1]=m[y0:y1]
        col=band.sum(0).astype(float)
        cuts=[0]
        for k in range(4):
            lo,hi=int(centers[k]+90),int(centers[k+1]-90)
            seg=col[lo:hi]; cuts.append(lo+int(np.argmin(seg)))
        cuts.append(W)
        for k in range(5):
            mm=np.zeros_like(m); mm[y0:y1,cuts[k]:cuts[k+1]]=band[y0:y1,cuts[k]:cuts[k+1]]
            lab,n=ndimage.label(mm)
            if n==0: continue
            er=ndimage.binary_erosion(mm,iterations=9); lab,n=ndimage.label(er)
            sizes=ndimage.sum(er,lab,range(1,n+1)); keep=ndimage.binary_dilation(lab==int(np.argmax(sizes))+1,iterations=12)&mm
            keep=ndimage.binary_dilation(keep,iterations=3)&(np.arange(W)[None,:]>=cuts[k])&(np.arange(W)[None,:]<cuts[k+1])
            keep[:y0]=0; keep[y1:]=0
            aa=np.where(keep,a,0).astype(np.uint8)
            res[NAMES[row*5+k]]=save(im2,aa,f'{outdir}/{NAMES[row*5+k]}.png')
    return res
def single(src,out):
    img=cv2.imread(src); im2,a=key(img)
    m=a>128; lab,n=ndimage.label(m); sizes=ndimage.sum(m,lab,range(1,n+1)); big=np.argmax(sizes)+1
    mm=ndimage.binary_dilation(lab==big,iterations=3); aa=np.where(mm,a,0).astype(np.uint8)
    return save(im2,aa,out)
U='/mnt/user-data/uploads/'
print('black_full',grid(U+'28ea4e7d-image.jpg','black_full'))
print('black_half',grid(U+'b08e92db-image.jpg','black_half'))
print('orange_half',grid(U+'60d09c2c-image.jpg','orange_half'))
print('orange_full',grid(U+'2467ac48-image.jpg','orange_full'))
os.makedirs('singles',exist_ok=True)
print(single(U+'61279ed2-image.jpg','black_full/stand_hd.png'))
print(single(U+'d7c078d9-image.jpg','orange_half/laptop.png'))
print(single(U+'0a243fe1-image.jpg','orange_half/phone.png'))
