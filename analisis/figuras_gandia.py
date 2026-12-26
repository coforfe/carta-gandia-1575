"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras_gandia.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageDraw, ImageFont
R=pathlib.Path(sys.argv[1]); out=R/'docs/img'; out.mkdir(parents=True,exist_ok=True)
F=lambda t: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',t)
def pagina(n):
    d=pymupdf.open(R/f'datos/raw/bne_mss783_img{n}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('RGB')
def linea(n,caja,valores,k=2):
    c=pagina(n).crop(caja); c=c.resize((c.width*k,c.height*k),Image.LANCZOS); S=Image.new('RGB',(c.width,c.height+56),'white'); S.paste(c,(0,0)); d=ImageDraw.Draw(S)
    for x,v in valores: d.text((x*k,c.height+26),v,fill=(190,20,20),font=F(30),anchor='mm')
    return S
def junta(nombre,*fs):
    W=max(f.width for f in fs); S=Image.new('RGB',(W,sum(f.height for f in fs)+12*(len(fs)-1)),'white'); y=0
    for f in fs: S.paste(f,(0,y)); y+=f.height+12
    S.save(out/nombre,quality=88); print(nombre,S.size)
def ampl(n,caja,k=2): c=pagina(n).crop(caja); return c.resize((c.width*k,c.height*k),Image.LANCZOS)
junta('quiso_bolver.jpg',linea(521,(1860,1172,2900,1256),[(20,'qui'),(85,'so'),(150,'bo'),(215,'l'),(265,'ve'),(310,'r'),(380,'a'),(445,'ve'),(500,'r'),(545,'se'),(620,'ma'),(677,'s'),(728,'co'),(782,'n'),(825,'su'),(895,'ma'),(965,'dre')]),
      ampl(524,(2478,606,3190,684)),ampl(524,(1895,672,2160,736)))
junta('al_cardenal.jpg',linea(530,(1830,1242,3125,1332),[(35,'de'),(90,'a'),(150,'lli'),(238,'a'),(277,'l'),(337,'ca'),(420,'r'),(505,'de'),(585,'na'),(635,'l'),(710,'de'),(785,'no'),(845,'se'),(913,'ha'),(988,'he'),(1080,'cho'),(1170,'po'),(1235,'co')]))
a=pagina(530).crop((1650,60,3180,1780)); d=ImageDraw.Draw(a); d.rectangle((150,1104,1480,1350),outline=(200,20,20),width=4); a.save(out/'carta_gandia.jpg',quality=82); print(a.size)
