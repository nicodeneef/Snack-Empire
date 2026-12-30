from PIL import Image,ImageDraw,ImageFilter
import numpy as np
a=Image.open('herman_donker.png').convert('RGBA');K=5;n=192*K
b=a.resize((n,n),Image.LANCZOS);A=np.array(b).astype(float);rgb=A[...,:3];L=rgb@[.3,.59,.11]
def masker(pts,bl):
    m=Image.new('L',(n,n));ImageDraw.Draw(m).polygon([(x*K,y*K) for x,y in pts],fill=255);return np.array(m.filter(ImageFilter.GaussianBlur(bl*K)))/255
import cv2
sat=rgb.max(2)-rgb.min(2)
haar=np.maximum(masker([(34,0),(152,0),(149,72),(141,71),(134,46),(126,37),(110,36),(66,42),(61.5,60),(61,80),(59,86),(50,84),(44,82),(36,80)],.8),masker([(59,86),(66,86.5),(67,104),(61,100)],1))
sik=np.clip(masker([(86,109.5),(104,107),(112,110),(120,107),(140,109.5),(144,125),(140,148),(130,163),(108,164),(91,154),(85,130)],1)-masker([(95,120.5),(112,117.5),(131,117.5),(130,127),(121,132.5),(107,132.5),(98,127)],.6),0,1)
wenk=np.maximum(masker([(71,68),(98,65),(105,72),(100,76),(73,77)],.8),masker([(113,69),(128,64),(144,66),(145,73),(116,75)],.8))
P1=np.array([[142,102,54],[196,152,88],[232,194,126],[248,220,160],[255,241,204]],float); P2=np.array([[134,94,48],[174,130,72],[204,160,96],[226,186,122],[242,208,150]],float)
def verf(o,m,lo,hi,P,donkerst,licht,mid,kracht=1):
    # c = hoeveel haar er in een pixel zit; de rest is huid (geschat vanuit de omgeving)
    grijs=np.clip((75-sat)/45,0,1)*(L<190); c0=np.maximum(np.clip((licht+28-L)/(licht-donkerst),0,1),grijs)
    gat=((c0>.1)&(m>.02)).astype('uint8');gat=cv2.dilate(gat,np.ones((19,19)));klein=cv2.resize(o.clip(0,255).astype('uint8'),(384,384),interpolation=cv2.INTER_AREA);gk=cv2.resize(gat,(384,384),interpolation=cv2.INTER_NEAREST)
    huid=cv2.resize(cv2.GaussianBlur(cv2.inpaint(klein,gk,7,cv2.INPAINT_TELEA),(0,0),4),(n,n),interpolation=cv2.INTER_CUBIC).astype(float)
    Lh=huid@[.3,.59,.11];c=np.maximum(np.clip((Lh-6-L)/(Lh-donkerst),0,1),grijs)
    Le=L*grijs+(1-grijs)*np.minimum(L,mid);t=np.clip((Le-lo)/(hi-lo),0,1)**.6;kl=np.dstack([np.interp(t,np.linspace(0,1,5),P[:,q]) for q in range(3)])
    nieuw=huid*(1-c[...,None])+kl*c[...,None];w=(m*np.clip(c*9,0,1)*kracht)[...,None];return o*(1-w)+nieuw*w
o=verf(rgb.copy(),haar,6,125,P1,45,150,48)
det=np.clip((L-cv2.GaussianBlur(L,(0,0),5))*.9,-22,22)
o=verf(o,sik,8,85,P2,48,135,42)
o+=(det*sik*np.clip((130-L)/60,0,1))[...,None]
o=verf(o,wenk,20,110,P2,50,150,60,.65)
A[...,:3]=o.clip(0,255);g=Image.fromarray(A.astype('uint8'));g.save('herman_groot.png');k=g.resize((192,192),Image.LANCZOS);k.save('herman_bron.png')
v=Image.new('RGBA',(1560,780),(58,74,128,255))
for i,x in enumerate((b,g)): x=x.resize((768,768),Image.LANCZOS);v.alpha_composite(x,(i*780,6))
v.convert('RGB').save('k.png')
