import sys,time
sys.path.insert(0,'/root/.odd_private')
import vx
S='Vertical 9:16 thumbnail, high-end cinematic 3D render, photoreal materials, dramatic light, rich contrast, crisp focus. No characters, no animals, no people, no hands. No text, no letters, no numbers, no logos, no airline branding, no watermark. '
P={'yt':'Scene: a huge plain white three-engine 1970s airliner (one engine under each wing, one in the tail, plain teal tail fin) flies very high in the sky, thousands of feet above an endless empty dark blue ocean at golden sunset, banking in a gentle safe turn toward the camera, the whole aircraft far above the water, no spray, no contact with the sea. Far away on the left, very small but clearly lit by a shaft of sunlight, one tiny yellow propeller crop duster plane flies alone. Leave the top 30 percent of the picture as simple uncluttered sunset sky.',
'fb':'Scene: inside a dim airliner cabin, one big oval passenger window fills the frame width in the middle, glowing with golden sunset; the glass has fogged breath marks. Through the window only endless empty ocean, and one tiny yellow propeller crop duster plane far away, small but clearly visible, in the center of the window. Leave the top 30 percent of the picture as plain dark uncluttered cabin wall.'}
for k in ['yt']:
    for _ in range(4):
        b=vx.call('w1','IMAGE','gemini-nano-banana-2.1',[{'text':S+P[k]}],{'imageConfig':{'aspectRatio':'9:16'}})
        if b: break
        time.sleep(20)
    open(f'raw_cover_{k}.png','wb').write(b)
print(vx.spent('w1'))
