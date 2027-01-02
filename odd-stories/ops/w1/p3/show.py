import json
a=json.load(open('al.json'))['p3'];print(a['D']);L=a['L'];k=list(L)
for i,l in enumerate(k):
    s=L[l][0][1];e=L[k[i+1]][0][1] if i+1<len(k) else a['D'];print(l,round(s,2),round(e-s,2),' '.join(f"{w}@{b-s:.2f}" for w,b,_ in L[l]))
