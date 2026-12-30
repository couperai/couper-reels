import sys,base64,cv2,time
sys.path.insert(0,'/root/.odd_private')
import vx
ref=lambda p:{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(cv2.imencode('.jpg',cv2.resize(cv2.imread(p),(720,1280)))[1]).decode()}}
S='Vertical 9:16 thumbnail, high-end stylized 3D animated film render, same raccoon character as in the reference picture (grey-brown fur, dark eye mask, cream muzzle, round ears, big white eyes with dark pupils, orange raincoat), same proportions, exactly one head and two arms. Dramatic rim light, rich contrast, saturated colours, crisp focus. The raccoon face sits in the middle of the picture. Leave the top 27 percent of the picture as simple uncluttered background. No text, no letters, no logos, no watermark, no real person. '
P={'pencil':('../gk/vf/N1/f_00012.jpg','Scene: teal workshop. The raccoon stares with a shocked open mouth at one giant yellow hexagonal pencil lying across the front of the picture on a wooden bench; the pencil is cut open lengthwise in the middle like a hot dog bun, two wooden halves, showing one long black graphite lead lying between them, glowing warm light from the gap, wood chips flying. Exactly one pencil.'),
'foil':(sys.argv[2] if len(sys.argv)>2 else '../gk/vf/N1/f_00012.jpg','Scene: bright kitchen with cream and teal tiles and orange cabinets. The raccoon holds up one crumpled sheet of aluminum foil toward the camera with both paws, one half of the sheet mirror-bright and sparkling, the other half flat grey matte, with a clear straight border between the halves. The raccoon looks suspicious and shocked at it with a raised eyebrow. A few bright sparkles on the shiny half only.')}
k=sys.argv[1];p,t=P[k]
for _ in range(4):
    b=vx.call('d30r','IMAGE','gemini-nano-banana-2.1',[ref(p),{'text':S+t}],{'imageConfig':{'aspectRatio':'9:16'}})
    if b: break
    time.sleep(20)
open(f'../d30r/raw_cover_{k}.png','wb').write(b);print(vx.spent('d30r'))
