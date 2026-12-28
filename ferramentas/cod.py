# transforma códigos curtos em classificação completa
import sys,re
A={'h':dict(Ant='Antiguidade',Med='Idade Média',Mod='Época Moderna',Ind='Povos indígenas da América',Col='Brasil Colônia',Ilu='Iluminismo',RFr='Revolução Francesa',RIn='Revolução Industrial',Imp='Brasil Império',Ipl='Imperialismo',Rep='Primeira República',Gue='Guerras Mundiais',Var='Era Vargas',Fri='Guerra Fria',Dit='Ditadura militar',Con='Brasil contemporâneo',Afr='África',ACo='América Colonial',AIn='América Independente',A20='América no século XX',C29='Crise de 1929',Mun='Mundo contemporâneo'),
'g':dict(Car='Cartografia',Fus='Fusos horários',Est='Estrutura da Terra',Rel='Relevo e solos',Cli='Climatologia',Urb='Urbanização',CUr='Clima urbano',Hid='Hidrografia',Bio='Biomas brasileiros',BMu='Biomas do mundo',Dem='Demografia',Mig='Migrações',Set='Setores da economia',Agr='Agropecuária',Ind='Indústria',Ene='Energia',Geo='Geopolítica',MCl='Mudanças climáticas',Amb='Impactos ambientais',Glo='Globalização',Tra='Transportes'),
'p':dict(Int='Interpretação de texto',Gen='Gêneros textuais',Con='Conectivos',Fun='Funções da linguagem',Var='Variação linguística',Fig='Figuras de linguagem',Mor='Morfologia',Sin='Sintaxe',Bar='Barroco e Arcadismo',Rom='Romantismo',Rea='Realismo',Par='Parnasianismo e Simbolismo',Mod='Modernismo',LCo='Literatura contemporânea',Sem='Semântica',Obr='Obras obrigatórias',Art='Arte e linguagem visual',Ver='Versificação',EFi='Educação física'),
's':dict(Ant='Filosofia antiga',Med='Filosofia medieval',Mod='Filosofia moderna',Con='Filosofia contemporânea',Eti='Ética',Pol='Filosofia política',Soc='Conhecimento sociológico',Dur='Durkheim',Mar='Marx',Web='Weber',Cul='Cultura e identidade',Tra='Trabalho e desigualdade',Cid='Cidadania e movimentos sociais',Log='Lógica e argumentação'),
'b':dict(Bqm='Bioquímica',Cit='Citologia',Div='Divisão celular',His='Histologia',Gen='Genética',Mol='Biologia molecular',Evo='Evolução',Eco='Ecologia',Bot='Botânica',Zoo='Zoologia',Mic='Microbiologia',Imu='Imunidade',Ner='Sistema nervoso',End='Sistema endócrino',Cir='Circulação',Res='Respiração',Dig='Digestão',Exc='Excreção',Rep='Reprodução',Fot='Fotossíntese e respiração',Btc='Biotecnologia',Sau='Saúde e parasitoses'),
'q':dict(Ato='Atomística',Tab='Tabela periódica',Lig='Ligações químicas',Fin='Funções inorgânicas',Gas='Gases',Est='Estequiometria',Sol='Soluções',Col='Propriedades coligativas',Ter='Termoquímica',Cin='Cinética química',Equ='Equilíbrio químico',pH='pH e pOH',Ele='Eletroquímica',Rad='Radioatividade',For='Funções orgânicas',Iso='Isomeria',Rea='Reações orgânicas',Pol='Polímeros',Int='Ligações intermoleculares',Pro='Propriedades e misturas',Geo='Geometria molecular',Amb='Química ambiental'),
'f':dict(Cin='Cinemática',Din='Dinâmica',Ela='Força elástica',Ene='Energia mecânica',Imp='Impulso e colisões',Est='Estática',Hid='Hidrostática',Gra='Gravitação',Dil='Termometria e dilatação',Cal='Calorimetria',Ter='Termodinâmica',Opt='Óptica',Ond='Ondulatória',Elt='Eletrostática',Cir='Circuitos elétricos',EEl='Energia elétrica',Mag='Magnetismo',Mod='Física moderna'),
'm':dict(Por='Porcentagem',Raz='Razão e proporção',Con='Conjuntos',FAf='Função afim',FQu='Função quadrática',FEx='Função exponencial',Log='Logaritmos',Pro='Progressões',AnC='Análise combinatória',Prb='Probabilidade',Est='Estatística',GPl='Geometria plana',GEs='Geometria espacial',GAn='Geometria analítica',Tri='Trigonometria',Mat='Matrizes e sistemas',Pol='Polinômios',Com='Números complexos',Not='Potências e notação científica',Jur='Juros',Fun='Funções'),
'i':dict(Int='Interpretação em inglês',Voc='Vocabulário')}
M=dict(h='his',g='geo',p='por',s='hum',b='bio',q='qui',f='fis',m='mat',i='ing')
def ler(t,ini=1):
    o={};n=ini
    for w in t.split():
        r=re.match(r'^(\d+):$',w)
        if r:n=int(r[1]);continue
        k,_,rep=w.partition('*')
        nome='Interpretação em inglês' if k=='i' else A[k[0]][k[1:]]
        for _ in range(int(rep) if rep else 1):o[n]=(M[k[0]],nome);n+=1
    return o
def grava(arq,t,qtd,ini=1):
    o=ler(t,ini);assert set(o)==set(range(ini,ini+qtd)),(arq,len(o),max(o));open(arq,'w').write(''.join(f'{n}|{m}|{a}|0|\n' for n,(m,a) in sorted(o.items())));print(arq,len(o))
