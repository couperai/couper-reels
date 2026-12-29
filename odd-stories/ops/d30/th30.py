import sys,base64,cv2
sys.path.insert(0,'/root/.odd_private')
import vx
ref=lambda p:{'inlineData':{'mimeType':'image/jpeg','data':base64.b64encode(cv2.imencode('.jpg',cv2.imread(p))[1]).decode()}}
S='16:9 YouTube thumbnail background, high-end stylized 3D animated film render, dramatic contrast, saturated colours, very sharp. Use the same raccoon captain (navy coat, navy pilot cap with a plain gold badge, grey-brown fur, dark eye mask, cream muzzle, big white eyes) as in reference picture 1 and the same white jumbo jet with orange and teal stripe and teal tail as in reference picture 2. No text, no letters, no logos, no watermark, no real person. '
P={'A':'Scene: extreme close-up of the raccoon captain on the right half, horrified wide eyes, open mouth, red light on his face, one finger pressing a big glowing red square button in the lower centre foreground. On the left half behind him, seen through the cockpit window: the jumbo jet upside down, falling nose first into bright white clouds with blue sky. Leave the upper left area simple sky.',
'B':'Scene: the huge white jumbo jet completely upside down, diving steeply from upper right to lower left into dark storm clouds, dramatic sun rim light, vapour streaks from wings, pieces of the tail tearing off, very large in frame. In the lower right foreground corner the terrified raccoon captain, head and shoulders, both paws on his cheeks, looking at the jet. Leave the upper left area simple dark blue sky.'}
for k in sys.argv[1:]:
    b=vx.call('d30','IMAGE','gemini-nano-banana-2.1',[ref('../gk/st30/K7.jpg'),ref('../gk/st30/D1.jpg'),{'text':S+P[k]}],{'imageConfig':{'aspectRatio':'16:9'}});open(f'../d30/th_{k}.png','wb').write(b)
print(vx.spent('d30'))
