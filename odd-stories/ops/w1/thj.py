import sys,time
sys.path.insert(0,'/root/.odd_private')
import vx
S='Horizontal 16:9 YouTube thumbnail, high-end cinematic 3D animated film render, photoreal materials, dramatic light, very strong contrast, saturated colours, one clear focal point, simple background. No text, no letters, no numbers, no logos, no watermark, no faces. '
P={'A':"Scene: inside a jumbo jet cockpit at an extreme wide low angle right behind the control panel. In the lower center one huge glowing red square button under an open clear safety cover. A captain's hand in a navy sleeve with four gold stripes reaches in from the right, the index fingertip only one centimeter above the button, red light on the fingertip. Through the big windshield there is NO sky: the whole windshield is filled with dark blue ocean and white waves rushing up, because the plane is pointing straight down. Upper left third of the picture is plain dark cockpit ceiling for text.",
'B':"Scene: a white jumbo jet with four engines and an orange and teal stripe hangs completely vertical, nose straight down, in the center right of the frame, high above a smooth layer of clouds far below, golden sun behind, thin white vapor streaming upward from the wings. It looks impossible, calm and terrifying. Tiny compared with the huge empty deep blue sky. Left half of the picture is plain empty dark blue sky for text.",
'C':"Scene: inside a jumbo jet passenger cabin, seen from an empty aisle seat. Coffee in a brown splash, a paper cup, a blanket, a teddy bear and an oxygen mask all float up against the ceiling, weightless. The oval window in the center of the frame, large, shows only dark blue ocean waves tilted sideways, very close. Warm cabin light, blue light from the window. Upper left third of the picture is plain cabin wall for text."}
for k in P:
    for _ in range(4):
        b=vx.call('jetthumb','IMAGE','gemini-nano-banana-2.1',[{'text':S+P[k]}],{'imageConfig':{'aspectRatio':'16:9'}})
        if b: break
        time.sleep(20)
    open(f'../th/raw_{k}.png','wb').write(b)
print(vx.spent('jetthumb'))
