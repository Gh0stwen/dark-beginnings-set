s=open('/home/claude/mse/run/mktok.py').read(); a=s.index('C=['); b=s.index('\n',a); c=s.index('COL='); d=s.index('\n',c)
s=s[:a]+"C=[('L','Wastes','','Basic Land','basic land','{T}: Add one colorless mana to your mana pool.','')]\nCOL={'Wastes':'land'}"+s[d:]
exec(s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfstok.mse-set','dbgw1.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/').replace("n.replace(\"'\",'')+'.png'","n+'1.png'"))
