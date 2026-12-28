# recortes feitos à mão: (pdf, saída, [(página, x0,y0,x1,y1) em pontos])
import subprocess,sys
from PIL import Image
import numpy as np
E=lambda y,n:(f'enem/ENEM {y}/ENEM {y} - Regular - Dia 2 - Prova.pdf',f'enem/q-enem-{y}/enem-{y}-{n}.webp')
L=[(*E(2020,'137'),[(17,26,87,545,736)]),(*E(2021,'105'),[(6,26,87,282,738),(6,287,72,545,738)]),(*E(2021,'172'),[(28,287,87,545,369.5)]),(*E(2021,'174'),[(29,26,87,282,413.5)]),(*E(2021,'180'),[(31,26,417,282,736),(31,287,72,545,722)]),(*E(2022,'095'),[(3,26,388,282,736),(3,287,60,545,185)])]
def faz(pdf,out,B):
    P=[]
    for pg,a,b,c,d in B:
        k=200/72;subprocess.run(['pdftoppm','-r','200','-f',str(pg),'-l',str(pg),'-png','-singlefile',pdf,'/tmp/cc'],check=True)
        im=Image.open('/tmp/cc.png').convert('RGB').crop([int(v*k) for v in(a,b,c,d)]);g=np.asarray(im.convert('L'))<200;y=np.where(g.any(1))[0];P.append(im.crop((0,max(0,y[0]-8),im.width,min(im.height,y[-1]+9))))
    w=max(p.width for p in P);o=Image.new('RGB',(w,sum(p.height+14 for p in P)-14),'white');y=0
    for p in P:o.paste(p,(0,y));y+=p.height+14
    o.save(out,quality=60,method=6)
if __name__=='__main__':
    for l in L:faz(*l)
    U='un/p2026.pdf';faz(U,'un/q2026/unicamp-2026-33.webp',[(13,305,374,568,808),(14,25,45,568,342)]);faz(U,'un/q2026/unicamp-2026-34.webp',[(14,25,374,568,811)])
