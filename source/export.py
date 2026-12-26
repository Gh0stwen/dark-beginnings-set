import re,os,json,uuid,collections
from dump import A
s=open('/home/claude/mse/run/export.py').read()
from PIL import Image,ImageDraw
from xml.sax.saxutils import escape
P='/home/claude/mse/run/dbgall/'; REPO='/home/claude/dark-beginnings-set'; os.makedirs(REPO+'/cards',exist_ok=True); os.makedirs(REPO+'/cockatrice',exist_ok=True)
for f in os.listdir(REPO+'/cards'): os.remove(REPO+'/cards/'+f)
fn=lambda n:n.replace("'",'').replace(',','')
slug=lambda n:re.sub(r'[^a-z0-9]+','-',n.lower().replace("'",'')).strip('-')
URL='https://raw.githubusercontent.com/Gh0stwen/dark-beginnings-set/main/cards/%s.jpg?v=1'
def pic(n,out):
    im=Image.open(P+n+'.png').convert('RGB')
    for c in((0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)): ImageDraw.floodfill(im,c,(0,0,0),thresh=90)
    im.save(f'{REPO}/cards/{out}.jpg',quality=93,subsampling=0)
O=lambda s:''.join(q for q in 'WUBRG' if q in s)
def mt(t): return 'Enchantment' if t.startswith('Enchant') else 'Creature' if 'Summon' in t or 'Creature' in t else 'Instant' if 'Interrupt' in t else next(q for q in('Land','Artifact','Enchantment','Instant','Sorcery') if q in t)
row={'Land':0,'Creature':2,'Instant':3,'Sorcery':3,'Artifact':1,'Enchantment':1}
U=lambda n:uuid.uuid5(uuid.NAMESPACE_URL,'DBG'+n)
x=['<?xml version="1.0" encoding="UTF-8"?>','<cockatrice_carddatabase version="4">',"<sets><set><name>DBG</name><longname>Dark Beginnings</longname><settype>Custom</settype><releasedate>2015-12-26</releasedate></set></sets>",'<cards>']
def add(n,cost,t,ra,tx,pt,sets,col=None,extra=''):
    col=O(cost) if col is None else col; ident=O(col+''.join(re.findall(r'\{([WUBRG])\}',tx))); q=re.findall(r'\d+|[WUBRG]',cost); m=mt(t)
    p=f'<layout>normal</layout><side>front</side><type>{t}</type><maintype>{m}</maintype>'+(f'<manacost>{cost}</manacost>' if cost else '')+f'<cmc>{sum(int(a) if a.isdigit() else 1 for a in q)}</cmc>'+(f'<colors>{col}</colors>' if col else '')+(f'<coloridentity>{ident}</coloridentity>' if ident else '')+(f'<pt>{pt}</pt>' if pt else '')
    S=''.join(f'<set rarity="{ra.split()[0]}" uuid="{U(sl)}" num="{num}" picurl="{URL%sl}">DBG</set>' for num,sl in sets)
    x.append(f'<card><name>{escape(n)}</name><text>{escape(tx)}</text><prop>{p}</prop>{S}{extra}<tablerow>{row[m]}</tablerow></card>')
cards=sorted(A.values(),key=lambda c:('WUBRGMAL'.index('L' if 'Land' in c[3] else c[0]),c[1]))
for i,(k,n,c,t,r,tx,pt) in enumerate(cards,1): pic(fn(n),slug(n)); add(n,c,t,r,tx,pt,[(i,slug(n))])
for w in('1','2'): pic('Wastes'+w,'wastes-'+w)
add('Wastes','','Basic Land','common','{T}: Add one colorless mana to your mana pool.','',[(101,'wastes-1'),(102,'wastes-2')])
T=[('Skeleton','Skeleton (DBG)','B','','1/1',[('Human World',2)]),('Pulsating Heart','Pulsating Heart','B','Pulsating Heart cannot block.\nKing Edward cannot be destroyed as long as you control Pulsating Heart.','0/2',[('King Edward',0)]),('Armored Jinn','Armored Jinn','R','Counts as a Jinn','1/1',[('Jinn Lord',2)])]
for i,(f,n,col,tx,pt,by) in enumerate(T,1):
    pic(f,'token-'+slug(f)); add(n,'','Token Creature','common',tx,pt,[(f'T{i}','token-'+slug(f))],col,''.join('<reverse-related'+(f' count="{q}"' if q else '')+f'>{escape(b)}</reverse-related>' for b,q in by)+'<token>1</token>')
x+=['</cards>','</cockatrice_carddatabase>']; out='\n'.join(x)
for p in('/mnt/user-data/outputs/05.DarkBeginnings.xml',REPO+'/cockatrice/05.DarkBeginnings.xml'): open(p,'w',encoding='utf8').write(out)
print(len(cards),collections.Counter(c[4] for c in cards),len(os.listdir(REPO+'/cards')))
d=open('/home/claude/src/draftkfs.py').read()
for a,b in [('04.KingsField','05.DarkBeginnings'),('KingsField-Draftmancer','DarkBeginnings-Draftmancer'),("\"King's Field\"",'"Dark Beginnings"'),("set='kfs'","set='dbg'"),("' (KFS)'","' (DBG)'"),('len(cards)==207 and len(tok)==8','len(cards)==100 and len(tok)==3'),("cards=[x for x in c if x.find('token') is None]","cards=[x for x in c if x.find('token') is None and x.findtext('name')!='Wastes']"),("if w[0]=='Enchant': return","if t=='Enchant World': return 'World Enchantment',[]\n    if w[0]=='Enchant': return")]:
    assert a in d,a; d=d.replace(a,b)
open('/home/claude/src/draftdbg.py','w').write(d)
