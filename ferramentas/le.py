import json,re,sys
pre=sys.argv[1];a,b=int(sys.argv[2]),int(sys.argv[3]);d=json.load(open(pre+'.json'));vis=set()
L=lambda s:re.sub(r'\s+',' ',re.sub(r'\(cid:\d+\)','',s)).strip()
for i in range(a,b+1):
    k=str(i)
    if k in d['t'] and d['t'][k][0] not in vis:vis.add(d['t'][k][0]);x=L(d['t'][k][1]);print('##T',x[:400]+(' … '+x[-150:] if len(x)>600 else ''))
    x=L(d['q'][k]['t']);m=re.search(r'\(A\)|\ba\) ',x);e=x[:m.start()] if m else x;alt=x[m.start():] if m else ''
    e=e if len(e)<460 else e[:230]+' … '+e[-220:]
    alt=re.sub(r'(\([A-E]\)) ([^()]{0,85})[^()]*(?=\([A-E]\)|$)',r'\1 \2 ',alt) if len(alt)>240 else alt
    print(e+' '+alt[:560])
