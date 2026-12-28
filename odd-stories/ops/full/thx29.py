import re
s=open('thx28.py').read();s=s[:s.index("b=gr(")].replace("d27/th/","d28/th/");exec(s)
R_=(255,70,70,255)
a=gr(O+'chew.png',.3);line(a,"DON'T",250,480,300,C_,-4,30);line(a,'CHEW',272,455,560,Y,-4,34);a.resize((1280,720),Image.LANCZOS).save(O+'A.jpg',quality=93)
try:
    b=gr(O+'box.png',.35);line(b,'JUST PLANTS',150,1130,960,Y,-2,24);b.resize((1280,720),Image.LANCZOS).save(O+'B.jpg',quality=93)
except Exception as e: print(e)
A=Image.open(O+'A.jpg');S=Image.new('RGB',(1290,640),(20,20,20))
for i,n in enumerate('AB'):
    im=Image.open(O+n+'.jpg');S.paste(im.resize((640,360)),(i*645,0));S.paste(im.resize((168,94)),(i*645+10,380));S.paste(im.convert('L').resize((100,56)).convert('RGB'),(i*645+200,380));S.paste(im.crop((0,0,1280,360)).resize((640,180)).crop((0,0,300,180)),(i*645+330,380))
S.save(O+'c.jpg',quality=88)
