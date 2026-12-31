R={'p1':[
('x',"This needle is lying to him."),
('h',"There should be an island right here. There isn't."),
('b',"And the man in that crop duster is alone, over the biggest ocean on Earth."),
('c',"But he's got this needle, and it points straight to the island. So he follows it."),
('d',"Water. More water."),
('e',"So he tries other islands... and that's when he gets it. The needle is broken."),
('g',"Now he's two hours late, he's burning the last of his gas, and nobody on Earth knows where he is. Not even him."),
('r',"So how do you find a man who can't tell you where he is?"),
('s',"You ask him to look at the sun. Part two's tomorrow. Full story, January fifteenth, on our YouTube. Happy New Year!"),
]}
V={'yt':'hbcdegrs','fb':'xhbcegrs'}
if __name__=='__main__':
    for k,o in V.items(): open(f'{k}.txt','w').write(' '.join(dict(R['p1'])[l] for l in o))
