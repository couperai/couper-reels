import sys,base64,cv2
sys.path.insert(0,'/root/.odd_private')
import vx
ref=lambda p:{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(cv2.imencode('.jpg',cv2.resize(cv2.imread(p),(720,1280)))[1]).decode()}}
S='Vertical 9:16 thumbnail, high-end stylized 3D animated film render, same raccoon character as in the reference picture (grey-brown fur, dark eye mask, cream muzzle, round ears, big white eyes with dark pupils, orange hoodie), same proportions, exactly one head and two arms. Dramatic rim light, rich contrast, saturated colours, crisp focus on the face. Leave the top 28 percent of the picture as simple uncluttered background. No text, no letters, no logos, no watermark, no real person. '
P={'plane':('../gk/vf/P5/f_00030.jpg','Scene: inside a small propeller plane cockpit seen from the instrument panel, plane in a steep dive with the ocean tilted and rushing up through the side windows, raccoon in the seat wearing a black headset, terrified wide eyes and open mouth, both paws gripping a black control yoke close to camera, red warning light on the face, seat next to him holds a slumped sleeping raccoon in a navy pilot cap.'),
'battery':('../gk/vf/P5/f_00030.jpg','Scene: on a wooden workbench, raccoon leaning in close to camera with a shocked delighted face, holding up a rectangular black and copper nine volt battery with its metal side peeled open like a tin can, and inside are clearly visible six tiny silver cylinder cells packed in two rows of three, glowing warm light coming from inside. Unbranded battery. No headset. Teal dark background with bokeh.')}
for k in sys.argv[1:]:
    p,t=P[k];b=vx.call('d29','IMAGE','gemini-nano-banana-2.1',[ref(p),{'text':S+t}],{'imageConfig':{'aspectRatio':'9:16'}})
    open(f'../d29/raw_cover_{k}.png','wb').write(b)
print(vx.spent('d29'))
