"""Genera ricette.json e le foto mancanti in i/ da ricette.txt e foto.json. Uso: python3 strumenti/costruisci.py"""
import io,json,os,re,urllib.request
Q=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(Q,'..'))
FOTO=json.load(open('strumenti/foto.json'))
os.makedirs('i',exist_ok=True);out=[];seen={};used={}
for l in open('strumenti/ricette.txt'):
    l=l.rstrip('\n')
    if not l:continue
    f=l.split('|');f+=['']*(11-len(f));assert len(f)==11,(f[0],len(f))
    slug,t,cat,fasi,prep,por,ph,ing,st,ex,tg=f
    off=slug[0]=='*';slug=slug.strip('*');assert slug not in seen,slug;seen[slug]=1
    F=[]
    for p in fasi.split('+'):
        m=re.fullmatch(r'([AXRBHD])(\d*)/(\d+)((?:~\d+)*)',p);assert m,p
        T=240 if m[1]=='X' else int(m[2]);assert m[1]=='X' or T<=210
        F.append([m[1],T,int(m[3]),[int(x) for x in m[4].split('~')[1:]]]);assert all(x<F[-1][2] for x in F[-1][3])
    pr=[int(x) for x in (prep+'+0').split('+')[:2]]
    n,_,u=por.partition(' ')
    m=re.match(r'°(\d+) ?(.*)',ex);core,tip=(int(m[1]),m[2]) if m else (0,ex)
    a=FOTO[ph];id=a['id'];assert id not in used,(slug,used.get(id));used[id]=slug
    jpg=f'i/{len(out)+1}.jpg'
    if not os.path.exists(jpg):
        from PIL import Image,ImageOps
        raw=urllib.request.urlopen(f"https://open-images-dataset.s3.amazonaws.com/{a['split']}/{id}.jpg",timeout=30).read()
        im=ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB')
        ImageOps.fit(im,(800,600),Image.LANCZOS).save(jpg,quality=72,optimize=True)
    LG=set('asparagi cavolfiore broccoli cavoletti carote fagiolini zucca peperoni barbabietole melanzane-grigliate pomodori-arrosto funghi petto-pollo spiedini merluzzo-limone branzino gamberi-aglio cavolo-nero pomodori-secchi'.split())
    RG={'olive-ascolane':'Marche','arancini':'Sicilia','cotoletta':'Lombardia','parmigiana':'Campania','gnocchi-sorrentina':'Campania','lasagne':'Emilia-Romagna','focaccia':'Liguria','focaccia-pomodorini':'Puglia','panzerotti':'Puglia','torta-caprese':'Campania','pizza':'Campania','cozze-gratinate':'Puglia','strudel':'Trentino-Alto Adige'}
    li=int(tg=='L' or slug in LG);rg=tg[2:] if tg[:2]=='R:' else RG.get(slug,'')
    out.append(dict(g=len(out)+1,li=li,rg=rg,id=slug,t=t,c=cat,f=F,p=pr,n=int(n),u=u or 'porzioni',i=ing.split(';'),s=st.split(';'),k=core,tip=tip,o=int(off),a=a['author'],l=a['land'],lic=a['lic']))
print(len(out),sum(r['o'] for r in out),{r['lic'] for r in out});from collections import Counter;print(Counter(r['c'] for r in out))
for r in out:
    t=re.sub(r'uova una alla volta|pochi alla volta','',' '.join(r['s']+[r['tip']]))
    b=bool(re.search(r'in due volte|più riprese|due o tre volte|alla volta',t))
    c=sum(f[2] for f in r['f']);r['b']=int(b)
    r['m']=c+sum(r['p'])
    r['ve']=int(r['m']+(c if b else 0)<=25)
    r['fa']=int(r['p'][0]<=10 and r['p'][1]<=30 and len(r['s'])<=5 and len(r['i'])<=10)
open('ricette.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in out)+'\n]')
print('veloci',sum(r['ve'] for r in out),'facili',sum(r['fa'] for r in out),'entrambi',sum(r['ve']&r['fa'] for r in out),'elaborate',sum(not r['ve'] and not r['fa'] for r in out))
print('light',sum(r['li'] for r in out),'reg',sum(bool(r['rg']) for r in out),len({r['rg'] for r in out if r['rg']}))
