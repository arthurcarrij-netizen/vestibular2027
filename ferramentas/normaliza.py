# junta nomes diferentes do mesmo conteúdo. rodar depois de montar qualquer prova
import json,os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','questoes.json')
M={'geo':{'Fontes de energia':'Energia','Migração':'Migrações'},'bio':{'Imunologia':'Imunidade','Respiração humana':'Respiração','Hormônios':'Sistema endócrino','Sistema excretor':'Excreção'},'fis':{'Transformação de energia':'Energia elétrica'},'por':{'Classes e verbos':'Morfologia'},'hum':{'Política e Estado':'Filosofia política','Trabalho e tecnologia':'Trabalho e desigualdade'},'ing':{'Gramática':'Vocabulário'},'mat':{'Polinômios e complexos':'Polinômios','Escala e medidas':'Razão e proporção'},'his':{'Renascimento':'Época Moderna'},'qui':{'Radioatividade e resíduos':'Química ambiental'}}
Q=json.load(open(A));n=0
for q in Q:
    v=M.get(q['mat'],{}).get(q['assunto'])
    if v:q['assunto']=v;n+=1
open(A,'w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in Q)+'\n]\n');print(n,'ajustes',len(Q))
