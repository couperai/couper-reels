import numpy as np,cv2,random
D='/home/claude/assets3d/HumanGenWeb/data/skins/'
def bl(a,b,w,o,gain=(1,1,1),face=None):
    A=cv2.imread(D+a).astype(np.float32);B=cv2.imread(D+b).astype(np.float32)
    # multiply-lighten style mix in log space keeps pores
    M=np.exp((1-w)*np.log(A+1)+w*np.log(B+1))-1;M*=np.array(gain[::-1],np.float32)
    cv2.imwrite('tex/'+o+'.jpg',np.clip(M,0,255).astype(np.uint8),[1,94])
m='middleage_caucasian_male.jpg';am='middleage_african_male.jpg'
bl(m,am,.34,'ramesh',(1.02,1,.97));bl('middleage_asian_male.jpg',am,.52,'k2',(1.02,1,.95));bl('young_caucasian_male.jpg','young_african_male.jpg',.46,'k1');bl('young_caucasian_male2.jpg','young_african_male.jpg',.38,'k3');bl('old_caucasian_male.jpg','old_african_male.jpg',.26,'sharma');bl('young_asian_female.jpg','young_african_female.jpg',.26,'beti',(1.03,1,.95))
# stubble, moustache shadow, brows in rotated face space
rng=np.random.default_rng(3)
def face(o,stub=.35,mous=0,col=(22,24,30),seed=1):
    rng=np.random.default_rng(seed);A=cv2.imread(f'tex/{o}.jpg');R=cv2.rotate(A[850:1300,1580:2048],cv2.ROTATE_90_CLOCKWISE);S=4;R=cv2.resize(R,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype(np.float32);L=np.zeros(R.shape[:2],np.uint8)
    def jaw(x,y):
        dx=abs(x-241);return (y>258+0*dx and dx<150 and y>300-.0*dx-(dx-60)*1.0*(dx>60) and y<395) or (y>224 and y<256 and dx<62) or (y>296 and dx<70 and y<395)
    n=0
    while n<int(9000*stub):
        x,y=rng.uniform(90,392),rng.uniform(150,398)
        if not jaw(x,y):continue
        n+=1;a=rng.uniform(.9,2.2);l=rng.uniform(1.2,2.8);cv2.line(L,(int(x*S),int(y*S)),(int((x+l*np.cos(a))*S),int((y+l*np.sin(a))*S)),int(rng.uniform(40,120)),1,cv2.LINE_AA)
    if mous:
        for _ in range(900):
            s=rng.choice([-1,1]);u=rng.uniform(0,1);x=241+s*u*62;y=rng.uniform(234,250-3*u)+u*u*30;l=rng.uniform(5,11);cv2.line(L,(int(x*S),int(y*S)),(int((x+s*l*(.35+.5*u))*S),int((y+l*.8)*S)),int(rng.uniform(60,140)),2,cv2.LINE_AA)
    a=cv2.GaussianBlur(L,(0,0),1.1).astype(np.float32)[...,None]/255;R=R*(1-a)+np.array(col,np.float32)*a;R=cv2.resize(R,(450,468),interpolation=cv2.INTER_AREA);A[850:1300,1580:2048]=cv2.rotate(np.clip(R,0,255).astype(np.uint8),cv2.ROTATE_90_COUNTERCLOCKWISE);cv2.imwrite(f'tex/{o}.jpg',A,[1,95])
face('ramesh',.5,1);face('k2',.7,1,(60,64,70),2);face('k1',.6,0,seed=4);face('k3',.25,0,seed=5);face('sharma',.35,0,(150,155,160),6)
