# variants: pencil / foil = base + loop line inserted; *_ig = cold open + base
import sys
exec(open('rc30r.py').read().split("if __name__=='__main__'")[0]);base=frame
BC={'pencil':round(6.13*30),'foil':round(4.76*30)};SG={'pencil_o':'NO','pencil_k':'NK','foil_o':'FO','foil_k':'FO'}
SJ={s:json.load(open(f'../d30r/t_{s}.json')) for s in SG};BJ={k:json.load(open(f'../d30r/t_{k}.json')) for k in BC}
def seg(s,i):
    n=SG[s];u=i/30;k=s.split('_')[0]
    if n not in CN: CN[n]=len(os.listdir(VF+n))
    im=cv2.imread(f'{VF}{n}/f_{min(i,CN[n]-1):05d}.jpg');w=lambda q:[x for x in list(AL[s]['L'].values())[0] if x[0].lower().startswith(q)][0][1]+.05
    z=1+.05*max(0,1-u/.16)**2;sx=sy=0
    isk=s=='foil_k'
    for t0,am in {'NO':[(.02,16),(w('never') if n=='NO' else 9,14)],'FO':[(1.98,26)],'NK':[],'FK':[]}[n]:
        if 0<=u-t0<.6: e=am*math.exp(-6*(u-t0));sx+=e*math.sin((u-t0)*70);sy+=e*math.cos((u-t0)*88);z=max(z,1.03)
    if z>1.001: im=cv2.warpAffine(im,np.array([[z,0,min(0,max(W-W*z,W*.5*(1-z)+sx))],[0,z,min(0,max(H-H*z,H*.45*(1-z)+sy))]],np.float32),(W,H),borderMode=cv2.BORDER_REPLICATE)
    im=cv2.addWeighted(im,1.22,cv2.GaussianBlur(im,(0,0),2),-.22,3);p=Image.fromarray(im[...,::-1].copy());d=ImageDraw.Draw(p);K=lambda t0:back(R(u,t0-.05,t0+.18))
    if n=='NO': top(d,'WHAT IS THIS LINE?',120,Yl,1) if u<w('never')-.05 else top(d,'NEVER NOTICED IT?',125,(255,80,60),back(R(u,w('never')-.05,w('never')+.12),2.2))
    if n=='FO' and not isk: top(d,'WRONG SIDE?',150,Yl,1) if u<1.96 else top(d,'STUCK!',210,(255,80,60),back(R(u,1.96,2.1),2.2))
    if n=='NK': fitp(d,W/2-20,140,'CLUE: ON YOUR PENCIL',90,DK,Yl,K(w('clue'))) if u<w("i'll")-.05 else fitp(d,W/2-20,140,'WATCH TILL THE END',92,CR,RD,K(w("i'll")))
    if isk: fitp(d,W/2-20,140,'ONE FOIL IS DIFFERENT',90,DK,Yl,K(w('one'))) if u<w('wait')-.05 else fitp(d,W/2-20,140,'WAIT FOR IT...',112,CR,RD,K(w('wait')))
    (cap if n in('NK','NO') else capL)(d,u,SJ[s]['caps']);p.paste(logo,(W-120,40),lm);return p
for k in BC:
    for c in BJ[k]['caps']:
        if c[0][1]<BC[k]/30<c[-1][2]+.25: c[-1][2]=BC[k]/30-.26
def nf(s): return round(SJ[s]['D']*30)
def total(v):
    k=v.split('_')[0];return int(BJ[k]['D']*30)+nf(k+('_o' if v.endswith('_ig') else '_k'))
def fr(v,i):
    k=v.split('_')[0];ig=v.endswith('_ig')
    if i==0: return Image.open(f'../d30r/cover_{k}.jpg').convert('RGB')
    if ig: m=nf(k+'_o');return seg(k+'_o',i) if i<m else base(k,BJ[k],max(1,i-m))
    c=BC[k];m=nf(k+'_k');return base(k,BJ[k],i) if i<c else seg(k+'_k',i-c) if i<c+m else base(k,BJ[k],i-m)
if __name__=='__main__':
    v=sys.argv[1]
    if sys.argv[2]=='still':
        ts=[float(q) for q in sys.argv[3:]];S=Image.new('RGB',(8*240,(len(ts)+7)//8*428))
        for i,t in enumerate(ts): S.paste(fr(v,round(t*30)).resize((238,424)),(i%8*240,i//8*428))
        S.save(f'../d30r/sv_{v}.jpg',quality=90)
    else:
        o=f'../d30r/V_{v}.mp4';q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i ../d30r/A_{v}.wav -c:v libx264 -crf 20 -preset fast -maxrate 12M -bufsize 24M -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -shortest -movflags +faststart {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for i in range(total(v)): q.stdin.write(fr(v,i).tobytes())
        q.stdin.close();assert q.wait()==0;os.rename(o+'.tmp.mp4',o);print('ok',o)
