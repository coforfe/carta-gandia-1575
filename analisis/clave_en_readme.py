"""Escribe en los dos README la tabla de la clave y el texto de la lectura, entre sus marcas <!-- … -->. Uso: python3 -I analisis/clave_en_readme.py .
Los signos de las tablas salen de las transcripciones y sus valores de tabla_gandia_1575_v2.py: no se corrigen a mano."""
import sys,re
from pathlib import Path
from collections import Counter
R=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(R/'analisis'))
import prueba_reserva as P, tabla_gandia_1575_v2 as T, tabla_gandia_1575 as S
Z=Counter(s.rstrip('?') for _,ts in P.signos('transcripcion_v1_zuniga9.txt') for s in ts); G=Counter(s.rstrip('?') for _,ts in P.signos('transcripcion_v2_gandia.txt') for s in ts); N=Z+G
PROPIOS=set(S.PALABRAS)|set(S.SOLOS)|set(T.NUEVOS)
def celda(v): return ' '.join(f'`{s}`' for s in sorted((s for s in N if s not in PROPIOS and T.valor(s)==v),key=lambda s:(-N[s],s))[:2]) or '·'
def tabla(cons,cab):
    o=[cab,'|'+':---:|'*7]
    for c in cons:
        f=[celda(c+v) if not(c=='qu' and v=='u') else '·' for v in 'aeiou']+[celda(c)]
        if any(x!='·' for x in f): o.append(f'| **{c}** | '+' | '.join(f)+' |')
    return '\n'.join(o)
SIMPLE='b c ç ch d f g h j l ll m n ñ p qu r s ss t v x y z'.split(); DOBLE='bl br cl cr dr fl fr gl gr pl pr tr'.split()
EN={'agora':'now','alemania':'Germany','amigo':'friend','antes':'before','assi':'thus','avisa':'inform, advise (stem)','aunque':'although','cardenal':'cardinal','cavallero':'horseman, gentleman','como':'like, as','consejo':'council','cosa':'thing',
 'despues':'afterwards','dicho':'the said','dicha':'the said (f.)','duque':'duke','españa':'Spain','muy':'very','para':'for, to','paraque':'so that','paz':'peace','pero':'but','porque':'because','quando':'when','rey':'king','francese':'French','genova':'Genoa','gente':'people',
 'guerra':'war','hasta':'until','hermano':'brother','inglaterra':'England','manera':'manner','mente':'-ly','mucho':'much','parte':'part','reyna':'queen','reyno':'kingdom','secretario':'secretary','señor':'lord','servicio':'service','siempre':'always','sumagestad':'His Majesty','verdad':'truth','vuestraalteza':'Your Highness'}
VIS={'paraque':'para que','sumagestad':'su magestad','vuestraalteza':'vuestra alteza','alemania':'Alemania','españa':'España','genova':'Genova','inglaterra':'Inglaterra','avisa':'avisa-','mente':'-mente','francese':'francese(s)','cavallero':'cavallero(s)'}
def pal(s,lang):
    v=T.valor(s); w=VIS.get(v,v); w=f'*{w}*' if s in T.SENTIDO else w; n=re.sub(r'\[(\d+)\]','\\1',s)
    return (f'`{n}`' if not n[0].isdigit() or s[0]!='[' and not s.isdigit() else n)+f' {w}'+(f' ({EN[v]})' if lang=='en' else '')+(' (?)' if s in T.DUDOSO else '')
num=lambda s:int(re.search(r'\d+',s)[0])
RAYA=sorted((s for s in N if s[0]=='[' and '¿' not in T.valor(s) and s!='[10]'),key=lambda s:(num(s),s)); SIN=sorted((s for s in N if s.isdigit() and s in PROPIOS and len(T.valor(s))>1),key=num)
GRU=sorted((s for s in PROPIOS&set(N) if s[0]!='[' and not s.isdigit() and s not in S.SOLOS and s!='o*' and T.valor(s)),key=lambda s:T.valor(s))
for ser in (RAYA,SIN):   # el orden alfabético que se afirma en la página
    v=[P.unicodedata.normalize('NFD',T.valor(s)).replace('v','u') for s in ser if not s.endswith(']b')]; assert v==sorted(v),v
nt=sum(G.values()); sent=sum(G[s] for s in T.SENTIDO); no=sum(n for s,n in G.items() if '¿' in T.valor(s)); assert (nt,sent,no)==(510,12,1),(nt,sent,no)
def bloque(lang):
    e=lang=='es'; t=lambda a,b:a if e else b
    cab=lambda x:f"| {t('Valor','Value')} | a | e | i | o | u | {x} |"
    return f'''## {t("La clave y el sistema de cifrado","The key and the cipher system")}

{t("**Qué sistema es.** Una cifra **silábica regular con nulos y nomenclátor**, manual, de las que usaban los ministros de Felipe II. Casi todos los signos son una sílaba. *Nulos* son signos que no valen nada, puestos para despistar. El *nomenclátor* es la lista de palabras con signo propio.","**What system it is.** A **regular syllabic cipher with nulls and a nomenclator**, done by hand, of the kind used by Philip II's ministers. Almost every sign is a syllable. *Nulls* are signs that stand for nothing, put there to mislead. The *nomenclator* is the list of words with a sign of their own.")}

{t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta que Diego de Zúñiga escribió a don Juan el 9 de octubre de 1575 con su copia en claro de la época. No es la de la [carta de Zúñiga del 2 de octubre](https://github.com/coforfe/carta-paris-1575): allí la vocal se marca de otra manera.","**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter Diego de Zúñiga wrote to Don John on 9 October 1575 with its clear copy of the time. It is not the key of [Zúñiga's letter of 2 October](https://github.com/coforfe/carta-paris-1575), where the vowel is marked in another way.")}

![{t("Arriba, una línea en cifra de la carta de Zúñiga con el valor de cada signo debajo: quiso bolver a verse mas con su madre. Abajo, las mismas palabras en la copia de la época","Above, a line of cipher from Zúñiga's letter with the value of each sign below: quiso bolver a verse mas con su madre. Below, the same words in the copy of the time")}](docs/img/quiso_bolver.jpg)

*{t("Carta de Zúñiga del 9 de octubre, f. 603r, línea 7, y debajo la copia en claro de la época (f. 606r): «no quiso bolver a verse mas con su madre». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.","Zúñiga's letter of 9 October, f. 603r, line 7, and below it the clear copy of the time (f. 606r): “no quiso bolver a verse mas con su madre” (he would not see his mother again). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.")}*

**{t("1. La regla: el signo da la consonante y la marca da la vocal.","1. The rule: the sign gives the consonant and the mark gives the vowel.")}**

| {t("Marca","Mark")} | {t("Se escribe aquí","Written here as")} | {t("Añade","Adds")} | {t("Ejemplo","Example")} |
|:---:|:---:|:---:|:---:|
| {t("Cola en forma de b o de 6","Tail like a b or a 6")} | `b` | a | `pb` = ta |
| {t("Palito detrás","Small upright after")} | `-` | e | `p-` = te |
| {t("Cola larga, como una p o una e","Long tail, like a p or an e")} | `s` | i | `ps` = ti |
| {t("Cruz detrás","Cross after")} | `+` | o | `p+` = to |
| {t("Punto detrás","Dot after")} | `.` | u | `9.` = su |
| {t("Sin marca","No mark")} | | {t("nada","nothing")} | `p` = t |
| {t("Ángulo hacia abajo o tilde, encima","Downward angle or tilde above")} | `~` | r | `p~b` = tra |
| {t("Ángulo hacia arriba, encima","Upward angle above")} | `^` | l | `g^b` = pla |
| {t("Punto encima","Dot above")} | `*` | {t("dobla la letra","doubles the letter")} | `e*b` = lla, `f*b` = ña |
| {t("Rasgo inclinado encima","Slanting stroke above")} | `'` | {t("signo nulo","null sign")} | `f'` = {t("nada","nothing")} |

**{t("2. Consonante y vocal.","2. Consonant and vowel.")}** {t("Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido.","Only signs seen in the two letters are shown; “·” means it has not turned up.")}

{tabla(SIMPLE,cab(t("sola","alone")))}

**{t("3. Grupos con r y con l.","3. Groups with r and l.")}**

{tabla(DOBLE,cab(t("solo","alone")))}

**{t("4. Letras con signo propio.","4. Letters with a sign of their own.")}** `o` `A` = a · `3` `12` = e · `s` = i · `14` = o · `7` = *o* · `q` = u · `R` = u · `v` = y.

**{t("5. Palabras con signo propio.","5. Words with a sign of their own.")}** {t("Las numeradas van por orden alfabético dentro de cada serie, contando la u y la v como la misma letra. En cursiva, lo deducido solo por el sentido; lo demás lo da la copia de la época.","The numbered ones run in Spanish alphabetical order within each series, u and v counting as the same letter. In italics, what is deduced from the sense alone; the rest is given by the copy of the time.")}

| {t("Serie","Series")} | {t("Signo y palabra","Sign and word")} |
|:---:|:---|
| {t("Número con raya encima","Number with a bar above")} | {' · '.join(pal(s,lang) for s in RAYA)} |
| {t("Número sin raya","Bare number")} | {' · '.join(pal(s,lang) for s in SIN)} |
| {t("Letras","Letters")} | {' · '.join(pal(s,lang) for s in GRU)} |

{t(f"**Cuánta seguridad hay.** De los {nt} signos de la carta de Gandía, {nt-sent-no} (97,5 %) tienen un valor que ya estaba en la clave cerrada antes de leerla; {sent} (los diez `7` y los dos `lis`) se deducen del sentido, y 1 está cortado y no se lee. Eso mide la clave, no los errores al mirar cada signo.",f"**How certain it is.** Of the {nt} signs in Gandía's letter, {nt-sent-no} (97.5%) have a value that was already in the key closed before reading it; {sent} (the ten `7` and the two `lis`) are deduced from the sense, and 1 is cut off and unread. That measures the key, not the mistakes made when looking at each sign.")}
'''
def parrafos(f,a):
    t=(R/f).read_text(encoding='utf8').split(a+'\n')[1].split('\n## ')[0]
    return [re.sub(r' \(([a-f])\)','',' '.join(x.split())) for x in t.split('\n\n') if x.strip() and not x.strip().startswith('- ')]
def texto(lang):
    a,b=parrafos('lectura_carta_gandia_1575.md','## Texto'),parrafos('lectura_carta_gandia_1575.en.md','## Text'); assert len(a)==len(b),(len(a),len(b))
    return '| '+('Español | Inglés' if lang=='es' else 'Spanish | English')+' |\n|:---|:---|\n'+'\n'.join(f'| {x} | {y} |' for x,y in zip(a,b))
if __name__=='__main__':
    for lang,f in (('es','README.es.md'),('en','README.md')):
        p=R/f; t=p.read_text(encoding='utf8')
        for m,c in (('clave',bloque(lang)),('texto',texto(lang)+'\n')):
            a,b=f'<!-- {m} -->',f'<!-- /{m} -->'; assert t.count(a)==t.count(b)==1; t=t[:t.index(a)+len(a)]+'\n'+c+'\n'+t[t.index(b):]
        p.write_text(t,encoding='utf8'); print(f,'clave y texto escritos')
