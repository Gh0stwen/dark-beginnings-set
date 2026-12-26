import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('M','Apollos','2GW','Summon Demon Knight Legend','rare','Attacking does not cause Apollos to tap.\n{T}: Apollos deals 1 damage to each creature.','4/4'),
('U','Magi Magus','2UU','Summon Ancient Demon Legend','rare','{1}{U}: Magi Magus phases out. (It phases in during your next untap phase.)\nWhenever Magi Magus phases in, tap target creature an opponent controls. That creature does not untap during its controller\'s next untap phase.','3/3'),
('B','Hallow Mage','3BB','Summon Ancient Demon Legend','rare','Flying\nAll instants, interrupts, and sorceries cost an additional {2} to play.','3/3'),
('B','Balron','4BB','Summon Demon Knight Legend','rare','If Balron would be destroyed, instead remove all damage from it, and it permanently loses this ability, becomes a 4/3 creature, and gains first strike.','6/6'),
('M','Lord Fester','1UR','Summon Demon Legend','rare','{T}: Flip a coin; target opponent calls heads or tails while the coin is in the air. If the flip ends up in your favor, Lord Fester deals 3 damage to target creature or player. Otherwise, Lord Fester deals 3 damage to you.','2/3'),
('M','Nyet','2WU','Summon Ancient Demon Legend','rare','{2}, {T}: Each player draws a card. Then look at target opponent\'s hand and choose a card from it. That player puts that card on the bottom of his or her library.','1/4'),
('M','Akryal','1GU','Summon Guardian Legend','rare','{T}: Target Wastes permanently becomes a basic land type of your choice.\n{2}, {T}: Gain 3 life.','1/3'),
('R','Duhrin','2R','Summon Dwarf Legend','uncommon','When Duhrin comes into play, choose target creature. As long as you control Duhrin, that creature loses all abilities and cannot attack or block.','2/2'),
('G','Lizard Servant','1G','Summon Lizard','uncommon','At the end of your turn, if you did not attack with a creature that turn, you may sacrifice Lizard Servant. If you do, search your library for an artifact card with total casting cost no greater than 3 and put it into play. Reshuffle your library afterwards.','2/2'),
('A','Shadow Wolf','2','Artifact','uncommon','{T}: Target creature gets +2/+0 and cannot be blocked this turn. Put a Worn counter on Shadow Wolf. Use this ability only if there are fewer than three Worn counters on Shadow Wolf.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg20.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
