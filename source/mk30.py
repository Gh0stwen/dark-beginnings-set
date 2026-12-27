import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('W','Clay Servant','3W','Summon Ancient Giant','uncommon','Clay Servant cannot attack.\nClay Servant can block any number of creatures.\nWhenever Clay Servant blocks a creature, Clay Servant deals 2 damage to that creature.','0/6'),
('U','Maristella','2U','Summon Ancient Spirit','uncommon','Flying\nWhenever Maristella damages a player, creatures that player controls do not untap during his or her next untap phase.','1/3'),
('U','Apocrypha','2UU','Summon Ancient Demon','uncommon','{2}, {T}: Choose target instant, interrupt, or sorcery card in any graveyard. You may play that card this turn as though it were in your hand, using mana of any color to pay its cost. If that card would be put into a graveyard this turn, exile it instead.','1/4'),
('B','Casket','2B','Summon Zombie','uncommon','Phasing (This phases in or out before you untap during each of your untap phases. While it\'s phased out, it\'s treated as though it doesn\'t exist.)\nCasket cannot attack.\nDuring each opponent\'s upkeep, that player loses 2 life and you gain 2 life.','0/5'),
('B','Parasite','3B','Summon Plant','common','Whenever a creature is put into your graveyard from play, you may pay {B}. If you do, put Parasite from your hand into play.','4/2'),
('B','Demon Bat','2B','Summon Demon','common','Flying\n{B}, {T}: Target creature without flying gets -1/-1 until end of turn.','1/2'),
('R','Cerberus','3RR','Summon Hound Beast','uncommon','Whenever Cerberus attacks, it deals 1 damage to each of up to three target creatures. Those creatures cannot block this turn.','4/4'),
('R','Iron Crusher','4R','Summon Golem','common','{1}{R}: Iron Crusher deals 2 damage to target creature or player and permanently gets -2/-0. Use this ability only if Iron Crusher\'s power is 2 or greater.','4/4'),
('G','Night Howler','2G','Summon Beast','common','Night Howler gets +1/+1 as long as you control another Beast.\nWhenever Night Howler damages a player, that player loses 2 life during his or her next upkeep.','2/2'),
('G','Tree Ogre','3G','Summon Ancient Treefolk','uncommon','Whenever a creature comes into play under an opponent\'s control, Tree Ogre deals 1 damage to that creature.','3/4'),
('G','Hobble Worm','2GG','Summon Worm','uncommon','All creatures lose flying.\nCreatures with power greater than Hobble Worm\'s power cannot attack.','3/5'),
('G','Crying Root','1G','Summon Ancient Plant','common','Crying Root cannot attack.\nWhenever Crying Root is dealt combat damage, tap all other creatures. Those creatures do not untap during their controllers\' next untap phase.','0/4'),
('M','Oxelus','1RG','Summon Demon Serpent','uncommon','Oxelus cannot be blocked except by two or more creatures.\nIf Oxelus attacks and is not blocked, you may have it deal 3 damage to target creature. If you do, Oxelus deals no combat damage this turn.','3/2'),
('A','Ring Demon','3','Artifact','uncommon','When a creature attacks you, or when Ring Demon becomes the target of a spell or ability, Ring Demon permanently becomes a 4/4 artifact creature that counts as a Demon.',''),
('A','Pitcher of Nadya','2','Artifact','common','{2}, {T}: Target Wastes permanently becomes a basic land type of your choice.\n{T}, Sacrifice Pitcher of Nadya: Draw a card.',''),
('A','Cune','2','Artifact','common','{T}: Add one colorless mana to your mana pool.\n{2}, {T}: Draw a card. Target opponent gains control of Cune.',''),
('A','Spirit Book','5','Ancient Artifact','uncommon','{T}: Add two mana of any one color to your mana pool. Use this mana only to play instants, interrupts, and sorceries.',''),
('A','Divine Symbol','1','Artifact','common','{2}, {T}, Sacrifice Divine Symbol: Destroy target enchantment, or remove any number of counters from target artifact.',''),
('A','Soul Pod','1','Artifact','common','{T}, Sacrifice Soul Pod: Pay any amount of mana. For every two mana you pay, put a +1/+1 counter on a creature of your choice.',''),
('A','Sacred Feather','1','Artifact','common','{T}, Sacrifice Sacred Feather: Return target creature you control to its owner\'s hand. That creature card costs up to {2} less to play this turn.',''),
('B','Hallow Mage','3BB','Summon Ancient Demon Legend','rare','Flying\nAll instants, interrupts, and sorceries cost an additional {2} to play.','3/3'),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg30.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
