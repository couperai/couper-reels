import sys,json,subprocess;sys.path.insert(0,'/home/claude/odd/ear');import palign;from script import R
L,D,m=palign.align('v_p3.wav',R['p3']);print('unheard',m);json.dump({'p3':{'L':L,'D':D}},open('al.json','w'))
