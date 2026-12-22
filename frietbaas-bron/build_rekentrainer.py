# Bouwt ../frietbaas-rekentrainer.html. Stijl komt uit frietbaas.template.html (zelfde uiterlijk).
import os, re
here = os.path.dirname(os.path.abspath(__file__))
main = open(os.path.join(here, 'frietbaas.template.html'), encoding='utf-8').read()
style = re.search(r'<style>\n(.*?)</style>', main, re.S).group(1)
src = open(os.path.join(here, 'rekentrainer.template.html'), encoding='utf-8').read()
anon = os.environ.get('ANON') or open(os.path.join(here, 'anon.txt')).read().strip()
out = src.replace('__STYLE__', style).replace('__ANON__', anon)
open(os.path.join(here, '..', 'frietbaas-rekentrainer.html'), 'w', encoding='utf-8').write(out)
print(len(out))
