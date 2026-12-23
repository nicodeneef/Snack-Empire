# Bouwt ../frietbaas-rekentrainer.html. Stijl komt uit frietbaas.template.html (zelfde uiterlijk).
import os, re
here = os.path.dirname(os.path.abspath(__file__))
main = open(os.path.join(here, 'frietbaas.template.html'), encoding='utf-8').read()
style = re.search(r'<style>\n(.*?)</style>', main, re.S).group(1)
src = open(os.path.join(here, 'rekentrainer.template.html'), encoding='utf-8').read()
anon = os.environ.get('ANON') or open(os.path.join(here, 'anon.txt')).read().strip()
# grafieken en minimumloon staan op één plek: in het spel
blok = lambda n: re.search(r'^const ' + n + r' = .*?(?=\n(?:const |STEP|//|function |TRAINERS|DAY_DEFS))', main, re.S | re.M).group(0)
src = src.replace('__UIT_SPEL__', '\n'.join(blok(n) for n in ['MINLOON', 'minTabel', 'CIRKEL_K', 'cirkelSvg', 'cirkelBlok', 'lijnSvg', 'lijnBlok']))
out = src.replace('__STYLE__', style).replace('__ANON__', anon)
open(os.path.join(here, '..', 'frietbaas-rekentrainer.html'), 'w', encoding='utf-8').write(out)
print(len(out))
