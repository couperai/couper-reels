import sys,re
_s=open('rc29.py').read();_h=_s[:_s.index('def alt(x)')].replace('../d29/','../d30r/').replace("('plane','battery')","('pencil','foil')").replace("'plane','battery'","'pencil','foil'");exec(_h)
_m=_s[_s.index('_c=open('):_s.index('ZC=dict(')];exec(_m)
G2=lambda k,s:Wd(k,*s)
P=lambda l,s,q=0:Wd('pencil',l,s,q)
Fo=lambda l,s,q=0:Wd('foil',l,s,q)
ZC=dict(N1=(.55,.5),F1=(.5,.45))
PUN={'N1':[(.72,1.12,.5,.36),(1.12,1.30,.5,.36)],'N3':[(P('a','try')-.05,1.12,.5,.72),(P('a','drill')-.05,1.20,.5,.62)],'N2':[(P('h','pencil')-.03,1.10,.5,.34)],'N8':[(P('d','sandwich')-.03,1.10,.5,.40)],'N10':[(P('f','wood')-.03,1.07,.5,.5)],'F1':[(.92,1.09,.3,.36),(Fo('h','accident')-.03,1.20,.5,.30)],'F9':[(Fo('f','twin')-.03,1.07,.5,.42)],'F8':[(Fo('e','dull')-.03,1.10,.5,.33)],'F10':[(Fo('g','either')-.03,1.05,.5,.5)]}
SHK=dict(N1=[(.05,18),(.72,12),(1.12,16)],N3=[(P('a','try')-.05,12),(P('a','drill')-.05,16)],N4=[(4.53+.66,26)],N5=[(7.77,18)],N7=[(13.25,26)],N10=[(19.45,14)],N12=[(26.10,16)],F1=[(.05,12),(.92,12)],F3=[(Fo('b','thinner',0)-.12,14),(Fo('b','thinner',1)-.12,18)],F5=[(9.46,24)],F12=[(28.08,12)])
_n2=dict(globals());exec(_c.replace('y=1445','y=1670'),_n2);capB=_n2['cap']
def srcl(d,s): d.text((40,1800),s,font=F(28,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
def fitp(d,x,y,s,z,tc,bg,k,mx=790):
    while F(z).getlength(s)>mx-70: z-=2
    pill(d,x,y,s,z,tc,bg,k)
def top(d,s,z,c,k,mx=800,x=W/2-20,y=140):
    while F(z).getlength(s)>mx: z-=2
    txt(d,(x,y),s,z*k,c,16,ext=8)
def bub(d,x,y,s,c,k,tail):
    if k<.05: return
    f=F(int(64*k)+1);w=f.getlength(s)/2+34*k;h=58*k;d.polygon([(x+tail*30*k,y+h-6),(x+tail*95*k,y+h+66*k),(x+tail*88*k,y+h-6)],fill=DK);d.rounded_rectangle((x-w-6,y-h-6,x+w+6,y+h+6),34,fill=DK);d.rounded_rectangle((x-w,y-h,x+w,y+h),30,fill=CR);d.text((x,y),s,font=f,fill=c,anchor='mm')
def tick(d,x,y,k):
    if k<.05: return
    a=62*k;d.ellipse((x-a-7,y-a-7,x+a+7,y+a+7),fill=DK);d.ellipse((x-a,y-a,x+a,y+a),fill=GR);d.line([(x-a*.48,y+a*.02),(x-a*.12,y+a*.40),(x+a*.52,y-a*.36)],fill=CR,width=max(2,int(17*k)),joint='curve')
CN={}
def frame(k,J,N):
    cv_=f'../d30r/cover_{k}.jpg'
    if N<1 and os.path.exists(cv_): return Image.open(cv_).convert('RGB')
    x=N/30;n,a=[c for c in CUT[k] if c[1]<=x+1e-6][-1]
    if n=='END': n,a=CUT[k][-2]
    u=x-a
    if n not in CN: CN[n]=len(os.listdir(VF+n))
    im=cv2.imread(f'{VF}{n}/f_{min(int(u*30+.5),CN[n]-1):05d}.jpg');z=1.0+.05*max(0,1-u/.16)**2;cx,cy=ZC.get(n,(.5,.45));sx=sy=0
    for t0,q,qx,qy in PUN.get(n,[]):
        if x>=t0: e=back(R(x,t0,t0+.16),1.6);z,cx,cy=1+(q-1)*e+.012*(x-t0),qx,qy
    for t0,am in SHK.get(n,[]):
        s=x-t0
        if 0<=s<.6: sx+=am*math.exp(-6*s)*math.sin(s*70);sy+=am*math.exp(-6*s)*math.cos(s*88);z=max(z,1.03)
    if z>1.001:
        tx=min(0,max(W-W*z,W*cx*(1-z)+sx));ty=min(0,max(H-H*z,H*cy*(1-z)+sy));im=cv2.warpAffine(im,np.array([[z,0,tx],[0,z,ty]],np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    im=cv2.addWeighted(im,1.22,cv2.GaussianBlur(im,(0,0),2),-.22,3);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);w=lambda l,s,q=0:Wd(k,l,s,q);K=lambda t0:back(R(x,t0-.05,t0+.2));A=lambda l:L0(k,l)
    if n in('N1','N2'): top(d,'HOW DID THE LEAD GET IN?',112,Yl,1)
    if n=='N3': fitp(d,W/2-20,140,'7 INCHES OF WOOD',88,DK,CR,K(w('a','drill')))
    if n=='N4' and x>=5.17: top(d,'OOPS.',210,(255,80,60),back(R(x,5.17,5.33),2.2))
    if n=='N5':
        if x>=w('b','cheat')-.05 and x<w('b','flat')-.05: fitp(d,W/2-20,140,'THEY CHEAT',104,CR,RD,K(w('b','cheat')))
        elif x>=w('b','flat')-.05: fitp(d,W/2-20,140,'1 FLAT BOARD',100,DK,CR,K(w('b','flat')))
    if n=='N6': c=max(1,min(8,1+int((x-w('b','cut'))/.13)));fitp(d,W/2-20,140,f'{c} GROOVE'+('S' if c>1 else ''),110,DK,Yl,1+(.06 if c<8 and int(x*15)%2 else 0))
    if n=='N7':
        if x<w('c','then')-.04: c=max(1,min(8,1+int((x-a-.36)/.055)));fitp(d,W/2-20,140,f'{c} LEAD'+('S' if c>1 else ''),110,CR,(32,34,40),1)
        elif x<w('c','then...')-.04: fitp(d,W/2-20,140,'+ GLUE',120,DK,CR,K(w('c','glue')))
        else: fitp(d,W/2-20,140,'+ SECOND BOARD',100,DK,Yl,K(w('c','second')))
    if n=='N8' and x>=w('d','sandwich')-.04: top(d,'A SANDWICH!',190,Yl,back(R(x,w('d','sandwich')-.04,w('d','sandwich')+.12),2.2))
    if n=='N9':
        if x>=w('e','eight')-.05: fitp(d,W/2-20,140,'8 PENCILS',120,DK,Yl,K(w('e','eight')))
        srcl(d,'Sources: Pencils.com, Encyclopedia.com')
    if n=='N10': fitp(d,W/2-20,140,'LEAD WENT IN? NOPE',88,CR,RD,K(w('f','never'))) if x<w('f','wood')-.05 else fitp(d,W/2-20,140,'WOOD WENT AROUND IT',88,DK,GR,K(w('f','wood')))
    if n=='N11': fitp(d,W/2-20,140,'CHECK YOUR PENCIL',90,DK,CR,K(A('g')+.1)) if x<w('g','see')-.05 else fitp(d,W/2-20,140,'SEE THE LINE?',112,DK,Yl,K(w('g','see')))
    if n=='F1' or (n=='F12' and u>3.64):
        q=1 if n=='F1' else back(R(u,3.64,3.8));y0=0 if n=='F1' and x<w('h','accident')-.03 else 50 if n=='F1' else 0
        fitp(d,800,1290+y0,'DULL',84,CR,(70,76,82),q);fitp(d,275,1290+y0,'SHINY',84,DK,(235,242,250),q)
    if n=='F1': top(d,'WHY IS ONE SIDE SHINY?',112,Yl,1) if x<w('h','accident')-.04 else top(d,'AN ACCIDENT.',170,(255,80,60),back(R(x,w('h','accident')-.04,w('h','accident')+.12),2.2))
    if n=='F2': bub(d,275,215,'SHINY SIDE IN!',(20,110,190),back(R(x,w('a','fights')-.08,w('a','fights')+.1),2),-.3);bub(d,770,345,'DULL SIDE IN!',RD,back(R(x,w('a','which')-.08,w('a','which')+.1),2),.4)
    if n=='F3':
        t1,t2=w('b','thinner',0)-.05,w('b','thinner',1)-.05
        if x<t1: fitp(d,W/2-20,140,'GIANT ROLLERS',104,DK,CR,K(w('b','giant'))) if x>=w('b','giant')-.05 else None
        else: top(d,'THINNER' if x<t2 else 'THINNER!',140 if x<t2 else 165,Yl,back(R(x,t1 if x<t2 else t2,(t1 if x<t2 else t2)+.14),2.2))
    if n=='F5': fitp(d,W/2-20,140,'TOO THIN...',110,DK,CR,K(w('c','thin'))) if w('c','thin')-.05<=x<9.45 else top(d,'RIP!',230,(255,80,60),back(R(x,9.45,9.6),2.2)) if x>=9.45 else None
    if n=='F6': fitp(d,W/2-20,140,'THE CHEAT',112,CR,RD,K(w('d','cheat'))) if x<w('d','two')-.05 else fitp(d,W/2-20,140,'2 SHEETS AT ONCE',98,DK,Yl,K(w('d','two')))
    if n=='F7': fitp(d,W/2-20,140,'OUTSIDE: TOUCHES STEEL',84,DK,CR,K(A('e')+.1)) if x<w('e','shiny')-.05 else top(d,'SHINY!',165,(225,240,255),back(R(x,w('e','shiny')-.04,w('e','shiny')+.12),2.2))
    if n=='F8': fitp(d,W/2-20,140,'INSIDE: TOUCHES FOIL',88,DK,CR,K(w('e','inside'))) if x<w('e','dull')-.05 else top(d,'DULL.',165,(170,178,186),back(R(x,w('e','dull')-.04,w('e','dull')+.12),2.2))
    if n=='F9': fitp(d,W/2-20,140,'PULLED APART',108,DK,CR,K(w('f','pulled'))) if x<w('f','twin')-.05 else top(d,'YOUR FOIL HAD A TWIN',150,Yl,back(R(x,w('f','twin')-.04,w('f','twin')+.14),2))
    if n=='F10':
        e=w('g','either')
        if x<e-.05: fitp(d,W/2-20,140,'WHICH SIDE IS RIGHT?',92,DK,Yl,K(A('g')+.1))
        else: fitp(d,W/2-20,140,'REGULAR FOIL: EITHER ONE',84,DK,GR,K(e));tick(d,255,1190,back(R(x,e,e+.18),2.2));tick(d,825,1190,back(R(x,e+.14,e+.32),2.2))
        srcl(d,'Source: Reynolds Brands')
    if n=='F11': fitp(d,W/2-20,140,'NONSTICK: DULL SIDE TO FOOD',80,CR,RD,K(w('g','nonstick')));srcl(d,'Reynolds Wrap nonstick. Check your box.')
    if n in('N12','F12'):
        for q,(s,ky,c) in enumerate((('COMMENT','comment',TL),('FOLLOW','follow',(200,24,24)),('SHARE','send',(214,92,10)))):
            t0=w('z',ky)
            if x>=t0: pill(d,[180,480,770][q],130,s,54,WH,c,back(R(x,t0,t0+.25),2.4)*(1+(.03*math.sin(x*7) if q==1 else 0)))
        if x<w('z','comment')-.05: fitp(d,W/2-20,130,'FOUND THE LINE?' if k=='pencil' else 'SHINY OR DULL?',104,DK,Yl,K(A('z')))
        else: txt(d,(W/2-60,212),'@OddStoriesExplained',44,CR,7)
    (capB if n=='F1' or n=='F12' and u>3.6 else capL if n in('N3','N4','N5','N6','N7','N9','N10','N11','F1','F3','F6','F7','F8','F10','F11') else cap)(d,x,J['caps']);p.paste(logo,(W-120,40),lm);return p
if __name__=='__main__':
    k=sys.argv[1];J=json.load(open(f'../d30r/t_{k}.json'))
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(8*240,(len(ts)+7)//8*428))
        for i,t in enumerate(ts): S.paste(frame(k,J,round(t*30)).resize((238,424)),(i%8*240,i//8*428))
        S.save(f'../d30r/sheet_{k}.jpg',quality=90)
    else:
        o=f'../d30r/reel_{k}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d30r/a_{k}.wav -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(int(J['D']*30)): q.stdin.write(frame(k,J,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
