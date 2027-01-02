R={'p3':[
('x',"How many fingers? That one question's about to save a man's life."),
('h',"Hold your hand up to the sun. It can tell a stranger where you are."),
('b',"And it has to, because this man's lost over the Pacific, and nobody can see him."),
('c',"So a captain calls him. Turn toward the sun. Stick out your arm. How many fingers fit between the sun and the water?"),
('d',"Four, he says."),
('e',"But the captain tries it too... and he only gets two."),
('f',"Same sun. So if it's higher for him, he's closer to it. He has to be that way."),
('i',"So the jet turns, and the voice on the radio comes in clear."),
('r',"But eighty-eight people look down... and there's nobody there."),
('s',"How do you find a man by just his voice? Part four's tomorrow. Full story, January fifteenth, on our YouTube."),
]}
V={'yt':'hbcdefirs','fb':'xbcdefirs'}
if __name__=='__main__':
    for k,o in V.items(): open(f'{k}.txt','w').write(' '.join(dict(R['p3'])[l] for l in o));print(k,len(open(f'{k}.txt').read().split()))
