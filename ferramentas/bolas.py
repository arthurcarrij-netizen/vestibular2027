# confere se todo recorte tem as letras A-E: python3 bolas.py GLOB
import cv2,glob,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor as E
def cir(path):
    im=cv2.imread(path,0);b=(im<110).astype('uint8');n,l,s,c=cv2.connectedComponentsWithStats(b,8);o=0
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if 18<=w<=36 and 18<=h<=36 and abs(w-h)<=4 and .4<a/(w*h)<.85:
            m=l[y:y+h,x:x+w]==i;yy,xx=np.mgrid[0:h,0:w];r=((xx-(w-1)/2)/(w/2))**2+((yy-(h-1)/2)/(h/2))**2
            if m[r>1.3].mean()<.15 and m[(r<.97)&(r>.8)].mean()>.7:o+=1
    return path,o
if __name__=='__main__':
    for g in sys.argv[1:]:
        with E(2) as e:r=list(e.map(cir,sorted(glob.glob(g))))
        print(g,len(r),[(p[-8:-5],n) for p,n in r if n<5])
