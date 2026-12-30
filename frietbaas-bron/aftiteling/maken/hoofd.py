from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy import ndimage as nd
def poly(size,pts,bl=1.5):
    m=Image.new('L',size,0);ImageDraw.Draw(m).polygon(pts,fill=255);return np.array(m.filter(ImageFilter.GaussianBlur(bl)))/255
# Neef
a=Image.open('/home/claude/l5/neef_af.png').convert('RGB');A=np.array(a).astype(float)
g=np.abs(A-A[5,5]).max(2)<38;lab,n=nd.label(g);bg=np.isin(lab,[lab[5,5],lab[5,-5],lab[600,5],lab[600,-5]])
al=nd.gaussian_filter(nd.binary_erosion(~bg,iterations=2).astype(float),1.2)
al*=poly(a.size,[(200,0),(1050,0),(1050,560),(858,560),(842,618),(806,676),(762,728),(738,762),(706,798),(640,826),(560,818),(500,787),(445,742),(400,682),(362,592),(200,560)])
o=np.dstack([A,al*255]).astype('uint8');h=Image.fromarray(o).crop((270,15,970,840));h.save('h_neef.png');print(h.size)
# Cees
a=Image.open('cees_bron.png');al=np.array(a.getchannel('A').resize((1152,1152),Image.LANCZOS)).astype(float)/255
A=np.array(a.convert('RGB').resize((1152,1152),Image.LANCZOS)).astype(float)
wit=(A.min(2)>150)&((A.max(2)-A.min(2))<60)
yy,xx=np.mgrid[:1152,:1152];zone=(yy<860)&(xx<700)&~((yy>480)&(xx>240))
r=al<.5
r2=nd.binary_propagation(nd.binary_dilation(r,iterations=6)&(wit|r)|r,mask=(wit&zone)|r)
keep=nd.binary_erosion(~r2,iterations=3)
# losse vlekjes weg
l,n=nd.label(keep);keep=l==np.argmax(np.bincount(l[l>0]))
al=al*nd.gaussian_filter(keep.astype(float),1.5)
al*=poly((1152,1152),[(0,0),(1152,0),(1152,560),(900,860),(918,960),(895,1040),(840,1090),(760,1125),(650,1142),(560,1125),(470,1080),(390,1050),(330,1010),(290,960),(255,880),(215,828),(0,800)],3)
o=np.dstack([A,np.clip(al,0,1)*255]).astype('uint8');h=Image.fromarray(o).crop((20,0,950,1150));h.save('h_cees.png');print(h.size)
