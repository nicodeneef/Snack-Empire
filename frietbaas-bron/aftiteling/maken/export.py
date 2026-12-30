# maakt poppen.json (tekst) + hoofden/*.webp voor de aftiteling
import json,re,io,base64,sys,os
os.chdir('/home/claude/aftiteling')
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
U='/home/claude/snack-empire/frietbaas-bron/aftiteling/'
src=open('allen.py').read().split("if __name__=='__main__':")[0];ns={'__name__':'x'};exec(src,ns);G=ns['G']
n2={'__name__':'x'};exec(open('teken.py').read(),n2);G['cees']=('Cees',n2['cees']);G['neef']=ns['neef_nieuw'](n2['neef'])
out={}
for k,(naam,s) in G.items():
    m=re.search(r'<image [^>]*?x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)" height="([\d.]+)"/>',s);x,y,w,h=map(float,m.groups())
    im=Image.open(f'h_{k}.png').convert('RGBA');W,H=im.size
    f=W/w; p=int(9*f); A=np.zeros((H+2*p,W+2*p,4),float);A[p:p+H,p:p+W]=np.array(im)
    al=A[...,3]/255;r=4.5*f;d=nd.distance_transform_edt(al<.5);rand=np.clip(r+.5-d,0,1)
    oa=al+rand*(1-al);rgb=(A[...,:3]*al[...,None]+np.array([21,23,28])*(rand*(1-al))[...,None])/np.maximum(oa,1e-6)[...,None]
    im=Image.fromarray(np.dstack([rgb,oa*255]).clip(0,255).astype('uint8'));bb=im.getchannel('A').getbbox();im=im.crop(bb)
    ux=x+(bb[0]-p)/f;uy=y+(bb[1]-p)/f;uw=im.width/f;uh=im.height/f
    hh=520;im=im.resize((round(im.width*hh/im.height),hh),Image.LANCZOS);im.save(U+f'hoofden/{k}.webp',quality=82,method=6)
    s=s.replace(m.group(0),f'<image class="hf" href="@@{k}@@" x="{ux:.1f}" y="{uy:.1f}" width="{uw:.1f}" height="{uh:.1f}"/>')
    s=re.sub(r'<filter.*?</filter>','',s);s=re.sub(r'<ellipse cx="400" cy="1076"[^>]*/>','',s);s=re.sub(r'<!--.*?-->','',s);s=re.sub(r'\s*\n\s*','',s)
    out[k]=dict(naam=naam,svg=s)
# duif van Cees als los onderdeel
duif=n2['duif'];d2=re.sub(r'\n','',duif)
assert d2 in out['cees']['svg'];out['cees']['svg']=out['cees']['svg'].replace(d2,'<g class="duif">'+d2+'</g>')
# speler: grijze plaatshouders, in het spel vervangen door eigen kleuren
T=ns['T'];c='#808080';k='#909090'
S=ns['schoenen']('#f4f4f0','#22B45E')+ns['benen']('#4a78b0')+ns['romp'](c)+f'<path d="M290 812 Q400 846 510 812 L512 838 Q400 868 288 838Z" fill="{T(c,.8)}" {ns["L"]}/>'
S+=ns['nek'](k,570)+f'<path d="M346 540 Q400 612 454 540 L462 560 Q400 640 338 560Z" fill="{T(c,.8)}" {ns["L"]}/>@@HOOFD@@'+ns['arm_m'](c,k,T(c,.8))+ns['grijp'](ns['puntzak'](0,-22,1.1),k,36,8)+ns['sg'](ns['arm_m'](c,k,T(c,.8))+ns['zwaai'](k))
S+='<g transform="translate(455 640) scale(2.4)"><g stroke="#8a6410" stroke-width="1.5" fill="#f6c93b"><rect x="-10" y="-20" width="5" height="22" transform="rotate(-10)"/><rect x="-3" y="-24" width="5" height="24"/><rect x="4" y="-20" width="5" height="22" transform="rotate(10)"/></g><path d="M-13 -4 H13 L0 26Z" fill="#e3202b" stroke="#fff" stroke-width="2.5"/></g>'
for a,t in [(c,'S'),(T(c,.72),'S1'),(T(c,.8),'S2'),(T(c,1.18),'S3'),(k,'H'),(T(k,.75),'H1'),(T(k,.72),'H2')]: S=S.replace(a,'{'+t+'}')
out['speler']=dict(naam='',svg=S);out['duif']=dict(naam='',svg=re.sub(r'^<g transform="[^"]*">','<g>',d2))
json.dump(out,open(U+'poppen.json','w'),ensure_ascii=False)
from PIL import ImageOps
for n,f in enumerate(['1_cees','3_tent','4_zoek','5_kerst','8_doek'],1):
    i=Image.open(f'/home/claude/teaser/{f}.png').convert('RGB')
    if n==3: w,h=i.size;i=i.crop((int(w*.25),int(h*.225),int(w*.745),int(h*.72)))
    ImageOps.fit(i,(480,270),Image.LANCZOS).save(U+f'level{n}.webp',quality=78,method=6)
