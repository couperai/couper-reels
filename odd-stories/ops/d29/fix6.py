import cv2,numpy as np
im=cv2.imread('raw_cover_battery2.png');S=4
W,H=300,450
p=np.zeros((H,W,3),np.float32);p[:]=(18,22,30)
def cyl(x0,x1,y0,y1,dim):
    x=np.arange(W);u=np.clip((x-(x0+x1)/2)/((x1-x0)/2),-1,1);n=np.sqrt(1-u**2)
    sh=.22+.55*n**1.2+.55*np.exp(-((u+.35)/.16)**2)+.22*np.exp(-((u-.62)/.12)**2)
    m=(x>x0)&(x<x1)
    col=np.array([196,206,214])*sh[:,None]*dim+np.array([10,60,120])*np.exp(-((u-.75)/.2)**2)[:,None]*dim
    for y in range(H):
        lo=y0+10*(1-n);hi=y1+12*n
        k=m&(y>lo)&(y<hi);p[y,k]=np.clip(col[k],0,255)
    c=((x0+x1)//2,y0+6);cv2.ellipse(p,c,((x1-x0)//2-3,13),0,0,360,tuple(float(v*dim) for v in(205,216,224)),-1,cv2.LINE_AA);cv2.ellipse(p,c,(16,6),0,0,360,tuple(float(v*dim) for v in(120,150,170)),-1,cv2.LINE_AA);cv2.ellipse(p,(c[0],c[1]-4),(14,5),0,0,360,tuple(float(v*dim) for v in(230,240,246)),-1,cv2.LINE_AA)
for i in range(3): cyl(18+i*92,102+i*92,52,300,.62)
for i in range(3): cyl(10+i*95,102+i*95,150,H-24,1.0)
big=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
q=np.float32([(172,914),(283,835),(379,966),(272,1064)])*S
M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),q)
sz=(big.shape[1],big.shape[0]);w=cv2.warpPerspective(np.clip(p,0,255).astype(np.uint8),M,sz,flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.full((H,W),255,np.uint8),M,sz)
m=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
o=(big*(1-m)+w*m).astype(np.uint8);cv2.polylines(o,[q.astype(np.int32)],True,(14,20,34),9,cv2.LINE_AA)
o=cv2.resize(o,None,fx=1/S,fy=1/S,interpolation=cv2.INTER_AREA);cv2.imwrite('raw_cover_battery3.png',o);cv2.imwrite('/tmp/c.jpg',o[700:1200,0:768])
