import re
s=open('/home/claude/mse/run/mk206.py').read()
C='''C=[
('W','Human World','1W','Enchant World','rare','If a creature would be put into the graveyard from play, exile it instead and its controller gains 1 life.\\nWhen Human World leaves play, each player puts two Skeleton tokens into play. Treat these tokens as 1/1 black creatures.',''),
('G','Earth World','2G','Enchant World','rare','Whenever a creature with power 4 or greater attacks, Earth World deals 1 damage to each other creature without flying.\\nWhen Earth World leaves play, bury target artifact.',''),
('R','Fire World','2R','Enchant World','rare','At the end of each player\\'s turn, if that player did not attack with a creature that turn, Fire World deals 2 damage to him or her.\\nWhen Fire World leaves play, it deals 3 damage to target creature.',''),
('U','Water World','2U','Enchant World','rare','Unless its controller pays {1}, a creature without flying cannot attack.\\nWhen Water World leaves play, return up to two target creatures to their owners\\' hands.',''),
('U','Illusion World','3U','Enchant World','rare','Whenever a creature becomes the target of a spell or ability, return that creature to its owner\\'s hand.\\nWhen Illusion World leaves play, choose target creature. Put a token into play and treat it as an exact copy of that creature.',''),
('G','Beast World','3G','Enchant World','rare','Whenever a creature attacks, it gets +1/+1 until end of turn for each other attacking creature that shares a creature type with it.\\nWhen Beast World leaves play, look at the top five cards of your library. You may put a creature card from among them into your hand. Put the rest on the bottom of your library in any order.',''),
('B','Death World','4B','Enchant World','rare','During each player\\'s upkeep, that player chooses one: sacrifice a creature, or lose 2 life.\\nWhen Death World leaves play, put target creature card from any graveyard into play under your control.',''),
('A','The Void','5','Enchant World','mythic rare','If a card would be put into a graveyard, exile it instead.\\nWhenever a Wastes is tapped for mana, it produces one additional colorless mana.',''),
('M','Ruus Hardy','RWB','Summon Human Legend','mythic rare','Whenever a creature damaged by Ruus Hardy this turn is put into the graveyard, put a +1/+1 counter on Ruus Hardy.\\n{T}: Remove a Worn counter from target artifact.','2/2'),
('A','Shadow Tiger','3','Artifact','uncommon','{T}: Target creature gets +4/+0 until end of turn. Put a Worn counter on Shadow Tiger. Use this ability only if there are fewer than three Worn counters on Shadow Tiger.',''),
('A','Smithy Shop','2','Artifact','common','{T}, Pay 2 life: Remove a Worn counter from target artifact.',''),
('A',"Dorado's Ashes",'1','Artifact','common','{T}, Sacrifice Dorado\\'s Ashes: Remove all Worn counters from artifacts you control. Draw a card.',''),
('G','Acid Slime','1G','Summon Slime','common','Whenever Acid Slime blocks or becomes blocked, put a Worn counter on target artifact an opponent controls. If there are three or more Worn counters on that artifact, bury it.','2/1'),
('B','Fall of Eclipse','2B','Ancient Sorcery','common','Target basic land permanently becomes Wastes. That land\\'s controller loses 2 life.\\nDraw a card.',''),
('B','Suicidal Possession','BB','Ancient Instant','uncommon','As an additional cost to play Suicidal Possession, choose a basic land you control other than Wastes. That land permanently becomes Wastes.\\nBury target creature.',''),
('M','King Edward','2WB','Summon Skeleton King Legend','rare','When King Edward comes into play, put a Pulsating Heart token into play. Treat this token as a 0/2 black creature that cannot block.\\nAs long as you control Pulsating Heart, King Edward cannot be destroyed.','4/4'),
('A','Void Headstone','2','Ancient Artifact','uncommon','{3}, {T}, Sacrifice Void Headstone: Search your library for an Enchant World card and put it into play. Reshuffle your library afterwards.',''),
('A','The One-Eyed Crown','5','Legendary Ancient Artifact','mythic rare','The One-Eyed Crown comes into play tapped.\\n{3}, {T}, Two basic lands you control other than Wastes permanently become Wastes: Search your library for a card other than a land and put that card into your hand. Reshuffle your library afterwards.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg18.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
