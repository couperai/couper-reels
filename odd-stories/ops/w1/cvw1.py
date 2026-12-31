import sys,time
sys.path.insert(0,'/root/.odd_private')
import vx
S='Vertical 9:16 thumbnail, high-end cinematic 3D render, photoreal materials, dramatic light, rich contrast, crisp focus on the object. No characters, no animals, no people, no hands. No text, no letters, no numbers, no logos, no watermark. '
P={'yt':'Scene: endless empty deep blue ocean seen from above at a low angle, golden late sun. One giant glossy red map location pin with a white circle stands upright on the bare water in the center, throwing a long shadow and ripples around its tip, no land anywhere. One tiny yellow low-wing propeller crop duster plane flies past it, very small. Leave the top 30 percent of the picture as simple uncluttered sky.',
'fb':'Scene: extreme close-up of one round vintage aircraft compass gauge with a black dial and small plain white tick marks and one big glowing orange needle, the glass face cracked across, filling the frame width in the middle, the dark cockpit around it, behind it through the windshield only empty ocean at sunset. Leave the top 30 percent of the picture as simple dark uncluttered background.'}
for k in P:
    for _ in range(4):
        b=vx.call('w1','IMAGE','gemini-nano-banana-2.1',[{'text':S+P[k]}],{'imageConfig':{'aspectRatio':'9:16'}})
        if b: break
        time.sleep(20)
    open(f'../w1/raw_cover_{k}.png','wb').write(b)
print(vx.spent('w1'))
