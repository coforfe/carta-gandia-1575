"""Tabla de edición: la sellada más dos valores que solo salen en la carta de Gandía, deducidos del sentido (inferidos, no comprobados en otro texto)."""
from tabla_gandia_1575 import valor as v1
NUEVOS={'7':'o','lis':'sumagestad'}
def valor(s): return NUEVOS.get(s.rstrip('?')) or v1(s)
