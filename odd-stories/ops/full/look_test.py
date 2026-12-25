import sys;from sh import *;import look
s=reset();s=C.scene;s.render.resolution_x,s.render.resolution_y=1280,720;s.render.image_settings.file_format='PNG'
street(night=True);r=Raccoon((-.55,-.1,0),.22);button(.50,.15,face=-.2)
g,st=pedsig(1.75,1.0,2.15,-.25);cyl((1.75,1.14,1.05),.05,2.1,mat('pole'),ol=.009);cab(-3.3,3.8)
r.hand(1,(.34,-.38,.60),rot=(-.6,.3,0),);r.pose(look=(.7,.35),lid=(.02,.02),brow=((.05,.1),(.06,-.12)),smile=.6,head=(-.05,.06,.18))
for x in(-1.6,1.4): area((x,4.4,1.7),(x*.6,0,0),130,1.6,(1,.62,.28))
area((-2.4,-2.6,2.6),(-.5,0,1.1),75,1.4,(1,.80,.58));area((2.6,2.2,3.2),(-.4,0,1.2),90,1,(.45,.75,1))
look.upgrade(wet=True);look.rain();look.drops()
cam((.15,-3.6,1.02),(.12,0,1.02),40,dof=(-.5,-.4,1.2),f=2.0);C.view_layer.update()
t=time.time();rend(s,os.getcwd()+'/look1.png',None,int(sys.argv[1]));print('T',time.time()-t)
