# builds rigged game people from MakeHuman CC0 data -> gk/hum2/NAME.bin + NAME.json
import numpy as np,json,re,sys,os
from scipy import sparse
D='/home/claude/odd/mh/makehuman/makehuman/data/';OUT='/home/claude/odd/gk/hum2/';os.makedirs(OUT,exist_ok=True)
V=[];F=[];G=[];g=''
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '): F.append([int(x.split('/')[0])-1 for x in l.split()[1:]]);G.append(g)
V=np.array(V);G=np.array(G);Fq=np.array([f if len(f)==4 else f+[f[-1]] for f in F])
SK=json.load(open(D+'rigs/default.mhskel'));WT=json.load(open(D+'rigs/default_weights.mhw'))['weights']
def tg(p):
    d=np.zeros_like(V)
    for l in open(D+'targets/'+p+'.target'):
        if l[0]!='#' and l.strip(): a=l.split();d[int(a[0])]=[float(x) for x in a[1:4]]
    return d
KEEP=['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head','jaw']
for s in 'LR':
    KEEP+=[b+'.'+s for b in ['clavicle','shoulder01','upperarm01','upperarm02','lowerarm01','lowerarm02','wrist']+[f'finger{i}-{j}' for i in range(1,6) for j in(1,2,3)]+['upperleg01','upperleg02','lowerleg01','lowerleg02','foot']]
par={b:SK['bones'][b]['parent'] for b in SK['bones']}
def up(b):
    while b not in KEEP: b=par[b]
    return b
KEEP=[b for b in KEEP if b in par]
W0=np.zeros((len(V),len(KEEP)))
for b,ws in WT.items():
    k=KEEP.index(up(b))
    for v,w in ws: W0[v,k]+=w
W0/=np.maximum(W0.sum(1,keepdims=True),1e-9)
U='expression/units/caucasian/'
MO={'blinkL':[('eye-left-closure',1)],'blinkR':[('eye-right-closure',1)],'wide':[('eye-left-opened-up',1),('eye-right-opened-up',1)],'browUp':[('eyebrows-left-up',1),('eyebrows-right-up',1)],'browIn':[('eyebrows-left-inner-up',1),('eyebrows-right-inner-up',1)],'browDn':[('eyebrows-left-down',1),('eyebrows-right-down',1)],'smile':[('mouth-corner-puller',1)],'open':[('mouth-open',1)],'sad':[('mouth-depression',1)],'oo':[('mouth-pursing',1)]}
def cc(f,nv):
    """one Catmull-Clark step as sparse matrix, quads (tri = repeated last index)"""
    nf=len(f);E={};fe=[]
    for i,q in enumerate(f):
        r=[]
        for a,b in zip(q,np.roll(q,-1)):
            if a==b: r.append(-1);continue
            k=(min(a,b),max(a,b));E.setdefault(k,[len(E),[]])[1].append(i);r.append(E[k][0])
        fe.append(r)
    R=[];Cc=[];X=[];put=lambda r,c,x:(R.append(r),Cc.append(c),X.append(x));ne=len(E);deg=[len(set(q)) for q in f]
    for i,q in enumerate(f):
        for a in set(q): put(nv+ne+i,a,1/deg[i])
    vn={};vf={};bd={}
    for (a,b),(e,fs) in E.items():
        if len(fs)==2:
            put(nv+e,a,.25);put(nv+e,b,.25)
            for i in fs:
                for c in set(f[i]): put(nv+e,c,.25/deg[i])
        else: put(nv+e,a,.5);put(nv+e,b,.5);bd.setdefault(a,[]).append(b);bd.setdefault(b,[]).append(a)
        vn.setdefault(a,[]).append(b);vn.setdefault(b,[]).append(a)
    for i,q in enumerate(f):
        for a in set(q): vf.setdefault(a,[]).append(i)
    for a in range(nv):
        if a in bd and len(bd[a])==2: put(a,a,.75);[put(a,b,.125) for b in bd[a]]
        elif a in bd or a not in vn: put(a,a,1)
        else:
            n=len(vn[a]);put(a,a,(n-3)/n+2/(2*n)*1.0)
            for b in vn[a]: put(a,b,2/(2*n*n))
            for i in vf[a]:
                for c in set(f[i]): put(a,c,1/(n*n)/deg[i])
    S=sparse.csr_matrix((X,(R,Cc)),shape=(nv+ne+nf,nv));o=[]
    for i,q in enumerate(f):
        m=[k for k in range(4) if q[k]!=q[(k+1)%4]];n=len(m)
        for j in range(n): k=m[j];p=m[j-1];o.append([q[k],nv+fe[i][k],nv+ne+i,nv+fe[i][p]])
    return S,np.array(o)
def sub(sel): u,i=np.unique(Fq[sel],return_inverse=True);return u,i.reshape(-1,4)
def nrm(P,f):
    n=np.zeros_like(P);a,b,c,d=(P[f[:,k]] for k in range(4));q=np.cross(c-a,d-b);[np.add.at(n,f[:,k],q) for k in range(4)];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def adj(f,n):
    e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]);e=e[e[:,0]!=e[:,1]];A=sparse.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr();A.data[:]=1;return sparse.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def bedge(f):
    c={}
    for q in f:
        for a,b in zip(q,np.roll(q,-1)):
            if a!=b: c.setdefault((min(a,b),max(a,b)),[]).append((a,b))
    return [x[0] for x in c.values() if len(x)==1]
def noise(P,s,seed=0):
    r=np.random.default_rng(seed);o=0
    for k in range(5): d=r.normal(size=3);d/=np.linalg.norm(d);o=o+np.sin(P@d*s*(1+.35*k)+r.uniform(0,6))
    return o/5
def build(name,o):
    P=V.copy();T=o['targets']
    for t,w in T: P=P+w*tg(t)
    P=P/10
    J=lambda n:P[np.unique(Fq[G==n])].mean(0)
    hW=W0[:,[KEEP.index(k) for k in('head','jaw')]].sum(1)
    for s in 'LR': pass
    # helper geometry of eyes/teeth gets head weight already through weights
    nk=P[SK['joints']['head____head']].mean(0);hs=o.get('head',1.15);ty=np.clip((P[:,1]-nk[1]+.03)/.09,0,1)*(np.abs(P[:,0])<.2);ty=ty*ty*(3-2*ty);isj=np.array([True]*len(P));k=ty*(hs-1);P=nk+(P-nk)*(1+k)[:,None]
    for s,sx in(('l',1),('r',-1)):
        e=P[np.unique(Fq[G==f'helper-{s}-eye'])];c=(e.min(0)+e.max(0))/2;es=o.get('eye',1.2)-1
        d=np.linalg.norm((P-c)/np.array([1.15,1,1.6]),axis=1);w=np.exp(-(d/.030)**2)*(P[:,2]>c[2]-.03);ii=np.unique(Fq[G==f'helper-{s}-eye']);w[ii]=1;P=P+(P-c)*(w*es)[:,None]
    for s in 'LR':
        wr=P[SK['joints'][f'wrist.{s}____head']].mean(0);el=P[SK['joints'][f'lowerarm01.{s}____head']].mean(0);ax=wr-el;ax/=np.linalg.norm(ax);q=np.clip(((P-wr)@ax+.02)/.05,0,1)*(np.linalg.norm(P-wr,axis=1)<.26);P=wr+(P-wr)*(1+q*(o.get('hand',1.1)-1))[:,None]
    jt={b:P[SK['joints'][SK['bones'][b]['head']]].mean(0) for b in KEEP};jtail={b:P[SK['joints'][SK['bones'][b]['tail']]].mean(0) for b in KEEP}
    eyes=[]
    for s in 'lr': e=P[np.unique(Fq[G==f'helper-{s}-eye'])];eyes.append([*((e.min(0)+e.max(0))/2),float((e.max(0)-e.min(0))[:2].mean()/2)])
    M={}
    for k_,L in MO.items():
        d=0
        for t,w in L: d=d+w*tg(U+t)
        M[k_]=d/10*(1+ty*(hs-1))[:,None]
    def loc(t,q=.5):
        d=np.linalg.norm(tg(t),axis=1);d[np.unique(Fq[G!='body'])]=0;i=np.where(d>d.max()*q)[0];return P[i].mean(0),P[i].min(0),P[i].max(0)
    md=tg(U+'mouth-open')[:,1].copy();bv=np.zeros(len(P),bool);bv[np.unique(Fq[G=='body'])]=1;mid=bv&(np.abs(P[:,0])<.02)&(P[:,2]>eyes[0][2]-.02)
    lo_=mid&(md<md[mid].min()*.6);up_=mid&(md>md[mid].min()*.2)&(P[:,1]<eyes[0][1]-.04);lipy=float(P[lo_,1].max());lipz=float(P[lo_,2].max());nz=loc('nose/nose-point-up',.75)[0]
    print('lip',round(lipy-eyes[0][1],4),'nose',np.round(nz-[0,eyes[0][1],0],4),'mouthw',loc(U+'mouth-corner-puller',.5)[1:],'brow',loc(U+'eyebrows-left-up',.6)[0]-[0,eyes[0][1],0])
    parts=[]
    def add(tag,u,f,Q,W,Mm,shrink=None,thick=0,lv=1):
        if thick: # turn open edges inward so cloth has thickness
            n=nrm(Q,f);be=bedge(f);bv=sorted({a for e in be for a in e});mp={a:len(Q)+i for i,a in enumerate(bv)};Q=np.vstack([Q,Q[bv]-n[bv]*thick]);W=np.vstack([W,W[bv]]);Mm={k:np.vstack([m,m[bv]]) for k,m in Mm.items()};f=np.vstack([f,[[b,a,mp[a],mp[b]] for a,b in be]])
        for _ in range(lv): S,f2=cc(f,len(Q));Q=S@Q;W=S@W;Mm={k:S@m for k,m in Mm.items()};f=f2
        parts.append((tag,f,Q,W,Mm))
    fc=P[Fq].mean(1);fW=W0[Fq].mean(1);wi=lambda *b:fW[:,[KEEP.index(x) for x in b]].sum(1)
    headf=wi('head','jaw');hand=sum(fW[:,i] for i,b in enumerate(KEEP) if b.startswith(('wrist','finger')));body=G=='body'
    ny=jt['neck01'][1];slv=o.get('sleeve',1.0) # 1 = long sleeve, .45 = short
    def armpos(c):
        r=np.full(len(c),-1.)
        for s,sx in(('L',1),('R',-1)):
            a,b_,c_=jt[f'upperarm01.{s}'],jt[f'lowerarm01.{s}'],jt[f'wrist.{s}'];l1,l2=np.linalg.norm(b_-a),np.linalg.norm(c_-b_);u1=((c-a)@(b_-a))/l1**2;u2=((c-b_)@(c_-b_))/l2**2;m=c[:,0]*sx>min(abs(a[0]),.9)*.9;t=np.where(u2>0,.5+.5*u2,.5*u1);r=np.where(m,t,r)
        return r
    ap=armpos(fc);legb=sum(fW[:,i] for i,b in enumerate(KEEP) if 'leg' in b or 'foot' in b);waist=jt['spine05'][1]+.00
    armw=sum(fW[:,i] for i,b in enumerate(KEEP) if b.startswith(('upperarm','lowerarm','wrist','finger')))
    vis=body&((ap>slv-.07)&(armw>.3)|(fc[:,1]>ny-.05)&(armw<.3)&(np.abs(fc[:,0])<.14)|(headf>.3))
    u,f=sub(vis);add('skin',u,f,P[u],W0[u],{k:m[u] for k,m in M.items()})
    for h,tag in(('helper-upper-teeth','teeth'),('helper-lower-teeth','teeth'),('helper-tongue','tongue')):
        u,f=sub(G==h);add(tag,u,f,P[u],W0[u],{k:m[u] for k,m in M.items()})
    tt=G=='helper-tights'
    def cloth(tag,sel,off,smooth,wr,thick=.006,seed=1,lv=1,fn=None):
        u,f=sub(sel);Q=P[u].copy();A=adj(f,len(u));n=nrm(Q,f)
        for _ in range(smooth): Q=Q*.5+(A@Q)*.5
        n=nrm(Q,f);Q=P[u]*.25+Q*.75;Q=Q+n*(off+wr*noise(P[u],26,seed)+wr*.7*noise(P[u]*[1,2.2,1],48,seed+1))[:,None]
        if fn is not None: Q=fn(Q,u,n)
        add(tag,u,f,Q,W0[u],{},thick=thick,lv=lv);return u,f,Q
    top=tt&(legb<.55)&(fc[:,1]>waist-.10)&((ap<slv)|(armw<.3))&(fc[:,1]<ny+o.get('collar',.005))
    cloth('top',top,o.get('fit',.014),6,.0035)
    low=tt&((fc[:,1]<waist+.06)&(armw<.2))&(fc[:,1]>jt['foot.L'][1]-.01);cloth('pant',low,.006,5,.003,seed=7)
    sh=tt&(fc[:,1]<jt['foot.L'][1]+.03);fl=P[np.unique(Fq[sh]),1].min()
    cloth('shoe',sh,.010,4,0,fn=lambda Q,u,n:np.c_[Q[:,0],np.maximum(Q[:,1],fl-.012),Q[:,2]])
    if o.get('apron'):
        tv=np.unique(Fq[tt&(armw<.25)]);TP=P[tv];y0,y1=jt['spine01'][1]-.015,waist-.34;nx,nyy=34,54;yy=np.linspace(y0,y1,nyy);Q=[]
        for y in yy:
            hw=.105+.095*np.clip((waist+.20-y)/.06,0,1)**1.5
            for x in np.linspace(-hw,hw,nx):
                yq=max(y,waist-.10);d=np.hypot(TP[:,0]-x,TP[:,1]-yq);Q.append([x,y,TP[np.argsort(d)[:7],2].max()])
        Q=np.array(Q);zz=Q[:,2].reshape(nyy,nx)
        for _ in range(26):
            p_=np.pad(zz,1,mode='edge');zz=(p_[:-2,1:-1]+p_[2:,1:-1]+p_[1:-1,:-2]+p_[1:-1,2:]+2*zz)/6
        lo=np.clip((waist-.02-yy)/.3,0,1)[:,None];xx=Q[:,0].reshape(nyy,nx);zz=zz+.030+lo*(.012*np.sin(xx*48)+.02);Q[:,2]=zz.ravel()
        f=np.array([[i*nx+j,(i+1)*nx+j,(i+1)*nx+j+1,i*nx+j+1] for i in range(nyy-1) for j in range(nx-1)]);W=W0[tv[[np.argmin(((TP-[q[0],max(q[1],waist-.02),q[2]])**2).sum(1)) for q in Q]]];lg=[i for i,b in enumerate(KEEP) if 'leg' in b];W=W.copy();W[:,KEEP.index('root')]+=W[:,lg].sum(1);W[:,lg]=0
        add('apron',None,f,Q,W,{},thick=.006,lv=1)
    # hair, brows, moustache: lifted patches of the head skin, they follow every expression
    ey=(eyes[0][1]+eyes[1][1])/2;ez=eyes[0][2];hx=fc-np.array([0,ey,nk[2]]);sc=hs*o.get('hsz',1)
    def patch(tag,sel,off,wr,sm=2,seed=3,fr=90,lv=1,edge=True):
        sel=body&(headf>.5)&sel
        if tag=='hair':
            from scipy.sparse.csgraph import connected_components as CCo
            u,f=sub(sel);A_=adj(f,len(u));_,lb=CCo(A_,directed=False);big=np.bincount(lb).argmax();ix=np.where(sel)[0][lb[f[:,0]]==big];sel=np.zeros(len(Fq),bool);sel[ix]=True
        u,f=sub(sel)
        if not len(f): return
        Q=P[u].copy();n=nrm(Q,f);A=adj(f,len(u));bl=bedge(f);be={a for e in bl for a in e};bn={}
        for a_,b_ in bl: bn.setdefault(a_,[]).append(b_);bn.setdefault(b_,[]).append(a_)
        for _ in range(7 if tag=='hair' else 1):
            Qo=Q.copy()
            for a_,bs in bn.items():
                d_=Qo[bs].mean(0)-Qo[a_];Q[a_]=Qo[a_]+.5*(d_-n[a_]*(d_@n[a_]));b=np.array([0. if i in be else 1. for i in range(len(u))]);h=b.copy()
        for _ in range(sm): h=np.minimum(h,A@h*1.0)*.5+h*.5
        nn=n.copy()
        for _ in range(4): nn=nn*.5+(A@nn)*.5
        nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);Q=Q+nn*((off*h+(-.002 if edge else 0)*(1-b))+wr*h*noise(P[u],fr,seed))[:,None]
        add(tag,u,f,Q,W0[u],{k:m[u] for k,m in M.items()},lv=lv)
    X,Y,Z=hx.T;ear_=tg('ears/l-ear-scale-incr')+tg('ears/r-ear-scale-incr');el_=np.linalg.norm(ear_,axis=1);earf=(el_[Fq].mean(1)>el_.max()*.28);earn=(el_[Fq].mean(1)>el_.max()*.55);ec=np.abs(hx[earf]).mean(0)*[1,0,0]+hx[earf].mean(0)*[0,1,1];e0,e1=hx[earf].min(0),hx[earf].max(0);print('ear',ec.round(3),e0.round(3),e1.round(3),'top',round(float(Y[body&(headf>.9)].max()),3),'zmin',round(float(Z[body&(headf>.9)].min()),3));nose=P[body_v][P[body_v][:,2].argmax()] if 0 else None
    bh=.021*sc
    if o.get('browh'): patch('brow',(np.abs(np.abs(X)-.040)<o.get('browl',.023))&(np.abs(Y-.030-.10*np.minimum(0,np.abs(X)-.040)+.28*np.maximum(0,np.abs(X)-.050))<o.get('browh',.0055))&(Z>.05),o.get('browoff',.0045),.0012,1,lv=2)
    if o.get('stache'):
        my=P[SK['joints']['oris05____tail']].mean(0)[1]-ey if 0 else None
        ly=lipy-ey;ny_=nz[1]-ey-.006;aX=np.abs(X);patch('stache',(aX<.050)&(Y>ly+.0045-.45*np.maximum(0,aX-.016))&(Y<np.minimum(ny_,ly+.030-.42*aX))&(Z>.05),.0150,.0028,1,lv=2,fr=150)
    hr=o.get('hair');
    topy=P[np.unique(Fq[body&(headf>.9)]),1].max()-ey
    ear=earf
    if hr=='fringe':
        bz=np.clip((.0-Z)/.06,0,1);patch('hair',(Z<.040)&(Y>.030-.085*bz)&(Y<.078+.026*bz-.45*np.maximum(0,Z))&~((np.abs(Z)<.05)&(Y<.030)),.024,.010,2,fr=60)
    if hr in('short','bun','curl','long'):
        line=.050*sc+.25*np.maximum(0,-.0);patch('hair',((Y>np.where(Z>.03*sc,.044*sc-.6*np.maximum(0,np.abs(X)-.05*sc),-.045*sc if hr!='short' else -.03*sc)))&~ear&~((Z>.055*sc)&(Y<.041*sc))&~((Z>.032*sc)&(Y<.02*sc)),{'short':.017,'bun':.014,'curl':.034,'long':.018}[hr],{'short':.004,'bun':.002,'curl':.014,'long':.003}[hr],3,fr=60 if hr=='curl' else 90)
    if o.get('maskgeo'):
        patch('mask',(np.abs(Y-.002)<.026*sc)&(np.linalg.norm((hx[:,:2]-[eyes[0][0],0])*[1,1.5],axis=1)>.0185*sc*o.get('eye',1.2))&(np.linalg.norm((hx[:,:2]-[eyes[1][0],0])*[1,1.5],axis=1)>.0185*sc*o.get('eye',1.2))&~ear&(Z>-.02),.0035,0,0,edge=False)
    nP=sum(len(p[2]) for p in parts);pos=np.zeros((nP,3),np.float32);si=np.zeros((nP,4),np.uint8);sw=np.zeros((nP,4),np.float32);mk=list(MO);mor=np.zeros((len(mk),nP,3),np.float32);idx=[];grp=[];b=0;ni=0;nor=np.zeros((nP,3),np.float32)
    for tag,f,Q,W,Mm in parts:
        n=len(Q);pos[b:b+n]=Q;nor[b:b+n]=nrm(Q,f);o4=np.argsort(-W,1)[:,:4];w4=np.take_along_axis(W,o4,1);w4/=np.maximum(w4.sum(1,keepdims=True),1e-9);si[b:b+n]=o4;sw[b:b+n]=w4
        for i,k_ in enumerate(mk):
            if k_ in Mm: mor[i,b:b+n]=Mm[k_]
        t=np.vstack([f[:,[0,1,2]],f[:,[0,2,3]]]);t=t[(t[:,0]!=t[:,2])&(t[:,1]!=t[:,2])]+b;idx.append(t);grp.append([tag,ni,t.size]);ni+=t.size;b+=n
    idx=np.vstack(idx).astype(np.uint32)
    with open(OUT+name+'.bin','wb') as fo:
        for a in(pos,nor,sw,mor,idx,si): fo.write(a.tobytes())
    json.dump(dict(nv=nP,ni=int(idx.size),grp=grp,morph=mk,bones=[[k,KEEP.index(up(par[k])) if par[k] else -1,*jt[k].round(5).tolist(),*jtail[k].round(5).tolist()] for k in KEEP],eyes=eyes,top=float(P[np.unique(Fq[body]),1].max()),floor=float(fl),mouth=[0,float(lipy),float(lipz)]),open(OUT+name+'.json','w'))
    print(name,nP,'verts',idx.size//3,'tris',[(g_[0],g_[2]//3) for g_ in grp],'eyes',np.round(eyes[0],3),'h',round(float(P[np.unique(Fq[body]),1].max()-fl),2))
MA='macrodetails/'
PPL={
'bill':dict(targets=[(MA+'caucasian-male-old',.38),(MA+'caucasian-male-young',.62),(MA+'universal-male-old-averagemuscle-averageweight',.05),(MA+'universal-male-old-averagemuscle-maxweight',.55),(MA+'universal-male-young-averagemuscle-maxweight',.45),('nose/nose-volume-incr',.9),('head/head-round',.7),('cheek/l-cheek-volume-incr',.9),('cheek/r-cheek-volume-incr',.9),('chin/chin-width-incr',.4)],head=1.30,eye=1.34,hand=1.14,hair='fringe',stache=1,apron=1,sleeve=.62,fit=.016,browoff=.0095,browh=.0105,browl=.027),
'thief':dict(targets=[(MA+'caucasian-male-young',1),(MA+'universal-male-young-averagemuscle-averageweight',1)],head=1.27,eye=1.32,hand=1.12,hair='short',sleeve=.97,fit=.017,collar=.03),
}
def mix(g,age,eth,w=.4,mu='average',lo=None):
    lo=lo or ('max' if w>0 else 'min');w=abs(w);return [(MA+f'{eth}-{g}-{age}',1),(MA+f'universal-{g}-{age}-{mu}muscle-averageweight',1-w),(MA+f'universal-{g}-{age}-{mu}muscle-{lo}weight',w)]
PPL.update({
'mia':dict(targets=mix('female','child','caucasian',.2),head=1.18,eye=1.30,hand=1.1,hair='long',sleeve=.45,fit=.013,browoff=.005),
'leo':dict(targets=mix('male','child','african',.1),head=1.20,eye=1.30,hand=1.1,hair='curl',sleeve=.45,fit=.014,browoff=.0055),
'ava':dict(targets=mix('female','young','asian',.1),head=1.24,eye=1.34,hand=1.1,hair='bun',sleeve=.97,fit=.012,browoff=.005),
'sam':dict(targets=mix('male','young','caucasian',.6),head=1.26,eye=1.30,hand=1.12,hair='short',sleeve=.97,fit=.015,browoff=.0055,browh=.0075),
'zoe':dict(targets=[(MA+'african-female-old',.6),(MA+'african-female-young',.4),(MA+'universal-female-old-averagemuscle-averageweight',.6),(MA+'universal-female-old-averagemuscle-maxweight',.4)],head=1.26,eye=1.32,hand=1.1,hair='bun',sleeve=.97,fit=.014,browoff=.0055),
'ben':dict(targets=mix('male','child','asian',.5),head=1.20,eye=1.30,hand=1.1,hair='short',sleeve=.45,fit=.014,browoff=.0055)})
PPL.update({
'jay':dict(targets=mix('male','young','caucasian',.15),head=1.24,eye=1.28,hand=1.14,hair='short',sleeve=.97,fit=.018,browoff=.0055,browh=.0075),
'capt':dict(targets=[(MA+'caucasian-male-old',.5),(MA+'caucasian-male-young',.5),(MA+'universal-male-old-averagemuscle-averageweight',.5),(MA+'universal-male-young-averagemuscle-averageweight',.5)],head=1.24,eye=1.28,hand=1.14,hair='short',sleeve=.62,fit=.015,browoff=.0065,browh=.0085)})
if __name__=='__main__':
    for n in sys.argv[1:] or PPL: build(n,PPL[n])
