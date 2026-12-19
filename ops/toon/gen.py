import os,sys,json,base64,urllib.request
from PIL import Image
k=[l.split('=',1)[1].strip() for l in open('/home/claude/.keys.env') if l.startswith('OPENAI=')][0]
STYLE=("Vibrant flat 2D cartoon illustration, modern Indian explainer-reel style, bold clean outlines, bright saturated colours, soft cel shading, "
"vertical 9:16 composition, main subject in the middle third, keep the top 25% simple and uncluttered for captions, absolutely no text, no letters, no logos, no watermark. "
"Recurring character: CA Sharma ji, a friendly Indian chartered accountant in his 40s, round face, thick black moustache, rectangular black glasses, slightly balding with side hair, "
"light blue shirt, navy blue sleeveless sweater vest, brown trousers. ")
name,prompt=sys.argv[1],sys.argv[2]
body={"model":"gpt-image-2","prompt":STYLE+prompt,"size":"1024x1536","quality":"medium","n":1}
req=urllib.request.Request('https://api.openai.com/v1/images/generations',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+k})
try: r=json.load(urllib.request.urlopen(req,timeout=300))
except urllib.error.HTTPError as e: print('ERR',name,e.code,e.read().decode()[:200]); sys.exit()
p=f'{name}.png'; open(p,'wb').write(base64.b64decode(r['data'][0]['b64_json']))
Image.open(p).convert('RGB').resize((1080,1620),Image.LANCZOS).save(f'{name}.jpg',quality=92); print('ok',name)
