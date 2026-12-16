# python3 thumb_gen.py name "scene prompt" [variants]  -> out/name_k.jpg (1280x720). Reads OPENAI from /home/claude/.keys.env; never prints it.
import os,sys,json,base64,urllib.request
from PIL import Image
k=[l.split('=',1)[1].strip() for l in open('/home/claude/.keys.env') if l.startswith('OPENAI=')][0]
STYLE=("Ultra realistic YouTube thumbnail, 16:9, Indian audience, cinematic lighting, high contrast, glossy 3D bold text with thick black outline and glow, "
"red/yellow/white colour scheme on dark background, one clear focal face with strong exaggerated emotion and eye contact, 3-5 words of text max, "
"keep all text and faces inside the central 16:9 area with empty margin at very top and bottom, clean composition readable on a small phone screen, no brand logos, no watermark. ")
name,prompt=sys.argv[1],sys.argv[2]; nv=int(sys.argv[3]) if len(sys.argv)>3 else 1
os.makedirs('out',exist_ok=True)
for v in range(nv):
    body={"model":"gpt-image-2","prompt":STYLE+prompt,"size":"1536x1024","quality":"high","n":1}
    req=urllib.request.Request('https://api.openai.com/v1/images/generations',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+k})
    try: r=json.load(urllib.request.urlopen(req,timeout=300))
    except urllib.error.HTTPError as e: print('ERR',e.code,e.read().decode()[:200]); continue
    p=f'out/{name}_{v}.png'; open(p,'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    Image.open(p).convert('RGB').crop((0,10,1536,874)).resize((1280,720),Image.LANCZOS).save(p.replace('.png','.jpg'),quality=90); print('ok',p.replace('.png','.jpg'))
