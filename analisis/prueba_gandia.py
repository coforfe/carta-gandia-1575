"""Prueba 2. ¿La tabla sacada de la carta de Zúñiga da castellano en la de Gandía? Uso: python3 -I analisis/prueba_gandia.py . calibrar|comprobar
Medida: media del log10 de probabilidad de cada letra según las tres anteriores (Quijote, misma normalización).
Controles: trozos de la carta de Zúñiga del mismo largo con la misma tabla (positivo); 200 tablas barajadas (negativo)."""
import sys,json,random,math,collections
from pathlib import Path
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import prueba_reserva as p
SEED=20300002
t=p.norma(open(R/'datos/referencia/pg2000_es_quijote.txt',encoding='utf8').read()[2000:-20000])
C4=collections.Counter(t[i:i+4] for i in range(len(t)-3)); C3=collections.Counter(t[i:i+3] for i in range(len(t)-3))
def nota(x): return sum(math.log10((C4[x[i:i+4]]+.05)/(C3[x[i:i+3]]+1)) for i in range(len(x)-3))/(len(x)-3)
Z=p.signos('transcripcion_v1_zuniga9.txt'); G=p.signos('transcripcion_v1_gandia.txt')
def ventanas(L,n):
    s=[x for _,ts in L for x in ts]; return [[('',s[i:i+n])] for i in range(0,len(s)-n+1,n)]
def barajadas(L,k=200):
    tipos=sorted({s for _,ts in Z+G for s in ts}); rng=random.Random(SEED); o=[]
    for _ in range(k):
        v=[p.valor(s) for s in tipos]; rng.shuffle(v); o.append(nota(p.lee(L,dict(zip(tipos,v)).get)))
    return o
if __name__=='__main__':
    f=sys.argv[2]; n=sum(len(ts) for _,ts in G); fin=[a for a,_ in Z].index('604r.20'); T=Z[:fin]
    if f=='calibrar': pos=[round(nota(p.lee(v)),3) for v in ventanas(T,n)]; b=barajadas(ventanas(T,n)[0]); r=dict(signos=n,zuniga_trozos=pos,barajadas_max=round(max(b),3),barajadas_media=round(sum(b)/len(b),3))
    else:
        b=barajadas(G); sv=[s for _,ts in G for s in ts if '¿' in p.valor(s)]
        r=dict(signos=n,gandia=round(nota(p.lee(G)),3),barajadas_max=round(max(b),3),barajadas_media=round(sum(b)/len(b),3),con_valor=round(1-len(sv)/n,3),sin_valor=sorted(set(sv)))
    print(f,r); json.dump(r,open(R/f'resultados/prueba2_gandia_{f}.json','w'),indent=1,ensure_ascii=False)
