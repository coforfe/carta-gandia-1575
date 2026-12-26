"""Salida literal de la tabla, línea a línea. Uso: python3 -I analisis/leer.py . zuniga9|gandia [desde hasta]"""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'analisis')); import prueba_reserva as p
L=p.signos(f'transcripcion_v1_{sys.argv[2]}.txt'); N=[n for n,_ in L]
a,b=(N.index(sys.argv[3]),N.index(sys.argv[4])) if len(sys.argv)>4 else (0,len(N)-1)
for n,t in L[a:b+1]: print(n,' '.join(p.valor(s) or '·' for s in t))
