from rcomp import *
# IG frame (vertical) + cover
s=open('frame28.py').read().replace("t(\"DON'T\",140,310,(255,243,220));t('CHEW THAT',150,470,(255,214,40))","t('IT FLEW',170,300,(255,214,40));t('LIKE THIS?',140,480,(255,243,220))").replace('../d28/','../d30/')
exec(s)
f=Image.open('../d30/igframe.png').convert('RGB');f.paste(Image.open('../d30/thumb_v2.jpg').convert('RGB').resize((1080,608)),(0,650));f.save('../d30/igcover.jpg',quality=92)
