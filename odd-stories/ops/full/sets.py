import sys,os,time
from lib import *
import random
FPS=10
E3=lambda x:1-(1-min(max(x,0),1))**3
def SM(x): x=min(max(x,0),1);return x*x*(3-2*x)
def back(x): x=min(max(x,0),1);c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
R=lambda t,a,b:min(max((t-a)/(b-a),0),1)
Y=lambda:mat('yel',(1,.76,.08),.35,spec=.5);BK=lambda:mat('blk',(.07,.09,.10),.4);ST=lambda:mat('steel',(.62,.66,.68),.3,spec=.7)
def bldg(x,y,w,d,h,col,k):
    b=box((x,y,h/2),(w,d,h),mat(f'br{k}',col,.8,brick=2.2),ol=.03,bev=0)
    box((x,y,h+.12),(w+.25,d+.25,.28),mat('corn',(.93,.86,.74),.7),ol=.02)
    rnd=random.Random(k);nx=max(2,int(w/1.15));nz=int((h-2.4)/1.5)
    for face in(0,1):
        n=nx if face==0 else max(2,int(d/1.3))
        for i in range(n):
            for j in range(nz):
                z=2.9+j*1.5;lit=rnd.random()<.45;m=mat('wl',(1,.78,.36),.3,em=.7) if lit else mat('wd',(.16,.36,.42),.12,spec=.8)
                if face==0:
                    px=x-w/2+(i+.5)*w/n;box((px,y-d/2-.02,z),(.62,.08,.92),mat('fr',(.95,.90,.80),.6),ol=0,bev=0);box((px,y-d/2-.05,z),(.48,.08,.78),m,ol=0,bev=0);box((px,y-d/2-.08,z-.5),(.76,.16,.08),mat('fr'),ol=0,bev=0)
                else:
                    sx=-1 if x>0 else 1;py=y-d/2+(i+.5)*d/n;box((x+sx*(w/2+.02),py,z),(.08,.62,.92),mat('fr',(.95,.90,.80)),ol=0,bev=0);box((x+sx*(w/2+.05),py,z),(.08,.48,.78),m,ol=0,bev=0)
    # shopfront
    aw=mat(f'aw{k%3}',[(.92,.30,.16),(.10,.50,.47),(1,.62,.12)][k%3],.6)
    box((x,y-d/2-.04,1.05),(w*.86,.1,1.7),mat('shop',(1,.80,.45),.2,em=.6),ol=.012,bev=0);box((x,y-d/2-.4,2.1),(w*.94,.8,.12),aw,ol=.014,rot=(.35,0,0))
    for q in range(3): box((x-w*.43+w*.86*(q+.0)/2,y-d/2-.1,1.05),(.09,.12,1.8),mat('fr',(.95,.9,.8)),ol=0,bev=0)
def cab(x,y,dirx=1):
    c=empty((x,y,0));y_=Y();box((0,0,.55),(2.5,1.05,.5),y_,c,ol=.02,bev=.12);box((-.1*dirx,0,1.0),(1.35,.92,.5),y_,c,ol=.02,bev=.15);box((-.1*dirx,-.0,1.0),(1.22,.96,.34),mat('wd',(.16,.36,.42),.12,spec=.8),c,ol=0,bev=.05)
    box((-.1*dirx,0,1.36),(.55,.25,.2),mat('taxi',(1,1,1),.4,img='t_taxi.png',em=0),c,ol=.012,bev=.03);t=plane((-.1*dirx,-.132,1.36),(.5,.18),mat('taxi2',img='t_taxi.png',em=.6),par=c)
    for sx in(-1,1):
        for sy in(-1,1): cyl((.75*sx,.45*sy,.28),.28,.2,BK(),c,rot=(math.pi/2,0,0),ol=.012,bev=.04);cyl((.75*sx,.56*sy,.28),.13,.02,ST(),c,rot=(math.pi/2,0,0),ol=0)
    for k in range(9):
        box((-1.0+.25*k,-.53,.60 if k%2 else .66),(.12,.02,.06),BK(),c,ol=0,bev=0)
    sph((1.24*dirx,-.35,.6),(.05,.1,.09),mat('hl2',(1,.95,.7),em=2),c,ol=.006,seg=16)
    return c
def button(x,y,z0=0,face=0,box_z=1.02,sc=1,pole=2.6):
    g=empty((x,y,z0));g.rotation_euler=(0,0,face)
    cyl((0,.09,pole/2),.055,pole,mat('pole',(.10,.30,.29),.4,spec=.5),g,ol=.009);cyl((0,.09,.06),.13,.12,mat('pole'),g,ol=.009,bev=.02)
    box((0,-.02,box_z),(.26,.13,.34),Y(),g,ol=.010,bev=.035);tor((0,-.092,box_z),.085,.018,ST(),g,rot=(math.pi/2,0,0),ol=.005)
    for sx in(-1,1):
        for sz in(-1,1): sph((.10*sx,-.088,box_z+.135*sz),(.014,.008,.014),ST(),g,ol=0,seg=12)
    b=empty((0,0,0),g);cyl((0,-.105,box_z),.068,.06,ST(),b,rot=(math.pi/2,0,0),ol=.006,bev=.014);
    s=plane((0,-.035,box_z+.43),(.33,.44),mat('sign',img='t_sign.png',em=.15,rough=.5),par=g);box((0,-.018,box_z+.43),(.36,.02,.47),BK(),g,ol=.006,bev=.01)
    return g,b
def pedsig(x,y,z=2.75,face=0,par=None,sc=1):
    g=empty((x,y,z),par);g.rotation_euler=(0,0,face);g.scale=(sc,)*3
    box((0,.12,0),(.62,.28,.62),mat('sbox',(.10,.12,.13),.45),g,ol=.016,bev=.05);box((0,-.12,.33),(.66,.3,.04),mat('sbox'),g,ol=.01,bev=.01)
    for sx in(-1,1): box((.32*sx,-.10,.18),(.04,.26,.32),mat('sbox'),g,ol=.008,bev=.01)
    h=plane((0,-.028,0),(.5,.5),mat('sh',img='t_hand.png',em=2.6),par=g);w=plane((0,-.030,0),(.5,.5),mat('sw',img='t_walk.png',em=2.2),par=g);o=plane((0,-.026,0),(.5,.5),mat('so',img='t_off.png'),par=g)
    def st(k): h.hide_render=k!='hand';w.hide_render=k!='walk'
    st('hand');return g,st
def street(night=False,rich=True):
    if night: world((.03,.10,.16),(.10,.24,.28),.55);sun((.9,.1,-.7),.5,(.55,.75,1))
    else: world((.36,.72,.84),(.98,.90,.76),1.0);sun((.72,.18,.62),4.2)
    plane((0,8,-.12),(60,60),mat('road',(.23,.27,.30),.85,noise=5),rot=(0,0,0))
    box((0,-1.6,-.07),(60,6.4,.16),mat('walk',(.80,.76,.69),.85,noise=3),ol=.012,bev=.02);box((0,1.62,-.055),(60,.16,.17),mat('curb',(.90,.86,.78),.8),ol=.01,bev=.03)
    for i in range(-14,15): box((i*1.3,-1.6,.0105),(.025,6.3,.004),mat('joint',(.55,.52,.47)),ol=0,bev=0)
    for j in(-3.2,-1.6,0): box((0,j,.0105),(60,.025,.004),mat('joint'),ol=0,bev=0)
    for i in range(7): box((1.6,2.2+i*.95,-.112),(2.6,.5,.012),mat('zebra',(.97,.95,.88),.7),ol=0,bev=0)
    box((0,10.6,-.05),(60,3.2,.2),mat('walk'),ol=.012,bev=.02)
    if rich:
        cols=[(.76,.36,.26),(.88,.66,.42),(.36,.55,.55),(.80,.45,.32),(.62,.30,.28),(.90,.78,.58)]
        x=-19
        for k in range(8):
            w=[4.6,5.4,4.2,5.0][k%4];bldg(x+w/2,14.2,w,4.2,[10,13,8.6,15,11,9,12.4,10][k],cols[k%6],k);x+=w+.12
        for x in(-7.5,7.2): 
            cyl((x,10,1.0),.11,2.0,mat('trunk',(.42,.27,.18),.9),ol=.012)
            for q in((0,0,2.7,1.0),(-.6,.1,2.4,.7),(.6,0,2.4,.75),(.1,-.3,3.3,.75)): sph((x+q[0],10+q[1],q[2]),q[3],mat('leaf',(.16,.55,.42),.8,noise=4),ol=.02,seg=24)
def hydrant(x,y):
    m=mat('hyd',(.90,.22,.12),.35,spec=.5);cyl((x,y,.25),.12,.5,m,ol=.01,bev=.02);sph((x,y,.5),(.13,.13,.1),m,ol=.01,seg=24);cyl((x,y,.32),.06,.36,m,rot=(0,math.pi/2,0),ol=.01);cyl((x,y,.04),.16,.07,m,ol=.01)
