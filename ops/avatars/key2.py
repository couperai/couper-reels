# v2 cutout (22 Dec): no erosion/opening (kept fingers), 2x Lanczos upscale + light sharpen, soft matte + despill
import numpy as np, cv2, os
from scipy import ndimage
NAMES=['neutral','thumbs','explain','point','shock','think','shrug','sad','angry','celebrate']
def prep(img):
    up=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    bl=cv2.GaussianBlur(up,(0,0),1.2); up=cv2.addWeighted(up,1.35,bl,-0.35,0)
    return up
def key(img):
    b,g,r=[img[...,i].astype(np.float32) for i in range(3)]
    gs=g-np.maximum(r,b)
    a=np.clip(255-(gs-18)*255/42,0,255)
    out=img.astype(np.float32); lim=np.maximum(r,b)
    out[...,1]=np.where(g>lim,lim,g)   # despill
    return out.clip(0,255).astype(np.uint8), a.astype(np.uint8)
def save(img,a,path,pad=8):
    ys,xs=np.where(a>30)
    y0,y1,x0,x1=max(0,ys.min()-pad),min(a.shape[0],ys.max()+pad),max(0,xs.min()-pad),min(a.shape[1],xs.max()+pad)
    rgba=np.dstack([img,a])[y0:y1,x0:x1]
    cv2.imwrite(path,rgba); return (x1-x0,y1-y0)
def sel(mask,keep_min):
    lab,n=ndimage.label(mask); 
    if n==0: return mask
    sz=ndimage.sum(mask,lab,range(1,n+1)); big=max(sz)
    ok=[i+1 for i,s in enumerate(sz) if s>=keep_min]
    return np.isin(lab,ok)
def grid(src,outdir,merged_rows=False):
    os.makedirs(outdir,exist_ok=True)
    img=prep(cv2.imread(src)); im2,a=key(img); H,W=a.shape; ch=H/2
    m=a>100; res={}
    centers=[W*(k+0.5)/5 for k in range(5)]
    for row in range(2):
        y0,y1=int(row*ch),int((row+1)*ch)
        band=np.zeros_like(m); band[y0:y1]=m[y0:y1]
        if not merged_rows:
            lab,n=ndimage.label(band); sz=ndimage.sum(band,lab,range(1,n+1))
            for k in range(5):
                cm=np.zeros_like(m)
                for i,s in enumerate(sz):
                    if s<400: continue
                    xs=np.where((lab==i+1).any(0))[0]; cx=xs.mean()
                    if int(cx//(W/5))==k: cm|=(lab==i+1)
                cm=ndimage.binary_dilation(cm,iterations=2)
                res[NAMES[row*5+k]]=save(im2,np.where(cm,a,0).astype(np.uint8),f'{outdir}/{NAMES[row*5+k]}.png')
        else:
            col=band.sum(0).astype(float); cuts=[0]
            for k in range(4):
                lo,hi=int(centers[k]+180),int(centers[k+1]-180); cuts.append(lo+int(np.argmin(col[lo:hi])))
            cuts.append(W)
            for k in range(5):
                cm=np.zeros_like(m); cm[y0:y1,cuts[k]:cuts[k+1]]=band[y0:y1,cuts[k]:cuts[k+1]]
                cm=sel(cm,3000); cm=ndimage.binary_dilation(cm,iterations=2); cm[:, :cuts[k]]=0; cm[:, cuts[k+1]:]=0
                res[NAMES[row*5+k]]=save(im2,np.where(cm,a,0).astype(np.uint8),f'{outdir}/{NAMES[row*5+k]}.png')
    return res
def single(src,out):
    img=prep(cv2.imread(src)); im2,a=key(img); m=sel(a>100,3000); m=ndimage.binary_dilation(m,iterations=2)
    return save(im2,np.where(m,a,0).astype(np.uint8),out)
U='/mnt/user-data/uploads/'
for d in ['v2/black_full','v2/black_half','v2/orange_half','v2/orange_full']: os.makedirs(d,exist_ok=True)
print(grid(U+'28ea4e7d-image.jpg','v2/black_full'))
print(grid(U+'2467ac48-image.jpg','v2/orange_full'))
print(grid(U+'b08e92db-image.jpg','v2/black_half',True))
print(grid(U+'60d09c2c-image.jpg','v2/orange_half',True))
print(single(U+'61279ed2-image.jpg','v2/black_full/stand.png'))
print(single(U+'d7c078d9-image.jpg','v2/orange_half/laptop.png'))
print(single(U+'0a243fe1-image.jpg','v2/orange_half/phone.png'))
