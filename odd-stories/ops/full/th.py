from sh import *
wd=os.getcwd();s=reset();s=C.scene;s.render.resolution_x,s.render.resolution_y=1280,720;s.render.image_settings.file_format='PNG'
day();r=Raccoon((-.62,-.05,0),.30);B4=set(bpy.data.objects);button(.42,-.75,face=-.12)
C.view_layer.update()
for o in set(bpy.data.objects)-B4:
    if o.type=='MESH':
        zs=[(o.matrix_world@v.co).z for v in o.data.vertices]
        if zs and min(zs)>1.22: o.hide_render=True
tube([(.54,-.80,1.0),(.62,-.82,.99),(.70,-.84,.93),(.79,-.86,.95),(.82,-.88,1.06),(.79,-.88,1.16)],.024,mat('crd',(1,.12,.02),.4),ol=.008)
for a_,b_ in [(-.07,.06),(-.03,.10),(.02,.09)]: tube([(.79,-.88,1.15),(.79+a_,-.88,1.16+b_)],.008,mat('cu',(1,.62,.2),.3),ol=.004)
r.hand(0,(-.36,-.36,.62),rot=(-.6,-.3,0));r.hand(1,(.36,-.38,.60),rot=(-.6,.3,0))
r.pose(look=(.85,-.15),lid=(-.1,-.1),brow=((.09,.12),(.09,-.12)),smile=-.1,op=1,head=(.0,-.05,.22))
cam((.02,-3.0,1.30),(.02,0,1.22),46,dof=(-.5,-.4,1.2),f=4)
C.view_layer.update();rend(s,wd+'/th.png',None,24)
