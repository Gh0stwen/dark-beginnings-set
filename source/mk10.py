import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('B','Dybbuk','2B','Summon Demon Rogue Legend','uncommon','When Dybbuk comes into play, exile another target creature until Dybbuk leaves play.\n{1}{B}: Return Dybbuk to owner\'s hand.\nWhen Dybbuk is put into the graveyard from play, target opponent draws a card.','2/1'),
('L','The Shadow Tower','','Legendary Ancient Land','mythic rare','{T}: Add one colorless mana to your mana pool.\n{5}, {T}: Exile target nonland permanent with total casting cost no greater than the number of Wastes you control.',''),
('A','Belial','6','Summon Ancient Demon Legend','mythic rare','When Belial comes into play, a basic land each player controls other than Wastes permanently becomes Wastes. (Each player chooses his or her own.)\nBelial gets +1/+0 for each Wastes in play.\nWhenever Belial is damaged, you may search your library for a Demon card. Reveal that card to all players and put it into your hand. Reshuffle your library afterwards.','2/6'),
('R','Abraxus','3R','Summon Ancient Beast Legend','rare','Abraxus cannot attack.\nAs long as you control three or more mountains, Abraxus cannot be destroyed.\nDuring your upkeep, sacrifice a mountain. If you do, Abraxus deals 3 damage to target creature.','4/6'),
('M','Ebony Knight','2RW','Summon Demon Knight Legend','rare','Can attack the turn it comes into play.\nWhenever Ebony Knight attacks, choose target creature defending player controls. Untap that creature. It blocks Ebony Knight if able, and no other creature can block Ebony Knight this turn.','4/3'),
('M','Master Death','2BG','Summon Ancient Demon Legend','rare','Destroy any creature damaged by Master Death.\nAt the end of each player\'s turn, if that player did not attack with a creature that turn, put a +1/+1 counter on Master Death.','3/3'),
('M','Lord Disguise','2UB','Summon Demon Legend','rare','During your upkeep, you may choose target creature. If you do, Lord Disguise becomes an exact copy of that creature, except that it keeps this ability.','3/3'),
('M','Auriel, Sealed','GU','Summon Doll Legend','rare','Auriel, Sealed cannot attack.\n{2}, Sacrifice Auriel, Sealed: Distribute a number of +1/+1 counters equal to the toughness of Auriel, Sealed among any number of target creatures you control.','0/4'),
('M','Auriel, Unsealed','3BR','Summon Demon Legend','rare','{T}: Auriel, Unsealed deals 2 damage to target creature or player.\nWhenever Auriel, Unsealed destroys a creature this way, put a +1/+1 counter on target creature you control.','4/4'),
('G','Fat Mole','2G','Summon Beast','common','During your upkeep, look at the top card of your library. You may put that card on the bottom of your library.','2/3'),
('A','Fiery Bastard Sword','4','Artifact','uncommon','{T}: Target creature gets +2/+0 until end of turn. Fiery Bastard Sword deals 2 damage to another target creature or player. Put a Worn counter on Fiery Bastard Sword. Use this ability only if there are fewer than three Worn counters on Fiery Bastard Sword.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg10.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
