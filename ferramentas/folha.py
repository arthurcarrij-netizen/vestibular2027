# folhas de contato: python3 folha.py PASTA SAIDA INI FIM [larg] [colunas] [alt max]
import sys,glob,os
from PIL import Image,ImageDraw
P,S,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);W=int((sys.argv+['430']*9)[5]);C=int(sys.argv[6]) if len(sys.argv)>6 else 5;H=int(sys.argv[7]) if len(sys.argv)>7 else 1900
cols=[[] for _ in range(C)];h=[0]*C;c=0;n=0;pag=[]
def fecha():
    global cols,h,c,n
    im=Image.new('RGB',(W*C,H),'white')
    for i,co in enumerate(cols):
        y=0
        for x in co: im.paste(x,(i*W,y));y+=x.height
    im.save(f'{S}-{n}.png');n+=1;cols=[[] for _ in range(C)];h=[0]*C;c=0
ini=a
for q in range(a,b+1):
    f=[x for x in glob.glob(f'{P}/*') if os.path.splitext(os.path.basename(x))[0].split('-')[-1].lstrip('q0')==str(q)]
    if not f:print('falta',q);continue
    im=Image.open(f[0]).convert('RGB');k=min(W/im.width,1);im=im.resize((int(im.width*k),int(im.height*k)));im=im.crop((0,0,W,min(im.height,H//2)))
    ImageDraw.Draw(im).rectangle((0,0,30,12),fill='yellow');ImageDraw.Draw(im).text((2,0),str(q),fill='red')
    if h[c]+im.height>H:
        c+=1
        if c==C:fecha()
    cols[c].append(im);h[c]+=im.height
fecha();print(n)
