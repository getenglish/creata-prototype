# Медали Зала Славы для прототипа: берёт готовые SVG из «Зал славы/Медали/Финал SVG» и делает части монеты.
# <ранг><ур>.svg - медаль как есть, f - лицо без тени и свечения, e - ребро (силуэт), b - оборот: та же кромка, гладкое поле и рельефный знак Креаты
# у I уровня ещё пустая заготовка для анимации: p - лицевая сторона без лица, q - оборот без знака
import os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(R),'Зал славы/Медали/Финал SVG')
OUT=os.path.join(R,'dist/img/med')
K={'Бронза':('bronze','#8A3300','#B34700'),'Серебро':('silver','#4E596A','#76839A'),'Золото':('gold','#8A5E00','#B47C00'),
   'Платина':('platinum','#0B5B59','#137E7B'),'Алмаз':('diamond','#6F2A78','#8F3E98'),'Титан':('titan','#3B1A78','#5530A8')}
D3={'Алмаз':'#8E0F33'}
SH=r'<(?:circle|rect|path|polygon)\b[^>]*?/>'
HEAD='<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 200 200">'
def paint(s,c):
    s=re.sub(r' (fill|stroke)="[^"]*"','',s)
    return s.replace('/>',f' fill="{c}" stroke="{c}"/>')
def mix(c,t,k):
    a=[int(c[i:i+2],16) for i in (1,3,5)]; b=[int(t[i:i+2],16) for i in (1,3,5)]
    return '#%02X%02X%02X'%tuple(round(x+(y-x)*k) for x,y in zip(a,b))
BR='M8 32V18a10 10 0 0 1 10-10h14M108 8h14a10 10 0 0 1 10 10v14M132 72v14a10 10 0 0 1-10 10h-14M32 96H18A10 10 0 0 1 8 86V72'
FC='M313.8 195.1c0 7.6-4.5 13.7-10 13.7s-10-6.1-10-13.7 4.5-13.7 10-13.7 10 6.1 10 13.7ZM240.1 195.1c0 7.6 4.5 13.7 10 13.7s10-6.1 10-13.7-4.5-13.7-10-13.7-10 6.1-10 13.7ZM287.1 203.7c0 2.5-4.5 7.4-10.1 7.4s-10.1-4.9-10.1-7.4 4.5-2.2 10.1-2.2 10.1-.3 10.1 2.2Z'
CY={'gold':94,'diamond':90}
def relief(en,base,inner,l):
    """чеканный знак: тень снизу, свет сверху, сам знак чуть светлее поля"""
    k=(.54 if l<3 else .45)*(.92 if en in('titan','diamond') else 1); cy=CY.get(en,100)
    one=lambda dy,c:f'<g transform="translate({100-70*k:.2f} {cy-52*k+dy:.2f}) scale({k})"><path d="{BR}" fill="none" stroke="{c}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><path transform="translate(70 53) scale(.92) translate(-278.09 -197.11)" d="{FC}" fill="{c}"/></g>'
    band=f'<defs><clipPath id="bk{en}">{re.sub(r" (fill|stroke)=.[^ ]*?.(?= |/)","",inner)}</clipPath></defs><g clip-path="url(#bk{en})"><path d="M20 130 L130 20 L160 20 L20 160Z M20 176 L176 20 L186 20 L20 186Z" fill="#fff" opacity=".1"/></g>'
    return band+one(1.7,mix(base,'#000000',.45))+one(-1.3,mix(base,'#FFFFFF',.55))+one(0,mix(base,'#FFFFFF',.2))
os.makedirs(OUT,exist_ok=True)
for ru,(en,dark,mid) in K.items():
    for l in (1,2,3):
        s=open(os.path.join(SRC,f'{ru} x{l}.svg'),encoding='utf-8').read()
        open(os.path.join(OUT,f'{en}{l}.svg'),'w',encoding='utf-8').write(s)
        defs=re.search(r'<defs>.*?</defs>',s,re.S).group(0)
        clip=re.search(r'<clipPath[^>]*>(.*?)</clipPath>',defs,re.S).group(1)
        sh=re.search(r'<g opacity="\.(?:35|4)" transform="translate\(0 [67]\)">.*?</g>',s,re.S)
        body=s[sh.end():]
        shapes=[]; p=0
        while True:
            m=re.match(r'\s*('+SH+')',body[p:],re.S)
            if not m: break
            shapes.append(m.group(1)); p+=m.end()
        assert len(shapes)>=2,(ru,l,len(shapes))
        w=lambda n,x:open(os.path.join(OUT,n),'w',encoding='utf-8').write(x)
        w(f'{en}{l}f.svg',HEAD+defs+body)
        edge=re.search(r'fill="(#[0-9A-Fa-f]+)"',shapes[0]).group(1)
        w(f'{en}{l}e.svg',HEAD+paint(shapes[0],dark if l!=2 else edge)+'</svg>')
        inner=clip if l==3 else shapes[-1]
        base=D3.get(ru,mid) if l>1 else mid
        rim=shapes if l==3 else shapes[:-1]
        w(f'{en}{l}b.svg',HEAD+''.join(rim)+paint(inner,base)+relief(en,base,inner,l)+'</svg>')
        if l==1:
            k=body.rindex('<g transform="translate(')
            w(f'{en}1p.svg',HEAD+defs+body[:k]+'</svg>')
            w(f'{en}1q.svg',HEAD+''.join(rim)+paint(inner,base)+'</svg>')
print(len(os.listdir(OUT)),'файлов')
