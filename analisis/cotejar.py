"""Coteja letra a letra la edición con lo que da la tabla v2. Uso: python3 -I analisis/cotejar.py .   Debe dar 0 diferencias en las líneas cifradas: todo lo suplido o apartado va marcado."""
import sys,re; from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import prueba_reserva as p; from tabla_gandia_1575_v2 import valor
L=lambda t:''.join(c for c in t.lower() if c.isalpha())
ed={}
for l in open(R/'resultados/edicion_gandia.txt',encoding='utf8'):
    if l.startswith('# Desde'): break
    if l[0]!='#': n,t=l.rstrip('\n').split(' ',1); ed[n]=t
mal=0; tot=0
for n,s in p.signos('transcripcion_v2_gandia.txt'):
    lit=L(''.join(re.sub(r'¿.*?\?','',valor(x)) for x in s)); e=L(re.sub(r'\[[^\]]*\]','',ed[n]).replace('{','').replace('}','')); tot+=len(lit)
    if lit!=e: mal+=1; print(n,'\n  tabla  ',lit,'\n  edición',e)
print('letras',tot,'· líneas distintas',mal,'de',len(ed)); sys.exit(bool(mal))
