import base64
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
L='stroke="#15171c" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
l='fill="none" stroke="#15171c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
def puntzak(x,y,s=1,r=0):
    f=''.join(f'<rect x="{i*13-38}" y="{-62-h}" width="13" height="{80+h}" rx="2" fill="#f6c93b" stroke="#15171c" stroke-width="4" transform="rotate({(i-2.5)*5} 0 20)"/>' for i,h in enumerate([8,24,14,30,10,20]))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{f}<path d="M-50 -20 Q0 0 50 -20 L12 88 Q0 98 -12 88Z" fill="#e3202b" {L}/><path d="M-22 -8 L-5 90 L6 90 L18 -8 Q0 -4 -22 -8Z" fill="#fff"/><path d="M-50 -20 Q0 0 50 -20 L12 88 Q0 98 -12 88Z" fill="none" {L}/></g>'
def vuist(x,y,r,skin,sh):  # vuist om een steel/puntzak; duim links
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="M-34 -22 Q-36 -36 -20 -36 L22 -36 Q38 -34 38 -18 L38 18 Q36 36 18 36 L-16 36 Q-34 34 -34 16Z" fill="{skin}" {L}/><path d="M4 -18 H36 M4 0 H37 M4 18 H34" {l}/><path d="M-32 -8 Q-10 -26 8 -14 Q14 -4 2 2 Q-10 2 -16 12" fill="{skin}" {l}/><path d="M-26 22 Q0 34 30 22" stroke="{sh}" stroke-width="6" fill="none" opacity=".6"/></g>'
def schoen(x,flip,c,c2,zool):
    s=-1 if flip else 1
    return f'<g transform="translate({x} 1040) scale({s} 1)"><path d="M-36 -34 L30 -34 Q40 -14 82 -4 Q104 4 100 26 L-38 26 Z" fill="{c}" {L}/><path d="M-20 -14 Q24 -18 56 2" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" opacity=".8"/><path d="M-40 22 H102 V36 H-40Z" fill="{zool}" {L}/></g>'
S='<filter id="rand" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="4.5" result="d"/><feGaussianBlur in="d" stdDeviation=".8" result="e"/><feFlood flood-color="#15171c"/><feComposite in2="e" operator="in" result="r"/><feMerge><feMergeNode in="r"/><feMergeNode in="SourceGraphic"/></feMerge></filter><ellipse cx="400" cy="1076" rx="250" ry="22" fill="#000" opacity=".28"/>'
# ---------- NEEF
N='#2f3c5a';N2='#222c45';N3='#46567d';sk='#e88a55';sh='#b85c30'
frt=lambda x,y,r:f'<rect x="{x-4}" y="{y-12}" width="9" height="25" rx="1.5" fill="#f6c93b" stroke="#a87a10" stroke-width="1.5" transform="rotate({r} {x} {y})"/>'
neef=f'''{S}
{schoen(345,True,'#3a2418','#7a5236','#15171c')}{schoen(455,False,'#3a2418','#7a5236','#15171c')}
<path d="M298 770 L290 1012 Q340 1026 388 1012 L400 850 L412 1012 Q460 1026 510 1012 L502 770Z" fill="{N}" {L}/>
<path d="M338 830 L336 1008 M464 830 L466 1008" stroke="{N2}" stroke-width="7" fill="none"/><path d="M400 800 V852" {l}/>
<path d="M304 1000 Q340 1012 380 1002" {l}/>
<!-- arm in zak -->
<path d="M292 582 Q238 610 222 690 Q212 748 262 792 Q290 812 312 796 L322 752 Q290 738 288 706 Q292 672 322 650Z" fill="{N}" {L}/>
<path d="M246 676 Q236 730 268 764" stroke="{N3}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M284 700 Q300 690 306 672" {l}/>
<!-- lijf -->
<path d="M352 540 Q300 552 282 590 Q280 700 288 838 Q340 858 398 846 Q460 858 512 838 Q520 700 518 590 Q500 552 448 540Z" fill="{N}" {L}/>
<path d="M500 610 Q506 720 498 830 L478 838 Q490 720 482 620Z" fill="{N2}"/><path d="M298 610 Q294 720 302 826" stroke="{N3}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M352 545 L400 738 L448 545Z" fill="#fff" {L}/><path d="M362 580 L396 715" stroke="#cfd6e4" stroke-width="7"/>
<path d="M384 586 L416 586 L424 690 L400 734 L376 690Z" fill="#1f3a78" {L}/><path d="M378 556 H422 L416 590 H384Z" fill="#274690" {L}/>
{frt(396,572,60)}{frt(392,622,-25)}{frt(410,642,35)}{frt(394,672,70)}{frt(405,704,-15)}
<path d="M352 542 L322 566 L326 612 L346 614 L336 636 L398 760 Q392 660 352 542Z" fill="{N}" {L}/><path d="M448 542 L478 566 L474 612 L454 614 L464 636 L402 760 Q408 660 448 542Z" fill="{N}" {L}/>
<path d="M400 758 L398 846" {l}/><circle cx="410" cy="782" r="6" fill="#15171c"/><circle cx="410" cy="816" r="6" fill="#15171c"/>
<path d="M302 772 L352 766 L354 788 L304 796Z" fill="{N2}" {l}/><path d="M448 766 L498 772 L496 796 L446 788Z" fill="{N2}" {l}/>
<g transform="translate(462 590)"><g stroke="#8a6410" stroke-width="1.5" fill="#f6c93b"><rect x="-10" y="-20" width="5" height="22" transform="rotate(-10)"/><rect x="-3" y="-24" width="5" height="24"/><rect x="4" y="-20" width="5" height="22" transform="rotate(10)"/></g><path d="M-13 -4 H13 L0 26Z" fill="#e3202b" stroke="#fff" stroke-width="2.5"/></g>
<!-- arm met puntzak -->
{puntzak(640,560,1.05,8)}
<path d="M508 582 Q556 612 572 674 L606 610 L668 646 Q640 730 602 764 Q570 782 544 748 Q520 714 500 662Z" fill="{N}" {L}/>
<path d="M524 612 Q560 660 566 720" stroke="{N3}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M572 674 Q566 704 576 722" {l}/>
<path d="M600 604 L612 588 L678 626 L668 648Z" fill="#fff" {L}/>
{vuist(642,592,24,sk,sh)}
<!-- nek, kraag, hoofd -->
<path d="M356 470 L352 552 L400 586 L448 552 L444 470Z" fill="{sk}" {L}/><path d="M356 500 Q400 545 446 500 L446 480 H356Z" fill="{sh}" opacity=".75"/>
<path d="M350 530 L340 556 L378 602 L400 578Z" fill="#fff" {L}/><path d="M450 530 L460 556 L422 602 L400 578Z" fill="#fff" {L}/>
<image filter="url(#rand)" href="{b('h_neef.png')}" x="193" y="36" width="414" height="488"/>'''
# ---------- CEES
B='#2f7fb0';B2='#1f5c86';sk='#ee9464';sh='#b9603a';R='#e3202b';R2='#ad131d'
def blad(x,y,r,s=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 -22 Q16 -8 0 22 Q-16 -8 0 -22Z" fill="#f28a2e"/><path d="M4 14 Q26 4 28 -14 Q8 -10 4 14Z" fill="#ffc25a"/></g>'
duif=f'''<g transform="translate(130 262) scale(-.95 .95)"><path d="M-30 58 L-40 84 L-2 82Z" fill="#c95a10" {L}/>
<path d="M50 40 Q86 44 104 66 L70 72 Q40 74 20 66Z" fill="#d9670f" {L}/><path d="M-40 -34 Q-38 -62 -10 -62 Q14 -60 16 -34 Q18 -12 52 4 Q80 22 74 48 Q56 74 6 70 Q-38 64 -42 24 Q-44 -4 -40 -34Z" fill="#f58220" {L}/>
<path d="M0 14 Q40 6 70 40 Q40 58 14 44 Q0 34 0 14Z" fill="#d9670f" {L}/><path d="M16 30 Q36 28 50 38" {l}/><path d="M-36 -12 Q-14 2 12 -12 L16 2 Q-12 18 -40 4Z" fill="#ffb066"/>
<path d="M-40 -42 L-66 -32 L-39 -26Z" fill="#6b6b70" {l}/><circle cx="-18" cy="-40" r="9" fill="#fff" stroke="#15171c" stroke-width="3"/><circle cx="-20" cy="-40" r="4" fill="#15171c"/><path d="M-30 -53 L-8 -48" {l}/>
<path d="M-4 70 V86 M16 70 V84" stroke="#c43c3c" stroke-width="7" stroke-linecap="round"/></g>'''
cees=f'''{S}
{schoen(338,True,'#f4f4f0','#c9c9c4','#e3202b')}{schoen(462,False,'#f4f4f0','#c9c9c4','#e3202b')}
<path d="M282 780 L278 1012 Q330 1028 386 1012 L400 880 L414 1012 Q470 1028 522 1012 L518 780Z" fill="#3b4a63" {L}/><path d="M326 850 L322 1006 M478 850 L480 1006" stroke="#5d7090" stroke-width="8" fill="none"/>
<path d="M280 990 Q330 1004 386 992 M414 992 Q470 1004 522 990" {l}/>
<!-- arm in de zij (rechts) -->
<path d="M520 600 Q590 630 618 706 Q622 740 592 762 L532 800 L508 764 L560 716 L500 676Z" fill="{sk}" {L}/>
<path d="M514 596 Q570 612 598 668 L548 716 L500 684Z" fill="{B}" {L}/>{blad(552,656,40,.8)}
<!-- buik -->
<path d="M346 548 Q286 562 270 604 Q250 720 264 820 Q330 852 400 850 Q470 852 536 820 Q550 720 530 604 Q514 562 454 548Z" fill="{B}" {L}/>
<path d="M514 640 Q536 730 516 822 L494 830 Q514 730 500 640Z" fill="{B2}"/>
{blad(300,610,-20)}{blad(286,690,30)}{blad(290,780,-40)}{blad(506,612,25)}{blad(516,700,-30)}{blad(508,790,15)}
<path d="M322 640 Q400 664 478 640 L520 742 L516 912 Q400 940 284 912 L280 742Z" fill="{R}" {L}/><path d="M470 652 L508 742 L504 906 L478 914 Q490 780 470 652Z" fill="{R2}" opacity=".7"/>
<path d="M324 642 L350 552 M476 642 L450 552" stroke="#15171c" stroke-width="22"/><path d="M324 642 L350 552 M476 642 L450 552" stroke="{R}" stroke-width="10"/>
<text x="400" y="732" font-family="Lilita One" font-size="52" fill="#ffd23f" text-anchor="middle">CEES</text><text x="400" y="778" font-family="Lilita One" font-size="44" fill="#fff" text-anchor="middle">PATAT</text>
<path d="M326 812 H474 V870 Q400 888 326 870Z" fill="{R2}" {l}/><path d="M350 838 q8 -14 18 0 q-4 12 -18 0" fill="#ffd23f" opacity=".85"/>
<g transform="rotate(-10 140 668)">
<rect x="128" y="470" width="18" height="260" rx="5" fill="#a9713c" {L}/>
<g transform="rotate(-7 137 410)"><rect x="42" y="330" width="190" height="150" rx="12" fill="#ffd23f" {L}/><text x="137" y="384" font-family="Lilita One" font-size="38" fill="#15171c" text-anchor="middle">PATAT</text><text x="137" y="452" font-family="Lilita One" font-size="62" fill="{R}" text-anchor="middle">€ 2,50</text></g>{duif}</g>
<!-- arm met bord (links) -->
<path d="M262 690 Q214 716 176 704 L160 640 L206 634 L262 616Z" fill="{sk}" {L}/>
<path d="M282 594 Q246 604 208 630 L204 704 Q240 716 292 690Z" fill="{B}" {L}/>{blad(248,652,-60,.8)}
<path d="M126 634 H160 Q178 636 178 656 V684 Q178 704 160 704 H126Z" fill="{sk}" {L}/>{''.join(f'<rect x="{x}" y="{y}" width="{174-x}" height="21" rx="10.5" fill="{sk}" stroke="#15171c" stroke-width="5"/>' for y,x in [(685,122),(667,115),(649,113),(631,118)])}
<path d="M352 480 L346 556 Q400 610 454 556 L448 480Z" fill="{sk}" {L}/>
<path d="M348 532 L330 560 L370 612 L400 584Z" fill="{B}" {L}/><path d="M452 532 L470 560 L430 612 L400 584Z" fill="{B}" {L}/>
<image filter="url(#rand)" href="{b('h_cees.png')}" x="178" y="22" width="436" height="539"/>'''
def pagina(inh,w):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="1120" viewBox="0 0 {w} 1120">{inh}</svg>'''
open('neef.svg','w').write(pagina(neef,800));open('cees.svg','w').write(pagina(cees,800))
