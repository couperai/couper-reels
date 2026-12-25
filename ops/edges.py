# side-edge black strip check: python3 edges.py file.mp4
import subprocess,numpy as np,sys
b=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','fps=30,scale=270:480','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,480,270)
bad=[(n,round(i/30,2)) for n,s in (('L',a[:,120:240,:4]),('R',a[:,120:240,-4:])) for i in np.where(s.max(axis=(1,2))<22)[0]]
print('EDGES','OK' if not bad else bad)
