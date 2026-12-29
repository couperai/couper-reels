import json
A=json.load(open('al.json'))['long'];L=A['L'];D=A['D']
def w(l,q,n=0): return [x for x in L[l] if x[0].lower().startswith(q)][n][1]
l0=lambda l:L[l][0][1]
C=[('X2',0),('X1',w('a1','flew')-.05),('X3',w('a1','ten')),('X4',w('a1','ripped')-.05),('X6',l0('a2')-.05),('K1',w('a2','pressed')-1.22),('D0',w('a2','and')-.2),('K14',l0('a3')-.05),('K3',w('a3','hiding')-.1),('K2',w('a3','right')-.03),('K13',w('a3','see')-.05),
('C1',l0('b1')-.12),('B2',l0('b2')),('C2',l0('b3')),('C5',w('b3','wing')-.2),('C3',l0('b4')),('C4',w('b4','too',1)),('H1',l0('b5')),('H2',l0('b6')),
('B3',l0('c1')-.1),('K4',w('c1','so')),('E1',l0('c2')),('E2',l0('c3')-.1),('C5',l0('c4')),('T1',l0('c5')),('K5',l0('c6')),('K14',w('c6','but')),('K3',l0('c7')),('K2',l0('c8')),('K6',l0('c9')),('H3',w('c9','hallway')-.07),
('K7',l0('d1')),('K1b',w('d1','so',1)),('D1',l0('d2')-.1),('D2',l0('d3')),('B4',l0('d4')),('K9',l0('d5')),('K8',w('d5','the',2)),('W1',w('d5','but')),('B5',l0('d6')),('B6',l0('d7')-.05),('W3',l0('d8')),('K10',l0('d9')-.05),
('S1',l0('e1')),('S6',w('e2','and')),('K11',l0('e3')),('S2',l0('e4')),('W2',99e9),
('S3',l0('f1')-.1),('K12',w('f1','the',1)),('S3',l0('f2')),('S4',w('f2','until')),('S4',l0('f3')),('S5',l0('f4')),('R1',l0('f5')),('B1',w('f5','but')),('X2',l0('f6')),('X3',l0('f7')),('X4',w('f7','a',1)),('X5',w('f7','and')),('X6',l0('f8')),
('K13',l0('g1')),('E2',w('g1','investigators')),('K2',w('g1','everyone')),('K14',l0('g2')),('K3',w('g2','it',1)),('B7',l0('g3')),('B8',l0('g4')),('B9',l0('g5')-.05)]
C=[c for c in C if c[1]<1e9]
C=[(n,round(a+(.08 if i else 0),3)) for i,(n,a) in enumerate(C)]+[('END',round(D+1.0,3))]
if __name__=='__main__':
    dur={};
    for (n,a),(m,b) in zip(C,C[1:]):
        assert b>a+.4,(n,a,m,b);dur[n]=max(dur.get(n,0),b-a);print(n,a,round(b-a,2))
    c=json.load(open('../gk/clips.json'))
    for n,d in dur.items(): c[n]['dur']=max(c[n]['dur'],round(d+.12,2))
    json.dump(c,open('../gk/clips.json','w'),indent=0);json.dump(C,open('cuts.json','w'));print(len(C)-1,'cuts',round(sum(d+.12 for d in dur.values())*30),'frames');open('order.txt','w').write(' '.join(sorted(dur,key=lambda n:-dur[n])))
