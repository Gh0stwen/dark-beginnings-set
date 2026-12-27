import re,json,xml.etree.ElementTree as E,collections as C
c=E.parse('/mnt/user-data/outputs/05.DarkBeginnings.xml').findall('.//card')
def types(t):
    "the picture keeps the 1995 type line; Draftmancer needs modern words to sort by"
    if ' — ' in t: b,u=t.split(' — ',1); return b,u.split()
    if t=='World Enchantment': return t,[]
    w=t.split(); leg='Legendary ' if w[-1]=='Legend' or 'Legendary' in w else ''
    if t=='Enchant World': return 'World Enchantment',[]
    if w[0]=='Enchant': return 'Enchantment',['Aura']
    if w[0]=='Summon': return leg+'Creature',[x for x in w[1:] if x!='Legend']
    if 'Token' in w: return 'Token Creature',[]
    if 'Artifact' in w and 'Creature' in w: return 'Artifact Creature',[x for x in w if x not in('Artifact','Creature')]
    base='Instant' if w[-1]=='Interrupt' else w[-1]
    return leg+base,[x for x in w[:-1] if x!='Legendary']+(['Interrupt'] if w[-1]=='Interrupt' else [])
def face(x,full=True):
    g=lambda k:x.findtext('prop/'+k) or ''
    t,sub=types(g('type')); mc=g('manacost')
    d={'name':x.findtext('name'),'mana_cost':''.join('{'+k+'}' for k in re.findall(r'\d+|[WUBRG]',mc)),'type':t}
    if sub:d['subtypes']=sub
    if x.findtext('text'):d['oracle_text']=x.findtext('text')
    if g('pt'):d['power'],d['toughness']=g('pt').split('/')
    d['image']=x.find('set').get('picurl')
    if full:d.update(colors=list(g('colors')),set='dbg',collector_number=x.find('set').get('num'),rarity=x.find('set').get('rarity'))
    return d
tok=[x for x in c if x.find('token') is not None]; cards=[x for x in c if x.find('token') is None and x.findtext('name')!='Wastes']
assert len(cards)==100 and len(tok)==3
mk=C.defaultdict(list)
for t in tok:
    f=face(t,False); f['name']=f['name'].replace(' (DBG)',''); f['mana_cost']=''
    for q in t.findall('reverse-related'):mk[q.text].append(f)
out=[];sh=C.defaultdict(list)
for x in cards:
    d=face(x)
    if d['name'] in mk:d['related_cards']=mk.pop(d['name'])
    out.append(d); sh[d['rarity'].title()].append(d['name'])
assert not mk,mk
b={'Common':10,'Uncommon':3}
S={'name':"Dark Beginnings",'boostersPerPlayer':3,'withReplacement':True,'layouts':{'Rare':{'weight':7,'slots':{**b,'Rare':1}},'Mythic':{'weight':1,'slots':{**b,'Mythic':1}}}}
L=['[Settings]',json.dumps(S,indent=1),'[CustomCards]',json.dumps(out,ensure_ascii=False,indent=1)]
for k in('Common','Uncommon','Rare','Mythic'):L+=[f'[{k}]']+[f'1 {n}' for n in sh[k]]
open('/mnt/user-data/outputs/DarkBeginnings-Draftmancer.txt','w',encoding='utf8').write('\n'.join(L)+'\n')
print(len(out),{k:len(v) for k,v in sh.items()},'related',[d['name'] for d in out if 'related_cards' in d])
print(C.Counter(d['type'] for d in out)); print([d['name'] for d in out if not d['mana_cost'] and 'Land' not in d['type']])
