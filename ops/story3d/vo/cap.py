import json,subprocess,re,numpy as np
O=[.6,93.86,164.12];END=207.0
fl=''.join(f'[{i}]loudnorm=I=-17:TP=-2:LRA=9,aresample=48000,adelay={int(o*1000)}:all=1[a{i}];' for i,o in enumerate(O))
subprocess.run(f"ffmpeg -y -v error -i part0.wav -i part1.wav -i part2.wav -filter_complex \"{fl}[a0][a1][a2]amix=inputs=3:normalize=0,apad=whole_dur={END}\" -t {END} -ac 1 vo.wav",shell=True,check=True)
L=r'''0|.9|Subah ke 5:40.
0|3.6|Phone baja.
0|4.9|Ramesh bhai ki aankh khuli.
0|6.5|“Bhaiya, mera *sofa *kahan hai?”
0|9.2|“Parson ghar mein *shaadi hai.”
0|11.1|Ramesh bhai ne kaha,
0|13.1|“Bas… aaj *nikal raha hai.”
0|15.4|Sach ye tha…
0|17.0|ki unhe khud *nahi *pata tha.
0|20.0|Jodhpur.
0|21.7|*22 *saal purani furniture factory.
0|24.3|*14 *karigar.
0|25.7|Pitaji ne ise ek *aari se shuru kiya tha.
0|29.0|Aaj wahan sab kaam kar rahe the.
0|31.4|Bas, *sofa *kahan tha,
0|33.0|ye kisi ko nahi pata tha.
0|35.7|Cutting wala bola,
0|36.5|“Maine to *de *diya tha.”
0|38.9|Frame wala bola,
0|39.9|“Mere paas *aaya *hi *nahi.”
0|42.6|Polish wale ne poocha,
0|43.7|“Kaunse *Sharma *ji?”
0|47.3|Order *diary mein likha tha.
0|49.2|Design *WhatsApp par pada tha.
0|51.0|Aur paison ka hisaab *Excel mein tha,
0|54.0|jise sirf unka *bhanja kholna jaanta tha.
0|56.8|Aur bhanja… *chhutti par tha.
0|60.4|11 baje *aari *ruk *gayi.
0|62.8|Lakdi *khatam.
0|64.2|Kal shaam kisi ne dekha tha.
0|66.4|Par *bataya kisi ne nahi.
0|68.4|Karigar khaali baith gaye.
0|69.8|*Dihaadi phir bhi deni thi.
0|72.6|Shaam 5 baje beti ka *annual *function tha.
0|76.6|Pehli row mein usne *kursi rok kar rakhi thi.
0|79.2|*Papa ke liye.
0|81.3|4 baje *supplier ka phone aaya.
0|83.8|Phir *grahak ka.
0|85.1|Phir ek *aur.
0|86.6|Jab Ramesh bhai school pahunche,
0|89.4|chowkidaar *gate *band kar raha tha.
1|.1|Usi raat sofa bhi mil gaya.
1|2.2|Par *maroon rang ka.
1|4.1|Sharma ji bole,
1|5.0|“Maine *neela bola tha!”
1|7.2|Neela… WhatsApp mein likha tha.
1|10.1|Kisi ne upar *scroll hi nahi kiya.
1|12.4|Jaate jaate Sharma ji ne kaha,
1|15.1|“Ramesh ji, aapke *pitaji hote…
1|17.7|to *aisa *nahi *hota.”
1|19.7|Us raat wo factory mein *akele baithe rahe.
1|23.2|Chai *thandi ho gayi.
1|24.9|Mehnat mein to kami nahi thi.
1|27.4|Phir *galti *kahan thi?
1|29.9|Tabhi beti *tiffin lekar aayi.
1|31.9|Usne kursi ki baat nahi ki.
1|34.2|Bas itna poocha,
1|36.0|“Papa, sab baatein
1|37.9|sirf *aapko *hi kyun
1|39.2|*yaad rakhni padti hain?”
1|41.1|Ramesh bhai chup ho gaye.
1|43.5|Factory *14 log nahi chala rahe the.
1|46.0|Ek aadmi ki *yaaddaasht chala rahi thi.
1|49.1|Agli subah deewar par ek *board laga.
1|52.5|*5 *khaane.
1|53.6|Order. Cutting. Frame.
1|56.0|Polish. Packing.
1|57.6|Har sofe ki ek *parchi.
1|59.5|Kaam aage badhe, to *parchi aage badhe.
1|62.1|Koi *kharcha nahi.
1|64.0|Bas sabko sab *dikhne laga.
1|66.4|Aap bhi ye board *aaj *hi laga sakte hain.
2|.1|Aur jab order badhe,
2|1.6|to wahi board *phone mein aa gaya.
2|4.4|Karigar *ek *baar dabata hai,
2|6.3|aur grahak ko *khabar chali jaati hai.
2|9.1|Lakdi kam ho,
2|10.1|to *2 *din *pehle pata chal jaata hai.
2|12.6|Aise system hum banate hain.
2|14.8|*Couper *Ai.
2|15.8|Har business ke liye *alag.
2|18.0|Uske kaam ko samajh kar.
2|20.5|Agle saal, phir wahi function.
2|23.8|Pehli row. Wahi *kursi.
2|26.5|Is baar… *khaali *nahi thi.
2|29.6|Aapka kaam kiski *yaaddaasht par chal raha hai?
2|32.0|*Comment mein likhna.
2|33.6|Aur ye kahani us *dost ko bhejna,
2|35.4|jo aaj bhi *der *se ghar pahunchega.
2|38.3|*Follow karke rakhna.'''.split('\n')
W=[[ (float(w['start']),float(w['end'])) for w in json.load(open(f'part{i}.json'))] for i in range(3)]
C=[]
for n,l in enumerate(L):
    p,t,x=l.split('|');p=int(p);t=float(t);nx=L[n+1].split('|') if n+1<len(L) else None
    hi=float(nx[1]) if nx and int(nx[0])==p else 1e9
    ws=[w for w in W[p] if t-.12<=w[0]<hi-.12];xs=x.split();e=ws[-1][1] if ws else t+1
    if len(ws)==len(xs):st=[w[0] for w in ws]
    else:
        c=np.cumsum([0]+[len(q)+1 for q in xs]);st=[t+(e-t)*c[i]/c[-1] for i in range(len(xs))]
    C.append(dict(s=round(O[p]+t-.06,2),e=round(O[p]+min(e+.45,hi-.06),2),w=[[q.replace('*',''),round(O[p]+a,2),int('*' in q)] for q,a in zip(xs,st)]))
json.dump(C,open('caps.json','w'),ensure_ascii=False)
subprocess.run("ffmpeg -y -v error -i vo.wav -ar 24000 -f f32le e.f32",shell=True)
v=np.fromfile('e.f32',np.float32);n=int(END*24);E=[float(np.sqrt((v[i*1000:(i+1)*1000]**2).mean())) if len(v)>i*1000+10 else 0 for i in range(n)];m=np.percentile(E,97);json.dump([round(min(1,x/m),2) for x in E],open('env.json','w'))
print(len(C),C[-1])
