import sys,os,json,math,subprocess;W2='/home/claude/odd/w2/';os.chdir('/home/claude/odd/full');sys.path.insert(0,'.')
import gfx,cv2,numpy as np
from gfx import *
from PIL import Image,ImageDraw
VF='/home/claude/odd/gk/lf/';L=json.load(open(W2+'al.json'))['open']['L'];D=43.0;Yl=(255,214,40)
st=lambda l,s,q=0:[x for x in L[l] if x[0].lower().startswith(s)][q][1]
CUT=[('O1',0),('O2',5.30),('O3',10.60),('O4',17.93),('O5',24.71),('O6',26.50),('O7',33.07),('O8',36.31)];CN={}
C=[]
for l,q in L.items():
    c=[]
    for i,x in enumerate(q):
        c.append(x)
        if x[0][-1] in '.,?!' or (len(c)>=5 and len(q)-i-1>1): C.append(c);c=[]
    if c: C.append(c)
SH=[(15.86,16),(19.45,10),(26.04,18)]
logo=Image.open('/home/claude/Odd_Stories_Explained_Logo.png').convert('RGB').resize((84,84),Image.LANCZOS);lm=Image.new('L',(336,336),0);ImageDraw.Draw(lm).ellipse((0,0,335,335),fill=255);lm=lm.resize((84,84))
def frame(N):
    x=N/30;n,a=[c for c in CUT if c[1]<=x+1e-6][-1];u=x-a
    if n not in CN: CN[n]=len(os.listdir(VF+n+'v'))
    im=cv2.imread(f'{VF}{n}v/f_{min(int(u*30+.5),CN[n]-1):05d}.jpg');sx=sy=0;z=1
    for t0,am in SH:
        k=x-t0
        if 0<=k<.6: z=1.02;sx+=am*math.exp(-6*k)*math.sin(k*70);sy+=am*math.exp(-6*k)*math.cos(k*88)
    if z>1: im=cv2.warpAffine(im,np.array([[z,0,W*.5*(1-z)+sx],[0,z,H*.5*(1-z)+sy]],np.float32),(W,H),borderMode=cv2.BORDER_REPLICATE)
    im=cv2.addWeighted(im,1.18,cv2.GaussianBlur(im,(0,0),1.6),-.18,2);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p)
    for j,c in enumerate(C):
        t0=c[0][1]-.04;e=c[-1][2]+.25
        if j+1<len(C): e=min(e,C[j+1][0][1]-.04)
        if t0<=x<e:
            f=F(64);ws=[q[0].replace('...','') for q in c];sp=f.getlength(' ');X=W/2-(sum(f.getlength(s) for s in ws)+sp*(len(ws)-1))/2;cur=max([k for k,q in enumerate(c) if x>=q[1]-.02] or [0])
            for k,s in enumerate(ws): d.text((X,985),s,font=f,fill=Yl if k==cur else CR,stroke_width=8,stroke_fill=DK,anchor='lm');X+=f.getlength(s)+sp
    p.paste(logo,(W-120,32),lm)
    q=max(0,1-x/.12) if x<.12 else 0
    if q: p=Image.blend(p,Image.new('RGB',p.size,(0,0,0)),q)
    return p
if __name__=='__main__':
    N=int(D*30);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -i {W2}A_open.wav -c:v libx264 -preset medium -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart {W2}Bank_Film_Opening.mp4',shell=True,stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(frame(k).tobytes())
    p.stdin.close();p.wait();print('ok')
