from shots import *
T=dict(s1=[.2,.67],s2=[.6],s3b=[.3],s4=[.1,1.2],s5=[.9],s6=[.6],s8=[.55],s9=[.7,1.8,1.87])
w=sys.argv[1:] or T
for k in w: run(k,T[k],(960,540),8,'st')
