import sys,json,subprocess,re;from script import CH;import alb
from alb import run
alb.PR.update({'maybank':'M EY B AE NG K','carbanak':'K AA R B AH N AE K','kaspersky':'K AE S P ER S K IY','dhaka':'D AA K AH','fundation':'F AH N D EY SH AH N','notebooks':'N OW T B UH K S','wouldve':'W UH D AH V','couldve':'K UH D AH V','youve':'Y UW V','youll':'Y UW L','itll':'IH T AH L','ive':'AY V','ill':'AY L','lets':'L EH T S','jars':'JH AA R Z','shops':'SH AA P S','weve':'W IY V','id':'AY D','shes':'SH IY Z','bills':'B IH L Z','somebodys':'S AH M B AA D IY Z','cookies':'K UH K IY Z','robbers':'R AA B ER Z','ugh':'AH G','atm':'EY T IY EH M','fbi':'EH F B IY AY','uk':'Y UW K EY','us':'Y UW EH S','resume':'R EH Z AH M EY','hacked':'HH AE K T','printers':'P R IH N T ER Z','mules':'M Y UW L Z','everybodys':'EH V R IY B AA D IY Z','whos':'HH UW Z','whoevers':'HH UW EH V ER Z','bags':'B AE G Z','vaults':'V AO L T S','moneys':'M AH N IY Z','trays':'T R EY Z','erases':'IH R EY S IH Z'})
o=json.load(open('al.json'))
for i,(n,L) in enumerate(CH):
    if i==0 or f'c{i}' in o: continue
    try:
        a,D=run(f'v/c{i}.wav',[(x[0],x[1]) for x in L],'',1.0,.42);subprocess.run(f'cp /tmp/v.wav v/f{i}.wav',shell=True);o[f'c{i}']=dict(L=a,D=D);json.dump(o,open('al.json','w'));print(i,round(D,1),{l:round(x[0][1],1) for l,x in a.items()},flush=True)
    except KeyError as e: print(i,'missing',e)
    except AssertionError as e: print(i,'ASSERT',str(e)[:80])
