"""Prueba 1. ¿La tabla cerrada lee la parte reservada (604r.20-604v.10)? Uso: python3 -I analisis/prueba_reserva.py . calibrar|comprobar
Medida: parecido (1 - distancia de edición / longitud mayor) entre lo que da la tabla y el texto de la época.
Control negativo: 200 tablas con los valores barajados entre los signos. Control positivo: la parte usada para sacar la clave."""
import sys,random,json,re,unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
from tabla_gandia_1575 import valor
SEED=20300001
def norma(t):
    t=t.lower().replace('ç','c').replace('ñ','n'); t=''.join(c for c in unicodedata.normalize('NFD',t) if c.isalpha())
    t=t.replace('v','u').replace('y','i').replace('j','i').replace('z','c').replace('h',''); return re.sub(r'(.)\1+',r'\1',t)
def signos(f):
    o=[]
    for l in open(R/f'resultados/{f}',encoding='utf8'):
        if l[0]=='#': continue
        n,t=l.rstrip('\n').split(' ',1); t=re.sub(r'\{[^}]*\}','',t); o.append((n,[s for s in (x.rstrip('/') for x in t.split()) if s and s!='?']))
    return [x for x in o if x[1]]
def castellano(f):
    o=''
    for l in open(R/f'resultados/{f}',encoding='utf8'):
        if l[0]=='#' or l.startswith('606r.0'): continue
        o+=' '+re.sub(r'[()]','',l.split(' ',1)[1])
    return o
def dist(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def par(a,b): return 1-dist(a,b)/max(len(a),len(b))
def lee(li,f=valor): return norma(' '.join(re.sub(r'¿.*?\?','',f(s)) for _,ts in li for s in ts))
def mide(fase):
    L=signos('transcripcion_v1_zuniga9.txt'); i=[n for n,_ in L].index('604r.20')
    if fase=='comprobar': li=L[i:]; T=norma(castellano('f607_transcripcion_epoca.txt'))
    else:
        T=norma(castellano('f606_transcripcion_epoca.txt').split('Al(tez)a.')[0] if 0 else castellano('f606_transcripcion_epoca.txt')); T=T[T.find('despues'):]; j=[n for n,_ in L].index('603v.27'); li=L[j:i]
        T=T[T.find(norma('mas huviere')):]
    real=par(lee(li),T); tipos=sorted({s for _,ts in L for s in ts}); rng=random.Random(SEED); neg=[]
    for _ in range(200):
        v=[valor(s) for s in tipos]; rng.shuffle(v); neg.append(lee(li,dict(zip(tipos,v)).get))
    with ProcessPoolExecutor(6) as ex: neg=list(ex.map(par,neg,[T]*200,chunksize=10))
    return dict(parecido=round(real,3),letras=len(T),signos=sum(len(t) for _,t in li),sin_valor=sorted({s for _,t in li for s in t if '¿' in valor(s)}),barajadas_max=round(max(neg),3),barajadas_media=round(sum(neg)/200,3))
if __name__=='__main__':
    f=sys.argv[2]; r=mide(f); print(f,r); json.dump(r,open(R/f'resultados/prueba1_reserva_{f}.json','w'),indent=1,ensure_ascii=False)
