import re
s=open('/home/claude/mse/run/mk206.py').read()
C=r'''C=[
('W','Judgement','2W','Instant','common','Choose up to two target attacking or blocking creatures. Judgement deals 4 damage to each Skeleton or Demon chosen this way and 2 damage to each other creature chosen this way.',''),
('W','Storming Ray','2WW','Instant','uncommon','Storming Ray deals 2 damage to each attacking creature. You may also destroy target enchantment.',''),
('W','Buried Townsfolk','3W','Sorcery','common','Return up to two target creature cards from your graveyard to your hand. You gain 2 life for each card returned this way.',''),
('W','Sealed Sword Stone','2W','Enchantment','common','When Sealed Sword Stone comes into play, exile target artifact or enchantment until Sealed Sword Stone leaves play.',''),
('W','Master Knight','3W','Summon Knight','uncommon','When Master Knight is put into the graveyard from play, you may search your library for a Knight card, reveal that card to all players, and put it into your hand. If you do, reshuffle your library afterwards.','3/3'),
('W','Amon','2W','Summon Demon Cleric','uncommon','{2}, {T}: Put target artifact or enchantment card from your graveyard on top of your library.\nCards in your graveyard cannot be the target of spells or abilities your opponents control.','1/3'),
('U','Frozen Hornet','2U','Instant','common','Tap up to four target creatures. If you choose only one, it does not untap during its controller\'s next untap phase.',''),
('U','Sealed Magic','1UU','Interrupt','common','Counter target instant, interrupt, or sorcery spell. That spell\'s caster cannot play instants, interrupts, or sorceries for the rest of the turn.',''),
('U','Kabasaur','3U','Summon Beast','common','Kabasaur comes into play tapped.\nIf Kabasaur attacked during your last turn, it does not untap during your untap phase.','5/5'),
('U','Dark Spirits','3U','Summon Spirit','uncommon','Flying\n{1}, {T}: Choose one: target creature gets -2/-0 until end of turn; or tap target land; or target player loses 1 life.','1/4'),
('B','Quartet Slayer','2B','Instant','common','Target tapped creature gets -4/-4 until end of turn.',''),
('B','Queen Eyes','1B','Instant','common','Up to two target creatures each get -1/-1 until end of turn. Each player who controls one of those creatures loses 2 life during his or her next upkeep.',''),
('B','One Night of Ruin','3BB','Ancient Sorcery','rare','Bury all creatures. Then a basic land each player controls other than Wastes permanently becomes Wastes. (Each player chooses his or her own.)',''),
('R','Explosive','2R','Pyromancy Instant','common','Explosive deals 3 damage to target creature and 1 damage to each other creature controlled by the same player.',''),
('R','Caved-In Passage','1R','Sorcery','common','Up to two target creatures without flying cannot block this turn.\nDraw a card.',''),
('G','Corrosive Elements','2G','Instant','uncommon','Bury target artifact or enchantment. Put a Worn counter on each other artifact controlled by the same player.',''),
('G','Dual Poison','2G','Sorcery','common','Choose up to two target creatures. Dual Poison deals 1 damage to each of them now, and 2 damage to each of them during its controller\'s next upkeep.',''),
('L','King Edward\'s Realm','','Land','uncommon','{T}: Add one colorless mana to your mana pool.\n{T}: Add {W} or {B} to your mana pool. Use this mana only to play Skeletons and Knights or their abilities.',''),
('L','Worship Domain','','Land','uncommon','{T}: Add one colorless mana to your mana pool.\n{3}, {T}: Target Legend you control phases out. (It phases in during your next untap phase.)',''),
('A','Lingering Shadow of Evil','5','Summon Ancient Evil Legend','mythic rare','Lingering Shadow of Evil has power and toughness each equal to the number of Wastes in play.\nDuring your upkeep, sacrifice another permanent or bury Lingering Shadow of Evil.\n{T}: Target basic land permanently becomes Wastes.','*/*'),
('L','Gate of the Dead','','Ancient Land','uncommon','{T}: Add one colorless mana to your mana pool.\n{3}, {T}, Sacrifice Gate of the Dead: Search your library for an Enchant World card, reveal that card to all players, and put it into your hand. Reshuffle your library afterwards.',''),
]
'''
a,b=s.split('C=[\n',1); b=b.split('\n]\n',1)[1]
s=a+C+b
s=s.replace("King's Field","Dark Beginnings").replace('set code: KFS','set code: DBG').replace('kfs206.mse-set','dbg50.mse-set').replace('/home/claude/kfs/art/','/home/claude/dbg/art/')
exec(s)
