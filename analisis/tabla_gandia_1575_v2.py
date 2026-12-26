"""Tabla de edición: la sellada (tabla_gandia_1575.py, que no se toca) más lo aprendido después de la prueba 1."""
from tabla_gandia_1575 import valor as v1
SENTIDO={'7':'o','lis':'sumagestad'}   # solo en la carta de Gandía; deducidos del sentido
RESERVA={'49':'paraque','66':'porque','[5]':'alemania','[25]b':'avisa','[27]':'aunque','[142]':'españa','dus':'secretario','quus':'verdad','so':'parte'}   # los da el texto de la época del f. 607r
DUDOSO={'[12]':'antes'}   # sale una vez (603v.16); la copia de la época parece decir «alli antes»
NUEVOS={**SENTIDO,**RESERVA,**DUDOSO}
def valor(s): return NUEVOS.get(s.rstrip('?')) or v1(s)
