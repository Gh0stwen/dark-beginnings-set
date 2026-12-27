import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('W','Sealed Sword Stone','2W','Enchantment','common','When Sealed Sword Stone comes into play, exile another target artifact or enchantment until Sealed Sword Stone leaves play.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg51.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
