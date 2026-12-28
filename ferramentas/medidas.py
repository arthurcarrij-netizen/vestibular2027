# acerta largura e altura guardadas de cada recorte
import json
from PIL import Image
Q=json.load(open('questoes.json'));n=0
for q in Q:
    for i in q.get('imgs',[]):
        s=Image.open(i[0]).size
        if list(s)!=i[1:3]:i[1:3]=s;n+=1
json.dump(Q,open('questoes.json','w'),ensure_ascii=False,separators=(',',':'));print(n,'medidas')
