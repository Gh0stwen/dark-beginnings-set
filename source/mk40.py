import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('M','Monk of Zepter','3WB','Summon Ancient Cleric','rare','When Monk of Zepter comes into play, a basic land you control other than Wastes permanently becomes Wastes. If a land does so, search your library for an Ancient card and a creature card, reveal them to all players, and put them into your hand. Reshuffle your library afterwards.','2/2'),
('W','Earth Knight','2W','Summon Knight','common','First strike\nIf damage would be dealt to a Legend you control, you may have that damage dealt to Earth Knight instead.','2/4'),
('W','Armored Warrior','4W','Summon Giant Knight','common','Any damage dealt to Armored Warrior is reduced by 1.\nArmored Warrior cannot be exiled or returned to a player\'s hand, and only you can control it.','4/4'),
('U','Gorthaur','2U','Summon Demon Legend','rare','As long as you control no other creatures, Gorthaur cannot be blocked or be the target of spells or abilities your opponents control.\n{1}{U}, {T}: Tap target artifact. It does not untap during its controller\'s next untap phase.','2/3'),
('U','Panak','3U','Summon Demon Wizard Legend','uncommon','You may play Panak any time you could play an instant.\nWhen Panak comes into play, your opponents cannot play instants, interrupts, or sorceries until end of turn.','1/3'),
('U','Water Knight','2U','Summon Knight','common','You may play Water Knight any time you could play an instant.\nWhen Water Knight comes into play, target creature deals no combat damage this turn.\n{1}{U}: Return Water Knight to owner\'s hand.','2/2'),
('B','Willowess','2BB','Summon Demon Legend','rare','Willowess cannot attack.\n{1}{B}, {T}: Target player chooses and discards a card. If that card is not a land, add {B}{B} to your mana pool. Use this ability only when you could play a sorcery.','0/4'),
('R','Dwarfling','1R','Summon Dwarf','common','Dwarfling cannot attack.\nWhen Dwarfling comes into play, look at the top four cards of your library. You may put a land or artifact card from among them into your hand. Put the rest on the bottom of your library in any order.','1/1'),
('R','Berzerker','2R','Summon Golem','common','Can attack the turn it comes into play.\nBerzerker attacks each turn if able.\nWhen Berzerker is put into the graveyard from play, it deals 1 damage to each creature without flying.','4/1'),
('R','Jinn Lord','3RR','Summon Jinn','rare','When Jinn Lord comes into play, put two Armored Jinn tokens into play. Treat these tokens as 1/1 red creatures that count as Jinn.\n{R}, Sacrifice a Jinn: Jinn Lord deals 2 damage to target creature or player.','3/4'),
('R','Fire Jinn','1R','Summon Jinn','common','If a red source would deal damage to Fire Jinn, instead put that many +1/+1 counters on Fire Jinn.\n{R}, {T}: Fire Jinn deals 1 damage to target creature.','2/1'),
('G','Cursed Demon','2GG','Summon Demon Beast','uncommon','Whenever Cursed Demon damages a player, target basic land that player controls permanently becomes Wastes.\nWhen Cursed Demon is put into the graveyard from play, target Wastes permanently becomes a basic land type of your choice.','4/3'),
('A','Gorgoral','4','Summon Demon','uncommon','Gorgoral cannot attack.\nDuring your upkeep, if no creature has attacked you since your last upkeep, draw a card.','0/4'),
('A','Cune Shop','3','Artifact','uncommon','When Cune Shop comes into play, you may search your library for a card named Cune and put it into your hand. If you do, reshuffle your library afterwards.\n{2}, {T}, Sacrifice an artifact: Draw a card. If that artifact was a Cune, draw two cards instead.',''),
('A','Silent Sword','3','Artifact','uncommon','{T}: Target creature gets +3/+0 until end of turn. Whenever it deals damage this turn, you gain that much life. You cannot play spells this turn. Put a Worn counter on Silent Sword. Use this ability only if there are fewer than three Worn counters on Silent Sword.',''),
('A','Quilted Armor','1','Artifact','common','{T}: Prevent the next 2 damage that would be dealt to target creature this turn. Put a Worn counter on Quilted Armor. Use this ability only if there are fewer than two Worn counters on Quilted Armor.',''),
('A','Warrior Bow','3','Artifact','common','{1}, {T}: Warrior Bow deals 1 damage to target creature. If that creature has flying, Warrior Bow deals 3 damage to it instead. Put a Worn counter on Warrior Bow. Use this ability only if there are fewer than three Worn counters on Warrior Bow.',''),
('A','Caustic Ring','2','Artifact','common','{1}, {T}: Put a Worn counter on target artifact. If there are three or more Worn counters on it, bury it. Put a Worn counter on Caustic Ring. Use this ability only if there are fewer than three Worn counters on Caustic Ring.',''),
('A','Mystic Great Helm','2','Artifact','uncommon','{T}: Target creature cannot be the target of spells or abilities this turn. Put a Worn counter on Mystic Great Helm. Use this ability only if there are fewer than three Worn counters on Mystic Great Helm.',''),
('L','Impure Pool','','Land','common','{T}: Add one colorless mana to your mana pool.\n{T}, Put a Worn counter on an artifact you control: Add one mana of any color to your mana pool. If there are three or more Worn counters on that artifact, bury it.',''),
('A','Pitcher of Nadya','2','Artifact','common','{2}, {T}: Target Wastes permanently becomes a basic land type of your choice.\n{T}, Sacrifice Pitcher of Nadya: Draw a card.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg40.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
