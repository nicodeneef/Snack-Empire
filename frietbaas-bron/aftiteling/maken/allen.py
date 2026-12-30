import re
src=open('teken.py').read().split('# ---------- NEEF')[0];exec(src)
def T(c,f):  # kleur donkerder/lichter
    r=[int(c[i:i+2],16) for i in (1,3,5)];r=[max(0,min(255,int(v*f if f<1 else v+(255-v)*(f-1)))) for v in r];return '#%02x%02x%02x'%tuple(r)
def sp(g,side): return g if side=='r' else f'<g transform="translate(800 0) scale(-1 1)">{g}</g>'
def arm_op(c,sk,side='r',man='#ffffff',kort=0):
    if kort: g=f'<path d="M562 660 L600 604 L668 640 Q646 726 602 760 Q574 774 552 748 L540 700Z" fill="{sk}" {L}/><path d="M508 582 Q556 606 578 668 L548 742 Q520 712 498 662Z" fill="{c}" {L}/>'
    else: g=f'<path d="M508 582 Q556 612 572 674 L606 610 L668 646 Q640 730 602 764 Q570 782 544 748 Q520 714 500 662Z" fill="{c}" {L}/><path d="M524 612 Q560 660 566 720" stroke="{T(c,1.18)}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M572 674 Q566 704 576 722" {l}/><path d="M600 604 L612 588 L678 626 L668 648Z" fill="{man}" {L}/>'
    return sp(g+vuist(642,592,24,sk,T(sk,.75)),side)

# ---------- handen die echt iets vasthouden (hand op 668,562; buitenkant = rechts)
def lijn(pts,w,k,o=7): return f'<path d="{pts}" fill="none" stroke="#15171c" stroke-width="{w+2*o}" stroke-linecap="round" stroke-linejoin="round"/><path d="{pts}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arm_m(c,sk,man='#ffffff',kort=0): return re.sub(r'<g transform="translate\(642 592\).*$','',arm_op(c,sk,man=man,kort=kort))
def palm(sk,w): return f'<path d="M-50 34 C-46 6 -34 -28 -12 -38 L{w+4} -44 Q{w+24} -42 {w+24} -20 V20 Q{w+20} 48 8 66 Z" fill="{sk}" {L}/>'
def grijp(obj,sk,w,rot=8,tip=None,dx=0,dy=0):  # vingers om de voorkant, duim achterlangs
    t=-w*.35 if tip is None else tip
    v=''.join(f'<rect x="{t+e:.0f}" y="{y}" width="{w+23-t-e:.0f}" height="21" rx="10.5" fill="{sk}" stroke="#15171c" stroke-width="5"/>' for y,e in [(24,9),(5,3),(-14,0),(-33,5)])
    return f'<g transform="translate({668+dx} {562+dy})">{palm(sk,w)}<g transform="rotate({rot})">{lijn(f"M{-w+8} 0 L{-w-7} -20",18,sk,5)}{obj}{v}</g></g>'
def klem(obj,sk,rot=8):  # plat ding: vingers erachter, duim ervoor
    return f'<g transform="translate(668 562)">{palm(sk,14)}<g transform="rotate({rot})">{obj}</g>{lijn("M22 34 Q14 10 -6 -8",21,sk,6)}<path d="M8 40 L36 26 L30 52 L12 60Z" fill="{sk}"/></g>'
def zwaai(sk): return f'<g class="zwaai"><g transform="translate(664 566) rotate(14)">'+''.join(lijn(p,20,sk,6) for p in ("M-20 -20 L-34 -66","M-4 -26 L-9 -82","M14 -26 L17 -80","M30 -16 L41 -62"))+lijn("M-26 14 L-58 -10",20,sk,6)+f'<path d="M-32 -24 Q0 -40 36 -22 Q44 10 26 40 L-14 48 Q-38 20 -32 -24Z" fill="{sk}" {L}/>'+''.join(f'<path d="{p}" stroke="{sk}" stroke-width="20" stroke-linecap="round"/>' for p in ("M-19 -16 L-24 -34","M-4 -20 L-6 -40","M14 -20 L15 -40","M29 -12 L33 -30","M-22 14 L-34 6"))+f'<path d="M-18 8 Q4 -6 24 8" stroke="{T(sk,.75)}" stroke-width="5" fill="none" stroke-linecap="round"/></g></g>'
def arm_rug(c,side='l'):
    return sp(f'<path d="M508 582 Q562 610 578 690 Q588 748 538 792 Q510 812 488 796 L478 752 Q510 738 512 706 Q508 672 478 650Z" fill="{c}" {L}/><path d="M554 676 Q564 730 532 764" stroke="{T(c,1.18)}" stroke-width="9" fill="none" stroke-linecap="round"/>',side)
def arm_neer(c,sk,side='l',man=None,kort=0):
    if kort: g=f'<path d="M528 690 L580 680 L586 800 L542 804Z" fill="{sk}" {L}/><path d="M506 582 Q560 606 588 712 L530 728 Q510 700 500 660Z" fill="{c}" {L}/>'
    else: g=f'<path d="M506 582 Q560 604 580 690 L592 796 L540 804 Q524 740 498 670Z" fill="{c}" {L}/><path d="M540 630 Q562 690 568 770" stroke="{T(c,1.18)}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M538 790 L592 782 L594 800 L540 808Z" fill="{man or T(c,.8)}" {L}/>'
    h=f'<path d="M542 804 Q536 850 556 862 Q590 868 600 842 Q604 818 594 798Z" fill="{sk}" {L}/><path d="M566 830 V860 M584 828 V856" {l}/>'
    return sp(h+g,side)
def benen(c,w=0): return f'<path d="M{298-w} 770 L{290-w} 1012 Q340 1026 388 1012 L400 850 L412 1012 Q460 1026 {510+w} 1012 L{502+w} 770Z" fill="{c}" {L}/><path d="M338 830 L336 1008 M464 830 L466 1008" stroke="{T(c,.72)}" stroke-width="7" fill="none"/><path d="M400 800 V852" {l}/>'
def schoenen(c,z='#15171c'): return schoen(345,True,c,T(c,1.35),z)+schoen(455,False,c,T(c,1.35),z)
def romp(c,b=0,o=838): return f'<path d="M352 540 Q{300-b} 552 {282-b} 590 Q{280-b} 700 {288-b} {o} Q340 {o+20} 398 {o+8} Q460 {o+20} {512+b} {o} Q{520+b} 700 {518+b} 590 Q{500+b} 552 448 540Z" fill="{c}" {L}/><path d="M{498+b} 612 Q{506+b} 720 {498+b} {o-8} L{478+b} {o} Q490 720 482 620Z" fill="{T(c,.72)}"/><path d="M{300-b} 612 Q{295-b} 720 {303-b} {o-12}" stroke="{T(c,1.18)}" stroke-width="9" fill="none" stroke-linecap="round"/>'
def nek(sk,diep=586): return f'<path d="M356 460 L352 548 L400 {diep} L448 548 L444 460Z" fill="{sk}" {L}/><path d="M357 490 Q400 548 445 490 V464 H357Z" fill="{T(sk,.72)}" opacity=".75"/>'
def kraag(c): return f'<path d="M350 530 L338 556 L376 606 L400 580Z" fill="{c}" {L}/><path d="M450 530 L462 556 L424 606 L400 580Z" fill="{c}" {L}/>'
def pak(c,hemd,das=None,ruit=0):
    s=romp(c)
    if ruit: s+=''.join(f'<path d="M{x} 600 V835" stroke="#fff" stroke-width="3" opacity=".35"/>' for x in (310,340,460,490))+''.join(f'<path d="M290 {y} H510" stroke="#fff" stroke-width="3" opacity=".35"/>' for y in (640,690,740,790))
    s+=f'<path d="M352 545 L400 738 L448 545Z" fill="{hemd}" {L}/>'
    if das: s+=f'<path d="M384 586 L416 586 L424 690 L400 734 L376 690Z" fill="{das}" {L}/><path d="M378 556 H422 L416 590 H384Z" fill="{T(das,1.15)}" {L}/>'
    else: s+=f'<path d="M400 610 V730" {l}/><circle cx="406" cy="650" r="4" fill="#15171c"/><circle cx="406" cy="690" r="4" fill="#15171c"/>'
    return s+f'<path d="M352 542 L322 566 L326 612 L346 614 L336 636 L398 760 Q392 660 352 542Z" fill="{c}" {L}/><path d="M448 542 L478 566 L474 612 L454 614 L464 636 L402 760 Q408 660 448 542Z" fill="{c}" {L}/><path d="M400 758 L398 846" {l}/><circle cx="410" cy="782" r="6" fill="#15171c"/><circle cx="410" cy="816" r="6" fill="#15171c"/><path d="M302 772 L352 766 L354 788 L304 796Z M448 766 L498 772 L496 796 L446 788Z" fill="{T(c,.72)}" {l}/>'
def hoofd(k,cx,top,kin,h=470,y=516,dx=0,rot=0):
    s=h/(kin-top);W=192*s
    return f'<image filter="url(#rand)" href="{b(f"h_{k}.png")}" x="{400+dx-cx*s:.1f}" y="{y-(kin+16)*s:.1f}" width="{W:.1f}" height="{W*1040/960:.1f}"/>'
txt=lambda x,y,t,z,f='#fff',a='middle',r=0:f'<text x="{x}" y="{y}" font-family="Lilita One" font-size="{z}" fill="{f}" text-anchor="{a}" transform="rotate({r} {x} {y})">{t}</text>'
G={}
sg=lambda g:f'<g transform="translate(800 0) scale(-1 1)">{g}</g>'
# Karin: grijze blazer, mok thee
sk='#f0a06c';c='#77757c'
mok=f'''<g transform="translate(-66 -8)"><path d="M30 -24 Q72 -30 72 4 Q70 42 28 36" fill="none" stroke="#15171c" stroke-width="24"/><path d="M30 -24 Q72 -30 72 4 Q70 42 28 36" fill="none" stroke="#fff" stroke-width="11"/><path d="M-50 -46 H36 V48 Q-6 62 -50 48Z" fill="#fff" {L}/><path d="M-7 30 C-40 6 -28 -18 -7 -4 C14 -18 26 6 -7 30Z" fill="#e3202b"/><path d="M-26 -64 q-12 -18 0 -34 q12 -16 0 -32 M8 -64 q-12 -18 0 -34 q12 -16 0 -32" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/></g>'''
G['karin']=('Karin',S+sg(schoenen('#5a3a2a')+benen('#2f4a73')+arm_rug(c)+pak(c,'#ffffff')+arm_m(c,sk,T(c,.8))+grijp(mok,sk,12,0,tip=-14))+nek(sk)+hoofd('karin',95,0,155))
# Opa Willem: vest, geruit hemd, rood schort, ui
sk='#ee9a6a';c='#a8977d';R='#8c1f2c'
ui=f'<g transform="translate(-4 -14) scale(1.12)"><path d="M-6 -50 Q-20 -84 -30 -92 M0 -50 Q0 -86 6 -100 M6 -50 Q18 -76 32 -84" fill="none" stroke="#15171c" stroke-width="15" stroke-linecap="round"/><path d="M-6 -50 Q-20 -84 -30 -92 M0 -50 Q0 -86 6 -100 M6 -50 Q18 -76 32 -84" fill="none" stroke="#6fae4a" stroke-width="7" stroke-linecap="round"/><path d="M0 -58 Q12 -44 34 -30 Q62 -4 40 34 Q0 62 -40 34 Q-62 -4 -34 -30 Q-12 -44 0 -58Z" fill="#d98a34" {L}/><path d="M-6 -44 Q-40 -4 -20 40 M4 -44 Q34 -4 20 40" {l} opacity=".6"/><path d="M-34 -4 Q-30 -20 -20 -26" stroke="#ffd9a0" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
rib=''.join(f'<path d="M{x} 612 V826" stroke="{T(c,.75)}" stroke-width="4"/>' for x in (296,310,324,476,490,504))
G['willem']=('Opa Willem',S+sg(schoenen('#4a3524')+benen('#4b5060')+arm_rug(c)+romp(c)+rib+f'<path d="M352 545 L400 680 L448 545Z" fill="#26324f" {L}/><path d="M372 560 V600 M428 560 V600 M360 580 H440 M376 610 H424" stroke="#6d7fae" stroke-width="4"/><path d="M336 640 H464 L500 740 L494 900 Q400 924 306 900 L300 740Z" fill="{R}" {L}/><path d="M340 642 L330 556 M460 642 L470 556" stroke="#15171c" stroke-width="26"/><path d="M340 642 L330 556 M460 642 L470 556" stroke="{R}" stroke-width="13"/><path d="M340 800 H460 V852 Q400 868 340 852Z" fill="{T(R,.75)}" {l}/>'+arm_m(c,sk,T(c,.8))+grijp(ui,sk,44,0,tip=2))+nek(sk)+kraag('#26324f')+hoofd('willem',100,0,140))
# Nadja: trui en spijkerbroek, ijsje
sk='#ee9762';c='#f2b632'
ijs=f'<g transform="translate(0 -36)"><circle cx="-24" cy="-30" r="34" fill="#f48fb1" {L}/><circle cx="26" cy="-30" r="34" fill="#fff3d6" {L}/><circle cx="0" cy="-70" r="34" fill="#7a4a2a" {L}/><path d="M-20 -88 l10 6 M6 -92 l8 8 M-2 -66 l10 4" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/><path d="M-54 -12 H54 L6 104 H-6Z" fill="#e0a050" {L}/><path d="M-36 -10 L8 92 M-6 -10 L20 60 M36 -10 L-8 92 M6 -10 L-20 60" stroke="#a86a24" stroke-width="4"/></g>'
G['nadja']=('Nadja',S+schoenen('#f4f4f0','#e3202b')+benen('#4a78b0')+arm_neer(c,sk)+romp(c)+f'<path d="M290 812 Q400 846 510 812 L512 838 Q400 868 288 838Z" fill="{T(c,.8)}" {L}/><path d="M400 660 l14 30 33 4 -24 22 6 33 -29 -16 -29 16 6 -33 -24 -22 33 -4Z" fill="#fff" {L}/>'+nek(sk,570)+f'<path d="M346 540 Q400 612 454 540 L462 560 Q400 640 338 560Z" fill="{T(c,.8)}" {L}/>'+hoofd('nadja',97,0,167)+arm_m(c,sk,T(c,.8))+grijp(ijs,sk,28,8))
# Boer Balluf: blauwe kiel, rode zakdoek, kist aardappels
sk='#e8965e';c='#2d3f78'
import random;random.seed(3)
pot=''.join(f'<ellipse cx="{x}" cy="{y}" rx="38" ry="29" fill="{k}" {L} transform="rotate({r} {x} {y})"/><circle cx="{x-10}" cy="{y-6}" r="3" fill="#7a5526"/><circle cx="{x+12}" cy="{y-2}" r="3" fill="#7a5526"/>' for x,y,r,k in [(300,706,10,'#d9a85a'),(362,692,-14,'#e3b56a'),(432,690,12,'#d9a85a'),(498,706,-8,'#e3b56a'),(330,724,-6,'#cf9b4c'),(400,716,4,'#d9a85a'),(466,724,8,'#cf9b4c')])
kist=pot+''.join(f'<rect x="250" y="{y}" width="300" height="46" rx="5" fill="{k}" {L}/>' for y,k in [(728,'#b9803f'),(780,'#a9713c'),(832,'#b9803f')])+f'<rect x="250" y="722" width="26" height="162" fill="#8c5a2c" {L}/><rect x="524" y="722" width="26" height="162" fill="#8c5a2c" {L}/>'+txt(400,816,'BALLUF',34,'#3a2412')
vb=lambda side:sp(f'<path d="M506 582 Q580 610 596 700 Q600 780 566 800 L520 778 L528 720 L496 670Z" fill="{c}" {L}/>',side)
hb=lambda x:f'<g transform="translate({x} 806)"><path d="M-30 -26 Q-32 -36 -18 -36 H20 Q32 -34 32 -20 V20 Q30 34 16 34 H-16 Q-32 32 -32 18Z" fill="{sk}" {L}/><path d="M-30 -14 H12 M-32 2 H14 M-32 18 H12" {l}/></g>'
G['balv']=('Boer Balluf',S+schoenen('#2f6b3a')+benen('#5b4a3a')+vb('l')+vb('r')+romp(c)+nek(sk)+kraag(c)+f'<path d="M344 534 Q400 596 456 534 L460 560 Q400 624 340 560Z" fill="#d6282f" {L}/><path d="M392 594 L366 650 L392 644 L402 660 L412 640 L438 644 L410 594Z" fill="#d6282f" {L}/><circle cx="401" cy="596" r="13" fill="#b01c24" {L}/>'+kist+hb(244)+f'<g transform="translate(800 0) scale(-1 1)">{hb(244)}</g>'+hoofd('balv',90,0,149))
# Tosca: groene jas, steekwagen
sk='#dc9566';c='#12452e'
doos=lambda y,h,t,w=170:f'<rect x="{690-w/2}" y="{y}" width="{w}" height="{h}" fill="#c89255" {L}/><rect x="676" y="{y}" width="28" height="{36 if t else 60}" fill="#e2bd86" {l}/>'+(txt(690,y+h/2+32,t,34,'#4a2d12') if t else '')
kar=f'<path d="M596 560 V1040 M780 560 V1040" stroke="#15171c" stroke-width="22"/><path d="M596 560 V1040 M780 560 V1040" stroke="#d8343a" stroke-width="10"/><path d="M596 566 H780" stroke="#15171c" stroke-width="22" stroke-linecap="round"/><path d="M596 566 H780" stroke="#d8343a" stroke-width="10" stroke-linecap="round"/>'+doos(900,140,'24 STUKS')+doos(770,130,'COLA')+doos(670,100,'',140)+f'<rect x="580" y="1036" width="216" height="14" fill="#8a8f98" {L}/><circle cx="596" cy="1056" r="24" fill="#2a2c31" {L}/><circle cx="780" cy="1056" r="24" fill="#2a2c31" {L}/>'
rits=f'<path d="M400 600 V842" stroke="#9fd02a" stroke-width="7"/>'
G['tosca']=('Tosca',S+schoenen('#33363d')+benen('#2b2e36')+arm_neer(c,sk)+arm_neer(c,sk,side='r')+romp(c)+rits+f'<path d="M290 806 Q400 834 510 806 L512 838 Q400 866 288 838Z" fill="{T(c,.7)}" {L}/>'+txt(343,690,'GROOTHANDEL',14)+txt(343,711,'NAOMI BV',19,'#9fd02a')+nek(sk)+kraag(c)+hoofd('tosca',100,8,148)+f'<g transform="translate(-86 34)">{kar}</g>')
# Jerry: polo Bestelzuil, stekker
sk='#f0a06c';c='#23212e'
stek=f'''<g transform="translate(0 -10)">{lijn("M0 48 Q4 96 44 112 Q96 134 84 220 Q72 300 112 360 Q134 404 96 452",8,"#f4f4f0",5)}<path d="M-14 -56 V-94 M14 -56 V-94" stroke="#15171c" stroke-width="17" stroke-linecap="round"/><path d="M-14 -56 V-92 M14 -56 V-92" stroke="#c7ccd4" stroke-width="7" stroke-linecap="round"/><path d="M-34 -58 H34 V14 Q32 40 12 50 H-12 Q-32 40 -34 14Z" fill="#fff" {L}/></g>'''
G['jerryzuil']=('Jerry',S+schoenen('#f4f4f0','#23c8c8')+benen('#3b4256')+arm_neer(c,sk,kort=1)+romp(c)+f'<path d="M296 566 Q330 590 330 640 L290 690 Q284 620 296 566Z M504 566 Q470 590 470 640 L510 690 Q516 620 504 566Z" fill="#f0268a" {l}/>'+f'<rect x="352" y="672" width="18" height="30" rx="3" fill="none" stroke="#2ad4d4" stroke-width="4"/>'+txt(378,696,'Bestelzuil',22,'#fff','start')+arm_m(c,sk,kort=1)+grijp(stek,sk,30,0)+f'<path d="M560 664 L548 742 M242 710 L272 724" stroke="#2ad4d4" stroke-width="9" stroke-linecap="round"/>'+nek(sk)+kraag(c)+f'<path d="M342 556 L376 602 M458 556 L424 602" stroke="#2ad4d4" stroke-width="7" stroke-linecap="round"/>'+hoofd('jerryzuil',90,3,120))
# Daan: gestreepte trui, scanner
sk='#f5a873';c='#1f8791'
scan=f'<g transform="translate(8 -16)"><path d="M84 -78 L126 -98 M88 -65 H136 M84 -52 L126 -32" stroke="#ff4b4b" stroke-width="8" stroke-linecap="round"/><path d="M-34 -98 H52 Q74 -98 74 -78 V-54 Q74 -36 52 -36 H18 L10 70 H-30 L-22 -36 H-34 Q-50 -40 -50 -66 Q-50 -92 -34 -98Z" fill="#3a3f4a" {L}/><rect x="60" y="-86" width="16" height="42" rx="4" fill="#e3202b" {l}/><rect x="-34" y="-84" width="56" height="30" rx="4" fill="#9be38a" {l}/></g>'
G['daan']=('Daan',S+schoenen('#e9e9e4','#1f8791')+benen('#3c4a66')+arm_neer(c,sk)+romp(c)+f'<path d="M282 690 Q400 716 518 690 L516 752 Q400 778 284 752Z" fill="#fff" {l}/><path d="M282 702 Q400 728 518 702 L516 740 Q400 766 284 740Z" fill="#f0c02e"/><path d="M290 812 Q400 840 510 812 L512 838 Q400 866 288 838Z" fill="{T(c,.75)}" {L}/>'+arm_m(c,sk,T(c,.75))+grijp(scan,sk,20,4)+nek(sk)+f'<path d="M346 540 Q400 620 454 540 L462 560 Q400 648 338 560Z" fill="{T(c,.75)}" {L}/>'+hoofd('daan',95,5,114))
# Leon: beige pak, koelkast met deuk
sk='#ee8f58';c='#c3a682'
koel=f'<rect x="586" y="622" width="196" height="430" rx="20" fill="#e9eef2" {L}/><path d="M752 640 V1040" stroke="#c3ccd4" stroke-width="22"/><path d="M588 770 H780" {L} fill="none"/><path d="M612 690 V740 M612 800 V880" stroke="#15171c" stroke-width="14" stroke-linecap="round"/><path d="M660 880 Q700 862 726 900 Q738 942 700 954 Q656 952 650 916Z" fill="#c3ccd4" {l}/><path d="M676 896 Q700 894 706 918 M664 920 L684 926 M700 940 L706 924" {l}/><rect x="606" y="1052" width="30" height="16" fill="#15171c"/><rect x="734" y="1052" width="30" height="16" fill="#15171c"/>'+f'<rect x="660" y="672" width="76" height="62" fill="#ffd23f" {l} transform="rotate(6 698 703)"/>'+txt(698,712,'GRATIS',21,'#15171c',r=6)
G['leon']=('Leon',S+f'<g transform="translate(14 0)">{koel}</g>'+schoenen('#5a3520')+benen('#8f7858')+sg(arm_rug(c))+pak(c,'#fff','#4a2a1c')+sg(arm_m(c,sk)+zwaai(sk))+nek(sk)+kraag('#fff')+hoofd('leon',99,0,140))
# Fenna: roze hoodie, oranje shirt, rugzak, notitieblok
sk='#f49a66';c='#ec4d86'
blok=f'<g transform="translate(-14 -52)"><rect x="-56" y="-96" width="116" height="150" rx="6" fill="#fdf3d8" {L}/>'+''.join(f'<path d="M-40 {y} H{x}" stroke="#8a94a8" stroke-width="5" stroke-linecap="round"/>' for y,x in [(-34,42),(-14,34),(6,44),(26,20)])+txt(2,-52,'NIEUWS!',24,'#e3202b')+''.join(f'<path d="M{x} -108 V-84" stroke="#15171c" stroke-width="7" stroke-linecap="round"/>' for x in (-40,-19,2,23,44))+'</g>'
G['fenna']=('Fenna',S+f'<path d="M292 560 Q230 600 244 760 Q250 800 300 806 H500 Q550 800 556 760 Q570 600 508 560Z" fill="#2b8a92" {L}/>'+schoenen('#ffd23f','#ffffff')+benen('#4a78b0')+arm_neer(c,sk)+romp(c)+f'<path d="M354 548 L372 700 Q400 716 428 700 L446 548Z" fill="#f28a2e" {L}/><path d="M400 706 V842" {l}/><path d="M318 552 Q312 640 326 720 M482 552 Q488 640 474 720" fill="none" stroke="#15171c" stroke-width="28"/><path d="M318 552 Q312 640 326 720 M482 552 Q488 640 474 720" fill="none" stroke="#3a3f4a" stroke-width="15"/>'+f'<path d="M322 566 Q330 500 400 500 Q470 500 478 566 Q440 540 400 560 Q360 540 322 566Z" fill="{T(c,.78)}" {L}/>'+nek(sk,580)+f'<path d="M352 540 Q320 548 316 584 Q350 640 400 640 Q450 640 484 584 Q480 548 448 540 Q440 594 400 600 Q360 594 352 540Z" fill="{c}" {L}/>'+hoofd('fenna',93,0,147)+arm_m(c,sk,T(c,.8))+klem(blok,sk,6))
# Ben: donkerblauw uniform, thermometer
sk='#ee9d72';c='#262d42'
therm=f'<g transform="translate(0 34)"><rect x="-19" y="-150" width="38" height="180" rx="19" fill="#fff" {L}/><rect x="-6" y="-84" width="12" height="100" fill="#e3202b"/><circle cx="0" cy="36" r="30" fill="#e3202b" {L}/>'+''.join(f'<path d="M4 {y} H16" stroke="#15171c" stroke-width="4"/>' for y in range(-126,-20,20))+'</g>'
G['ben']=('Ben',S+schoenen('#22252d')+benen(c,6)+arm_rug(c)+romp(c,8)+f'<path d="M400 600 V842" stroke="#cbb79a" stroke-width="6"/><path d="M286 574 L330 552 L338 570 L292 594Z M514 574 L470 552 L462 570 L508 594Z" fill="#e2b32c" {L}/><path d="M364 580 L396 706 M436 580 L404 706" stroke="#1f5fa8" stroke-width="13"/><rect x="368" y="700" width="64" height="78" rx="6" fill="#fff" {L}/><circle cx="388" cy="730" r="12" fill="#ee9d72"/><path d="M410 724 H424 M410 738 H424 M380 758 H422" stroke="#1f5fa8" stroke-width="5"/><rect x="306" y="660" width="42" height="56" rx="8" fill="#3a3632" {l}/><circle cx="327" cy="682" r="9" fill="#111"/>'+arm_m(c,sk,T(c,.7))+grijp(therm,sk,19,8)+nek(sk)+f'<path d="M346 522 L328 566 L380 626 L400 590Z" fill="{c}" {L}/><path d="M454 522 L472 566 L420 626 L400 590Z" fill="{c}" {L}/>'+hoofd('ben',101,0,133))
# Herman: geruit beige jasje, spaarvarken
sk='#f0a57c';c='#c4ae98'
var=f'<g transform="translate(560 956) scale(1.95)"><path d="M-40 34 V56 H-18 V38 M20 38 V56 H44 V32" fill="#f48fb1" {L}/><ellipse cx="0" cy="-4" rx="76" ry="52" fill="#f48fb1" {L}/><path d="M-60 -34 L-66 -66 L-30 -50Z" fill="#f06a98" {L}/><ellipse cx="-72" cy="4" rx="18" ry="22" fill="#f06a98" {L}/><circle cx="-76" cy="0" r="3" fill="#15171c"/><circle cx="-68" cy="6" r="3" fill="#15171c"/><circle cx="-42" cy="-14" r="6" fill="#15171c"/><path d="M-4 -44 H34" stroke="#15171c" stroke-width="9" stroke-linecap="round"/><path d="M74 -10 q20 -4 14 -20 q-12 -8 -14 8" {l}/><path d="M-20 -34 Q0 -44 -6 -34" stroke="#ffc6da" stroke-width="8" fill="none"/><circle cx="16" cy="-62" r="22" fill="#ffd23f" {L}/>'+txt(16,-52,'€',28,'#a87a10')+f'<path d="M-8 -44 H40 V-30 H-8Z" fill="#f48fb1"/><path d="M-8 -45 H40" stroke="#15171c" stroke-width="8" stroke-linecap="round"/>'+'</g>'
G['herman']=('Herman',S+schoenen('#4a3524')+benen('#3e4658')+arm_rug(c)+arm_neer(c,sk,side='r',man='#fff')+pak(c,'#fff',ruit=1)+nek(sk)+kraag('#fff')+hoofd('herman',106,2,160)+var)
# Willeke: olijfgroene blazer, paraplu
sk='#cd7a3e';c='#7d8450'
par=f'<path d="M640 560 V1050" stroke="#15171c" stroke-width="20" stroke-linecap="round"/><path d="M640 560 V1050" stroke="#c7ccd4" stroke-width="7" stroke-linecap="round"/><path d="M618 650 H662 L684 830 Q672 850 662 836 Q652 852 640 838 Q628 852 618 836 Q608 850 596 830Z" transform="translate(0 1660) scale(1 -1) translate(0 -20)" fill="#e3202b" {L}/><path d="M640 840 L628 1024 M640 840 L652 1024" {l}/><path d="M640 560 V530 Q640 496 672 496 Q702 498 700 528" fill="none" stroke="#15171c" stroke-width="28" stroke-linecap="round"/><path d="M640 560 V530 Q640 496 672 496 Q702 498 700 528" fill="none" stroke="#a9713c" stroke-width="14" stroke-linecap="round"/>'
G['willeke']=('Willeke',S+schoenen('#6b4226')+benen('#3a3a42')+arm_rug(c)+pak(c,'#f4efe2')+nek(sk)+hoofd('willeke',92,2,150)+f'<g transform="translate(16 0)">'+arm_m(c,sk,T(c,.8))+grijp(f'<g transform="translate(-640 -556)">{par}</g>',sk,11,0)+'</g>')
# Samira: bloemenbloes, klok
sk='#e8965c';c='#0f4d55'
bl=lambda x,y,r,k='#f6a81c':f'<path d="M0 -26 Q26 -12 6 24 Q10 -4 0 -26Z" fill="{k}" transform="translate({x} {y}) rotate({r})"/>'
klok=f'<g transform="translate(4 -62)"><path d="M-54 -58 L-74 -80 M54 -58 L74 -80" stroke="#15171c" stroke-width="13" stroke-linecap="round"/><circle r="80" fill="#e3202b" {L}/><circle r="60" fill="#fff" {L}/>'+''.join(f'<path d="M0 -50 V-40" stroke="#15171c" stroke-width="6" transform="rotate({a})"/>' for a in range(0,360,30))+'<path d="M0 0 H32 M0 0 V-44" stroke="#15171c" stroke-width="8" stroke-linecap="round"/><circle r="7" fill="#e3202b"/></g>'
G['samira']=('Samira',S+sg(schoenen('#22252d')+benen('#2b2e36')+arm_neer(c,sk)+romp(c)+''.join(bl(*v) for v in [(310,610,0),(330,700,50),(300,780,-20),(372,760,30,'#f4efe2'),(440,700,-40),(486,630,20),(480,760,60),(430,800,0,'#f4efe2'),(350,640,100,'#f4efe2')])+'<path d="M400 610 V842" '+l+'/>')+nek(sk,600)+kraag(c)+hoofd('samira',104,2,134)+sg(arm_m(c,sk,T(c,.8))+klem(klok,sk,0)+bl(556,690,20)+bl(620,700,60,'#f4efe2')))
# Hector: donker pak, nummertje
sk='#e98f58';c='#262a42'
num=f'<g transform="translate(-8 -52)"><path d="M-54 -96 L-42 -108 L-30 -96 L-18 -108 L-6 -96 L6 -108 L18 -96 L30 -108 L42 -96 L54 -108 V60 H-54Z" fill="#fff" {L}/>'+txt(0,-60,'UW NUMMER',15,'#5a6274')+txt(0,10,'842',50,'#e3202b')+'</g>'
G['hector']=('Hector',S+schoenen('#2a1c14')+benen(c)+arm_rug(c)+pak(c,'#bcd0f2','#2c3266')+arm_m(c,sk,'#bcd0f2')+klem(num,sk,6)+nek(sk)+kraag('#bcd0f2')+hoofd('hector',101,2,125))
def neef_nieuw(s):
    a=s.index('<!-- arm met puntzak -->');e=s.index('<!-- nek, kraag, hoofd -->');k='#e88a55'
    return ('Meneer De Neef',s[:a]+arm_m('#2f3c5a',k)+grijp(puntzak(0,-22,1.1),k,36,8)+s[e:])
if __name__=='__main__':
    ns={'__name__':'x'};exec(open('teken.py').read(),ns)
    G['cees']=('Cees',ns['cees']);G['neef']=neef_nieuw(ns['neef'])
    import json;json.dump(G,open('poppen.json','w'))
