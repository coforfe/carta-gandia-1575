"""Clave de la carta de Zúñiga del 9 de octubre de 1575, sacada SOLO de 603r.1-604r.19 y de su texto de la época (ff. 606r-v).
Regla: signo base = consonante; marca = vocal (- e · + o · b a · s i · . u); sin marca, la consonante sola.
Ángulo hacia abajo (~) mete una r; ángulo hacia arriba (^), una l; punto encima (*) dobla la letra (ll, ss, ñ); rasgo inclinado (') = signo nulo."""
import re
VOC={'-':'e','+':'o','b':'a','s':'i','.':'u','':''}
BASE={'b':'d','p':'t','e':'l','9':'s','h':'r','f':'n','2':'c','2,':'ç','6':'m','q':'v','g':'p','a':'b','4':'g','8':'qu','E':'z','c':'f','s':'j','D':'h','Z':'ch','x':'x','v':'y'}
DOBLE={'e*':'ll','9*':'ss','f*':'ñ'}
SOLOS={'3':'e','o':'a','A':'a','v':'y','14':'o','12':'e','q':'u','s':'i','R':'u'}
PALABRAS={'o*':'a','[99]':'despues','[112]':'duque','[101]':'dicho','[101]b':'dicha','[10]':'dicho','[22]':'assi','[45]':'cardenal','[54]':'cavallero','[66]':'como','[76]':'consejo','[85]':'cosa',
 '[3]':'agora','[8]':'amigo','99':'rey','48':'para','66':'paraque','16':'muy','52':'paz','56':'pero','84':'quando','6as':'reyna','6es':'reyno','me':'hasta','mo':'hermano','ho':'gente','hu':'genova',
 'fus':'señor','gus':'siempre','ges':'servicio','tis':'vuestraalteza','Zi':'mucho','fe':'francese','que':'inglaterra','xa':'manera','Lo':'guerra','ye':'mente','S':''}
def valor(s):
    s=s.rstrip('?')
    if "'" in s: return ''
    if s in PALABRAS: return PALABRAS[s]
    if s in SOLOS: return SOLOS[s]
    m=re.fullmatch(r"(2,|[A-Za-z0-9])([*]?)([~^]?)([-+bs.]?)",s)
    if not m or m[1] not in BASE or (m[2] and m[1]+'*' not in DOBLE): return '¿'+s+'?'
    c=DOBLE[m[1]+'*'] if m[2] else BASE[m[1]]
    if m[1]=='8' and m[4]=='.': return 'qu'
    return c+{'~':'r','^':'l','':''}[m[3]]+VOC[m[4]]
