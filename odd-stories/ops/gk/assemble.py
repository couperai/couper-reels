"""film.json -> finished film with the game screen (cash, heat, line, timer, map, big words) on EVERY shot.
python3 assemble.py check            share of code / real / Vertex, missing files
python3 assemble.py sheet out.jpg    one picture per shot
python3 assemble.py film out.mp4     render and mux the sound"""
import sys,json,math,functools,os,subprocess,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
F=json.load(open('film.json')); TH=json.load(open('theme.json')); W,H=F.get('size',[1920,1080]); FPS=F.get('fps',30); S=H/1080 if W>H else W/1080; U=W/S
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5)); G,R,Y,WH=hx(TH['good']),hx(TH['bad']),hx(TH['accent']),(255,255,255); COL=dict(g=G,r=R,y=Y,w=WH); sat=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-sat(x))**3
SH=F['shots']; CL=json.load(open('clips.json')); t=0
for s in SH: s['t0']=t; t+=s['dur']; s['t1']=t
END=t
@functools.lru_cache(4000)
def T(txt,z,col,sl=0.):
    f=ImageFont.truetype(TH['font'],int(z)); sw=max(2,int(z*.075)); p=int(z*.4)+8; a,d=f.getmetrics(); w=int(f.getlength(txt))+2*p; h=a+d+2*p; ex=int(sl*h); m=Image.new('L',(w+ex,h),0); o=m.copy(); ImageDraw.Draw(m).text((p,p),txt,font=f,fill=255); ImageDraw.Draw(o).text((p,p),txt,font=f,fill=255,stroke_width=sw); m,o=[np.asarray(x,np.float32)/255 for x in(m,o)]
    if sl: M=np.float32([[1,-sl,sl*h],[0,1,0]]); m,o=[cv2.warpAffine(x,M,(w+ex,h)) for x in(m,o)]
    return m[:,:,None]*np.float32(col)/255+(o*(1-m))[:,:,None]*np.float32([.035,.03,.05]),o[:,:,None],p
def put(c,txt,x,y,z,col,al='c',op=1.,sc=1.,sl=0.):
    if op<=.01 or not txt: return
    P,A,p=T(txt,max(8,int(z*S)),col,sl); x*=S; y*=S
    if sc!=1: P=cv2.resize(P,None,fx=sc,fy=sc); A=cv2.resize(A,None,fx=sc,fy=sc)[:,:,None]; p*=sc
    h,w=A.shape[:2]; x0=int(x-w/2 if al=='c' else x-p if al=='l' else x-w+p); y0=int(y-h/2); a,b,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if a1<=a or b1<=b: return
    q=A[b-y0:b1-y0,a-x0:a1-x0]*op; c[b:b1,a:a1]=c[b:b1,a:a1]*(1-q)+P[b-y0:b1-y0,a-x0:a1-x0]*op
fm=lambda v:('−' if v<0 else '')+TH['cur']+(lambda n:(f'{n:,}' if TH['loc']!='en-IN' or n<1000 else (lambda a,b:(','.join([a[max(0,i-2):i] for i in range(len(a),0,-2)][::-1])+','+b))(str(n)[:-3],str(n)[-3:])))(abs(int(round(v))))
def cover(f):
    h,w=f.shape[:2]; k=max(W/w,H/h); f=cv2.resize(f,(math.ceil(w*k),math.ceil(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); h,w=f.shape[:2]; return f[(h-H)//2:(h-H)//2+H,(w-W)//2:(w-W)//2+W]
_v={}
def vid(p,sec):
    if p not in _v:
        for q in list(_v): _v.pop(q)[0].release()
        c=cv2.VideoCapture(p); _v[p]=[c,-1,None,c.get(5) or 30,int(c.get(7))]
    q=_v[p]; i=max(0,min(int(sec*q[3]),q[4]-1))
    if i!=q[1]:
        if i<q[1] or i>q[1]+8: q[0].set(1,i); q[1]=i-1
        while q[1]<i:
            ok,f=q[0].read(); q[1]+=1
            if ok: q[2]=f
    return cover(cv2.cvtColor(q[2],cv2.COLOR_BGR2RGB)).astype(np.float32)/255
@functools.lru_cache(4)
def still(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB)
def base(s,lt):
    k,p=s['src'].split(':',1); u=lt/s['dur']
    if k=='code': L=CL[p]['dur']; o=s.get('off',0); r=min(1,max(.55,(L-o-.04)/s['dur'])); return vid(f'clips/{p}.mp4',o+lt*r)
    if k=='real': c=vid(p,s.get('off',0)+lt); g=(c@np.float32([.3,.59,.11]))[:,:,None]; return np.clip((g+(c-g)*.55)*.96+.012,0,1)
    im=still(p); h,w=im.shape[:2]; z=1.04+.10*(u if s.get('cam','push')!='pull' else 1-u); a=max(W/w,H/h)*z; dx=dict(left=-.03,right=.03).get(s.get('cam'),0)*(u-.5)*W
    return cv2.warpAffine(im,np.float32([[a,0,W/2-a*w/2+dx],[0,a,H/2-a*h/2]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)/255
def shield(c,x,y,on,blue):
    p=(np.array([[0,-12],[11,-9],[10,3],[6,10],[0,14],[-6,10],[-10,3],[-11,-9]],np.float32)*1.45+[x,y])*S; p=(p*16).astype(np.int32); cv2.polylines(c,[p],True,(.03,.03,.05),max(2,int(7*S)),cv2.LINE_AA,4); cv2.fillPoly(c,[p],((1,1,1) if blue else tuple(v/255 for v in Y)) if on else (.33,.33,.36),cv2.LINE_AA,4)
n=int(300*S); yy,xx=np.mgrid[-n//2:n-n//2,-n//2:n-n//2]/S; RR=np.hypot(xx,yy); AN=np.arctan2(yy,xx); IN=(np.clip(133-RR,0,1)*.93)[:,:,None]; RI=(np.clip(148-RR,0,1)*np.clip(RR-133,0,1))[:,:,None]; RC=np.where((AN>.15)[:,:,None],np.where((xx<0)[:,:,None],np.float32(G)/255,np.float32(Y)/255),np.float32([.05,.05,.07]))
MP=np.zeros((900,900,3),np.float32)+np.float32([.13,.15,.20])
for v in(120,300,470,660,830): cv2.line(MP,(v,0),(v,900),(.42,.45,.53),16,cv2.LINE_AA); cv2.line(MP,(0,v),(900,v),(.42,.45,.53),13,cv2.LINE_AA)
cv2.polylines(MP,[np.int32([[470,900],[470,470],[660,470],[660,0]])],False,tuple(v/255 for v in Y),13,cv2.LINE_AA)
def minimap(c,t,heat,op):
    M=cv2.getRotationMatrix2D((470,560-t*7%160),14*math.sin(t*.13),S); M[:,2]+=[n/2-470,n/2-(560-t*7%160)]; m=cv2.warpAffine(MP,M,(n,n),borderMode=cv2.BORDER_REFLECT)
    for k in range(min(3,heat)): a=t*.5+k*2.1; cv2.circle(m,(int(n/2+88*S*math.cos(a)),int(n/2+88*S*math.sin(a))),int(9*S),(.95,.2,.2) if int(t*3+k)%2 else (.25,.45,1),-1,cv2.LINE_AA)
    cv2.fillPoly(m,[np.int32(np.array([[0,-20],[14,16],[0,7],[-14,16]])*S+n/2)],(1,1,1),cv2.LINE_AA); y0=int(H-335*S); x0=int(55*S); A=(IN+RI)*op; c[y0:y0+n,x0:x0+n]=c[y0:y0+n,x0:x0+n]*(1-A)+(m*IN+RC*RI)*op
def frame(t):
    s=next((q for q in SH if q['t0']<=t<q['t1']),SH[-1]); lt=t-s['t0']; c=base(s,lt).astype(np.float32).copy(); h=s.get('hud') or {}; hv=int(500*S); c[:hv]*=1-.42*(np.linspace(1,0,hv)[:,None,None]**2)*np.linspace(.1,1,W)[None,:,None].astype(np.float32); y=78; X=U-58
    if TH.get('map',True) and not s.get('nomap'): minimap(c,t,h.get('heat',0),sat((lt-3.5)/.3) if s.get('place') else 1)
    if 'cash' in h: v=h['cash']; v=v[0]+(v[1]-v[0])*eo((lt-.3)/1.1) if isinstance(v,list) else v; put(c,fm(v),X,y,98,R if v<0 else G,'r'); y+=88
    if 'heat' in h: [shield(c,X-18-q*46,y-6,q<h['heat'],h['heat']==5 and math.sin(t*9.5)>0) for q in range(5)]; y+=62
    if h.get('line'): a,b,k=(h['line']+['y'])[:3]; put(c,b,X,y,58,COL[k],'r'); put(c,a,X-ImageFont.truetype(TH['font'],58).getlength(b)-22,y,58,WH,'r')
    if h.get('timer'): r=max(0,h['timer'][0]-lt); ty=300 if H>W else 0; put(c,f'{int(r//3600):02d}:{int(r//60%60):02d}:{int(r%60):02d}',U/2,92+ty,110,R if r<600 else WH); put(c,h['timer'][1],U/2,186+ty,42,Y)
    if s.get('place'): a=sat(lt/.25)*sat((3.4-lt)/.3); put(c,s['place'][0],70,H/S-155,84,WH,'l',a); put(c,s['place'][1],72,H/S-80,46,Y,'l',a)
    if s.get('hint'): put(c,s['hint'],U/2,H/S-(400 if H>W else 95),50,Y,'c',sat((lt-.2)/.15))
    b=s.get('big')
    if b and lt>=b[1]:
        d=lt-b[1]; k=sat(d/.1); l=(c@np.float32([.3,.59,.11]))[:,:,None]; c=c*(1-.9*k)+l*.55*k; yb=H/S*.52; c*=1-.7*k*np.exp(-((np.arange(H)/S-yb)/150)**4)[:,None,None].astype(np.float32); z=300
        while ImageFont.truetype(TH['font'],z).getlength(b[0])>U*.82: z-=8
        put(c,b[0],U/2,yb,z,COL[b[2]],'c',sat(d/.04),1+1.2*(1-sat(d/.14))**2,.12); put(c,b[3] if len(b)>3 else '',U/2,yb+z*.5+55,62,WH,'c',sat((d-.32)/.12))
    return (np.clip(c,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'check'
    if m=='check':
        q={}; miss=[]
        for s in SH:
            k,p=s['src'].split(':',1); q[k]=q.get(k,0)+s['dur']; f=f'clips/{p}.mp4' if k=='code' else p
            if not os.path.exists(f): miss.append(f)
        print(f'{END:.1f} s, {len(SH)} shots |',' '.join(f'{k} {v/END*100:.0f}%' for k,v in q.items()),'| target: code 80, real 10-12, vertex 8-10'); print('missing:',miss or 'nothing')
    elif m=='sheet':
        a=[cv2.resize(frame(min(s['t1']-.02,s['t0']+s['dur']*.7)),(480,int(480*H/W))) for s in SH]; n=math.ceil(len(a)/4); a+=[np.zeros_like(a[0])]*(n*4-len(a)); cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(a[i*4:i*4+4]) for i in range(n)]),cv2.COLOR_RGB2BGR))
    else:
        o=sys.argv[2]; snd=F.get('sound'); snd=snd if snd and os.path.exists(snd) else None
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']+(['-i',snd] if snd else [])+['-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p']+(['-c:a','aac','-b:a','256k','-shortest'] if snd else [])+['-movflags','+faststart',o],stdin=subprocess.PIPE)
        for i in range(int(END*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait(); print('done',o,p.returncode)
