import sys,json,rc28
for a in sys.argv[1:]:
    k,t=a.split(':');J=json.load(open(f'../d28/t_{k}.json'));J['caps']=[];rc28.frame(k,J,round(float(t)*30)).save(f'../d28/cover_{k}.jpg',quality=93)
