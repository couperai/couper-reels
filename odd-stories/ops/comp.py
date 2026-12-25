import subprocess,sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080;FO={}
def F(s,w=700): return FO.setdefault((s,w),ImageFont.truetype(f'fr{w}.ttf',s))
CR=(255,243,220);OR=(255,140,32);DK=(8,30,32)
P=[("You press the button.",.10,1.15),("You wait.",1.40,1.98),("The light changes.",2.50,3.47),("You didn't do that.",3.95,5.16),("In New York City,",5.45,6.52),("most of these buttons",6.56,7.42),("were switched off",7.46,8.40),("decades ago.",8.53,9.30),("The city knew.",9.60,10.43),("They left them up",10.70,11.28),("anyway.",11.30,11.78),("And the reason...",12.05,12.85),("has a price tag.",13.05,14.09)]
CUT=[0,1.30,2.45,3.10,3.85,5.35,7.0,9.45,10.60,11.95]
logo=Image.open('../Odd_Stories_Explained_Logo.png').convert('RGB').resize((84,84),Image.LANCZOS);lm=Image.new('L',(336,336),0);ImageDraw.Draw(lm).ellipse((0,0,335,335),fill=255);lm=lm.resize((84,84))
def out(d,xy,s,f,fill,sw,ext=5,anchor='ls'):
    d.text((xy[0],xy[1]+ext),s,font=f,fill=DK,stroke_width=sw,stroke_fill=DK,anchor=anchor);d.text(xy,s,font=f,fill=fill,stroke_width=sw,stroke_fill=DK,anchor=anchor)
def back(x): x=min(max(x,0),1);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def cap(d,t):
    for s,a,b in P:
        if a-.04<=t<b+.16:
            ws=s.split();tot=sum(len(w)+1.5 for w in ws);acc=0;cur=0
            for i,w in enumerate(ws):
                if t>=a+(b-a)*acc/tot: cur=i
                acc+=len(w)+1.5
            z=int(86*(.86+.14*back((t-a+.04)/.14)));f=F(z);sp=f.getlength(' ')*1.1;tw=sum(f.getlength(w.upper()) for w in ws)+sp*(len(ws)-1);x=W/2-tw/2
            y=1000
            for i,w in enumerate(ws): out(d,(x,y),w.upper(),f,OR if i==cur else CR,9);x+=f.getlength(w.upper())+sp
            return
def label(d,x,y,s,t0,t,f=52,c=CR,bg=DK):
    k=back((t-t0)/.2)
    if t<t0 or k<=0: return
    ff=F(max(8,int(f*k)));w=ff.getlength(s);h=f*k;d.rounded_rectangle((x-w/2-24*k,y-h*.72,x+w/2+24*k,y+h*.72),18*k,fill=bg,outline=DK,width=5);d.text((x,y),s,font=ff,fill=c,anchor='mm')
def frame(n):
    t=n/30;src=min(n//2,224);im=cv2.imread(f'fr/{src:04d}.png');im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.2),-.35,0)
    lc=max(c for c in CUT if c<=t+1e-6);k=t-lc;z=1+.05*max(0,1-k/.16)**2
    if 4.10<=t<4.45: z+=.03*np.sin((t-4.10)*60)*np.exp(-(t-4.1)*12)
    if z!=1: M=cv2.getRotationMatrix2D((W/2,H/2),0,z);im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p)
    if 5.45<=t<7.0: label(d,310,120,'NEW YORK CITY',5.5,t,64,CR,(15,76,74))
    if 7.05<=t<8.02: label(d,L6[0][0],L6[0][1],'YOU',7.1,t,50,CR,(214,92,10));label(d,L6[1][0],L6[1][1],'THE TIMER (REAL BOSS)',7.28,t,50,CR,(15,76,74))
    if 8.55<=t<9.45: label(d,960,190,'BY THE LATE 1980s',8.55,t,84,(255,255,255),(176,24,24))
    if 9.75<=t<10.6: d.text((40,1050),'Source: NYC DOT figures via The New York Times, Feb 27, 2004',font=F(27,600),fill=CR,stroke_width=3,stroke_fill=DK,anchor='ls')
    cap(d,t);p.paste(logo,(W-84-36,32),lm)
    return p
L6=[(370,815),(1590,815)]
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[float(x) for x in sys.argv[2:]];S=Image.new('RGB',(1920,(len(ts)+2)//3*362))
        for i,t in enumerate(ts): S.paste(frame(round(t*30)).resize((638,359)),(i%3*640,i//3*362))
        S.save('csheet.png')
    else:
        q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i mix.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 15 out_tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(450): q.stdin.write(frame(n).tobytes())
        q.stdin.close();q.wait();os.rename('out_tmp.mp4','Odd_Stories_Sample.mp4');print('ok',q.returncode)
