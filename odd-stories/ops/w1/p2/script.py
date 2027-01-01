R={'p2':[
('x',"These eighty-eight people just wanted to go home. Now they're a search party."),
('h',"Your flight just turned off course. And now the captain needs your eyes."),
('b',"Because somewhere out there, one man is lost, alone, and running out of gas."),
('c',"The radio asks their captain one question. Can you call him?"),
('d',"He calls. Static. He calls again... and a voice comes back."),
('e',"But he's hundreds of miles away. And theirs is the only plane close enough."),
('i',"So the captain turns. And a whole jet full of people presses up against the glass, hunting for one tiny plane."),
('r',"But look how big that ocean is. Where would you even start?"),
('s',"With your own hand. Held up to the sun. Part three's tomorrow. Full story, January fifteenth, on our YouTube."),
]}
V={'yt':'hbcdeirs','fb':'xbcdeirs'}
if __name__=='__main__':
    for k,o in V.items(): open(f'{k}.txt','w').write(' '.join(dict(R['p2'])[l] for l in o));print(k,len(open(f'{k}.txt').read().split()))
