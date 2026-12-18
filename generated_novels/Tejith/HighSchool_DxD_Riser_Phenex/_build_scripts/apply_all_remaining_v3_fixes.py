import re
from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

BANNED_WORDS = [
    r"\btapestry\b", r"\btestament\b", r"\bpalpable\b", r"\bdance of\b",
    r"\bsymphony\b", r"\bshivers down\b", r"\bunbeknownst\b",
    r"\blittle did they know\b", r"\bhydraulic\b", r"\bkinetic\b",
    r"\bmicroscopic\b", r"\bmassive\b", r"\bcolossal\b",
    r"\bsuffocating\b", r"\bincandescent\b", r"\bconcussive\b"
]

def check_banned(text):
    found = []
    for b in BANNED_WORDS:
        if re.search(b, text, re.IGNORECASE):
            found.append(b)
    return found

def apply_edit(ch_num, old_str, new_str, label):
    p = chapters_dir / f"chapter_{ch_num:03d}.md"
    txt = p.read_text(encoding="utf-8")
    if old_str not in txt:
        print(f"FAILED to find target for Ch {ch_num} ({label})")
        return False
    txt = txt.replace(old_str, new_str, 1)
    
    # check banned
    banned = check_banned(txt)
    if banned:
        print(f"BANNED WORDS FOUND in Ch {ch_num} ({label}): {banned}")
        return False
    
    words = len(txt.split())
    if words < 1000:
        print(f"WORD COUNT LOW in Ch {ch_num} ({label}): {words} words")
        return False
        
    p.write_text(txt, encoding="utf-8")
    print(f"SUCCESS: Ch {ch_num} ({label}) - {words} words, 0 banned words")
    return True

# 1. Ch 10: Lady Phenex / Grayfia residual
old_10 = """And in the guest pavilion across the northern garden, a solitary silver-white flame flickered with chilling, absolute perfection.

*Lady Phenex.*

Riser narrowed his eyes, observing the distant silver light. Even in repose, the Strongest Queen's aura was immaculate, devoid of the slightest thermal leak or ragged edge. To an ordinary devil, she appeared simply as a beautiful silver-haired maid serving the Lucifer house. Through Ember-Sight, her presence was an iceberg floating upon a calm sea, carrying enough concentrated destructive potential to freeze an entire mountain range in seconds."""

new_10 = """And in the royal wing of the main keep, a warm, magnificent golden-crimson flame burned with radiant, noble serenity.

*Lady Phenex.*

Riser shifted his gaze toward that luminous presence. His golden-haired mother's aura was rich and expansive, carrying the gentle, protective warmth of ancestral hearthfire. Even in sleep, her demonic energy flowed like a calm river of molten sunlight, shielding the private quarters of the Phenex matriarch with generations of unyielding dignity."""

apply_edit(10, old_10, new_10, "Lady Phenex / mother scan")

# 2. Ch 48: Pawns -> Knights for Siris, name Xuelan & Isla, promotions
old_48_1 = """"A Knight... overpowering a Rook in a direct physical exchange?" Zeoticus muttered, his voice cracking with aristocratic disbelief. "That is impossible! The Evil Piece system assigns absolute defensive and offensive weight to the Rook! A Pawn cannot overpower a Rook without a Rook or Queen promotion!"

"That is what happens when you study theory instead of training, Zeoticus," Lord Phenex answered, not bothering to look up from his goblet. "My son did not leave his Pawns as decorative ornaments. He tempered their bodies in volcanic heat and armed them with meteoric steel. Your daughter gave her Rook a piece of chocolate and told her to do her best." """

new_48_1 = """"A Knight... overpowering a Rook in a direct physical exchange?" Zeoticus muttered, his voice cracking with aristocratic disbelief. "That is impossible! The Evil Piece system assigns absolute defensive and offensive weight to the Rook! A Knight cannot overpower a Rook without a Rook or Queen promotion!"

"That is what happens when you study theory instead of training, Zeoticus," Lord Phenex answered, not bothering to look up from his goblet. "My son did not leave his Knights as decorative ornaments. He tempered their bodies in volcanic heat and armed them with meteoric steel. Your daughter gave her Rook a piece of chocolate and told her to do her best." """

apply_edit(48, old_48_1, new_48_1, "Zeoticus & Lord Phenex dialogue")

old_48_2 = """From the sports field flank, two figures emerged from the shadows to reinforce her—the twin Rooks of House Phenex, clad in dark plate armor and holding broad heater shields, locking down the eastern perimeter with absolute military precision."""
new_48_2 = """From the sports field flank, two figures emerged from the shadows to reinforce her—the twin Rooks, Xuelan and Isla, clad in dark plate armor and holding broad heater shields, locking down the eastern perimeter with absolute military precision."""
apply_edit(48, old_48_2, new_48_2, "Twin Rooks name Xuelan and Isla")

old_48_3 = """"That wasn't luck," Sairorg Bael said, his voice breaking the stunned stillness of the royal tier. He leaned over the balustrade, his amber eyes burning with fierce warrior appreciation. "The Pawn used standard dwarven defensive leverage. She anchored her center of gravity four inches lower than the nekomata, absorbed the initial impulse through volcanic runic dissipation, and capitalized on the nekomata's airborne recovery lag. That was pure, disciplined martial technique." """
new_48_3 = """"That wasn't luck," Sairorg Bael said, his voice breaking the stunned stillness of the royal tier. He leaned over the balustrade, his amber eyes burning with fierce warrior appreciation. "The Knight used standard dwarven defensive leverage. She anchored her center of gravity four inches lower than the nekomata, absorbed the initial impulse through volcanic runic dissipation, and capitalized on the nekomata's airborne recovery lag. That was pure, disciplined martial technique." """
apply_edit(48, old_48_3, new_48_3, "Sairorg dialogue The Knight")

# 3. Ch 58: Dais ending bridge
old_58 = """Riser turned his back on the shredded vellum and the weeping Gremory heiress. Without a single glance backward, he walked down the steps of the dais toward the champion's tunnel, his black coat billowing behind him like the wings of a rising golden bird."""
new_58 = """Riser turned his back on the shredded vellum and the weeping Gremory heiress. Without a single glance backward, he turned back toward the obsidian tray upon the central dais, his black coat billowing behind him like the wings of a rising golden bird."""
apply_edit(58, old_58, new_58, "Turn back toward obsidian tray")

# 4. Ch 73: Five Crucible currents
old_73 = """He could trace the exact flow of the four Crucible currents: the golden thread of Flame Tempering circulating through his muscles, the blue-white cooling streams of Energy Absorption lining his veins, the crystalline silver mesh of Ash Extraction reinforcing his bones, and the radiant white-gold core of Conceptual Resonance pulsing behind his sternum."""
new_73 = """He could trace the exact flow of the five Crucible currents: the golden thread of Flame Tempering circulating through his muscles, the blue-white cooling streams of Energy Absorption lining his veins, the razor-sharp radiant conduits of Ember-Sight focusing behind his retinas, the crystalline silver mesh of Ash Extraction reinforcing his bones, and the radiant white-gold core of Conceptual Resonance pulsing behind his sternum."""
apply_edit(73, old_73, new_73, "Five Crucible currents")

# 5. Ch 75: Five spinning chambers
old_75 = """The giant's burning gaze locked onto Riser's chest, piercing through the ribcage into the four spinning chambers of the Nirvana Crucible."""
new_75 = """The giant's burning gaze locked onto Riser's chest, piercing through the ribcage into the five spinning chambers of the Nirvana Crucible."""
apply_edit(75, old_75, new_75, "Five spinning chambers")

# 6. Ch 85: Insert Ember-Sight
old_85 = """The five chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding caloric density; *Energy Absorption* anchored his internal pressure against the earth; *Ash Extraction* reinforced his skeletal lattice; and *Conceptual Resonance* tuned his aura to the primordial authority of the Sun King."""
new_85 = """The five chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding caloric density; *Energy Absorption* anchored his internal pressure against the earth; *Ember-Sight* mapped the energetic geometry; *Ash Extraction* reinforced his skeletal lattice; and *Conceptual Resonance* tuned his aura to the primordial authority of the Sun King."""
apply_edit(85, old_85, new_85, "Insert Ember-Sight in 5 chambers")

# 7. Ch 92: gymnasium -> auditorium
old_92 = """No matter what occurs in that gymnasium, you will be safe."""
new_92 = """No matter what occurs in that auditorium, you will be safe."""
apply_edit(92, old_92, new_92, "Gymnasium to auditorium")

# 8. Ch 106: Odin seals Fenrir wolves in amber stasis
old_106 = """The two wolves looked at Riser's golden-ringed eyes, whimpered softly, and dropped their towering horned heads flat against the marble floor in complete, unconditional submission."""
new_106 = """The two wolves looked at Riser's golden-ringed eyes, whimpered softly, and dropped their towering horned heads flat against the marble floor in complete, unconditional submission. From the eastern gallery, Lord Odin raised Gungnir, casting a crystalline lattice of Asgardian amber stasis over the prostrate beasts, sealing them safely for transport back to the pens of Valhalla."""
apply_edit(106, old_106, new_106, "Odin seals wolves in amber stasis")

# 9. Ch 114: Reframe high-class to stabilizing Satan-class meridians
old_114 = """Riser was standing squarely at the precipice between high-class mastery and the true threshold of the Ultimate-class. His regeneration was already legendary, but his output was constrained by the physical capacity of his devil channels."""
new_114 = """Riser was working to stabilize his Satan-class meridians against the severe recoil of channeling multiple high-tier authorities simultaneously. His regeneration was already legendary, but his output required flawless structural reinforcement to handle the immense conceptual pressure coursing through his devil channels."""
apply_edit(114, old_114, new_114, "Stabilize Satan-class meridians")

# 10. Ch 115: bone-axe of Asgardian -> glacial club of Niflheim
old_115 = """from parrying the heavy bone-axe of an Asgardian frost-golem."""
new_115 = """from parrying the heavy glacial club of a Niflheim frost-golem."""
apply_edit(115, old_115, new_115, "Glacial club of Niflheim frost-golem")

# 11. Ch 116: Frame Sona's ledger update as Serafall pushing finalized charter
old_116 = """"The funding for our joint academy in the Underworld was approved by the council this morning," Sona continued, pulling a thin leather ledger from her bag. "My sister pushed the proposal through the Ministry of Education without a single dissenting vote."""
new_116 = """"The final administrative registry for our joint academy was confirmed this morning," Sona continued, pulling a thin leather ledger from her bag. "My sister pushed our already-finalized charter through the Ministry of Education without a single dissenting vote."""
apply_edit(116, old_116, new_116, "Serafall pushed finalized charter")

# 12. Ch 118: four -> five slots, three weeks passed
old_118_1 = """vibrating with the four unlocked slots of his internal hearth."""
new_118_1 = """vibrating with the five unlocked slots of his internal hearth."""
apply_edit(118, old_118_1, new_118_1, "Five unlocked slots")

old_118_2 = """the four slots of the Nirvana Crucible burned with an insatiable hunger."""
new_118_2 = """the five slots of the Nirvana Crucible burned with an insatiable hunger."""
apply_edit(118, old_118_2, new_118_2, "Five slots of Crucible burned")

old_118_3 = """Ravel flipped open the folio, her expression turning serious. "Our intelligence network in Eastern Europe just went silent."""
new_118_3 = """Three weeks of intensive joint drills with both the Phenex and Gremory peerages had passed since the peace conference. Ravel flipped open the folio, her expression turning serious. "Our intelligence network in Eastern Europe just went silent."""
apply_edit(118, old_118_3, new_118_3, "Three weeks joint drills")

# 13. Ch 119: Opening bridge straight to Romania
old_119 = """# Chapter 119: The Spear That Pierces Gods

The heat rising through the forest was not the wild, crackling pyromancy typical of devil nobles."""
new_119 = """# Chapter 119: The Spear That Pierces Gods

Diverting his vanguard via direct dimensional gate straight to the Romanian border rather than returning to the Phenex capital, Riser wasted not a single hour in answering the silent listening posts.

The heat rising through the forest was not the wild, crackling pyromancy typical of devil nobles."""
apply_edit(119, old_119, new_119, "Opening bridge to Romania")

# 14. Ch 126: four Crucible slots -> five Crucible slots
old_126 = """the four Crucible slots inside his chest whirred with absolute, frictionless precision."""
new_126 = """the five Crucible slots inside his chest whirred with absolute, frictionless precision."""
apply_edit(126, old_126, new_126, "Five Crucible slots")

# 15. Ch 129: Opening chamber list & sixth movement
old_129_1 = """Beneath his skin, the five chambers of the Nirvana Crucible rotated with terrifying velocity.

Slot 1 poured refined pale-gold fire through his veins, hardening his muscles into an alchemical alloy.
Slot 2 sat open like an insatiable furnace mouth, ready to swallow the divine radiance.
Slot 3 ground the refined cold-iron of Asgard into protective spiritual soot.
Slot 4 resonated with both Uruz and Sowilo, harmonizing absolute density with the supreme cutting edge of the sun."""

new_129_1 = """Beneath his skin, the five chambers of the Nirvana Crucible rotated with terrifying velocity.

Slot 1 poured refined pale-gold fire through his veins, hardening his muscles into an alchemical alloy.
Slot 2 sat open like an insatiable furnace mouth, ready to swallow incoming divine radiance.
Slot 3, Ember-Sight, mapped Cao Cao's posture and muscle tension down to the sub-millimeter.
Slot 4 ground the refined cold-iron of Asgard into protective spiritual soot.
Slot 5 resonated with both Uruz and Sowilo, harmonizing absolute density with the supreme cutting edge of the sun."""
apply_edit(129, old_129_1, new_129_1, "Five chambers alignment")

old_129_2 = """"A spear does not need perfection to kill!" Cao Cao shouted, throwing his entire soul into the sixth movement, angling the iron tip directly toward Riser's jugular."""
new_129_2 = """"A spear does not need perfection to kill!" Cao Cao shouted, throwing his entire soul into the broken-axis follow-through, angling the iron tip directly toward Riser's jugular."""
apply_edit(129, old_129_2, new_129_2, "Broken-axis follow-through")

# 16. Ch 131: Trim duplicate & align slot numbers
old_131_1 = """Deep inside Riser's soul, Slot 2 was spinning at speeds that generated a terrifying internal hum.

The holy radiance of the True Longinus was not merely light; it was concentrated spiritual faith, ancient Roman iron resonance, and the divine concept of absolute penetration. As it poured into the Crucible, Slot 3—the Ash Sifter—separated the divine faith from the raw thermodynamic energy, grinding the holy intent into fine, inert spiritual ash.

Meanwhile, Slot 1 superheated the raw energy, stripping away its divine frequency and assimilating it into Riser's personal mana reservoir."""

new_131_1 = """Deep inside Riser's soul, Slot 2 was spinning at speeds that generated a terrifying internal hum.

The holy radiance of the True Longinus was not merely light; it was concentrated spiritual faith, ancient Roman iron resonance, and the divine concept of absolute penetration. As it poured into the Crucible, Slot 4—the Ash Sifter—separated the divine faith from the raw thermodynamic energy, grinding the holy intent into fine, inert spiritual ash, while Slot 3 tracked every micro-frequency of the incoming spearhead.

Meanwhile, Slot 1 superheated the raw energy, stripping away its divine frequency and assimilating it into Riser's personal mana reservoir."""
apply_edit(131, old_131_1, new_131_1, "Slot numbers alignment")

old_131_2 = """The holy radiance he had swallowed from the spear was settling into Slot 3 and Slot 4, leaving a fine, glowing sediment of sanctified ash. It was a conceptual prize unlike anything he had captured before: the concept of Divine Piercing, the fundamental authority to bypass spatial and physical barriers."""
new_131_2 = """The holy radiance he had swallowed from the spear was settling into Slot 4, leaving a fine, glowing sediment of sanctified ash. It was a conceptual prize unlike anything he had captured before: the absolute authority to bypass spatial and physical barriers."""
apply_edit(131, old_131_2, new_131_2, "Trim duplicate Divine Piercing line")

# 17. Ch 132: Slot 3 Ash Sifter -> Slot 4
old_132_1 = """In Slot 3, the Ash Sifter had reduced the holy radiance swallowed from Cao Cao's spear into a dense, shimmering pellet of spiritual sediment."""
new_132_1 = """In Slot 4, the Ash Sifter had reduced the holy radiance swallowed from Cao Cao's spear into a dense, shimmering pellet of spiritual sediment."""
apply_edit(132, old_132_1, new_132_1, "Slot 4 Ash Sifter")

old_132_2 = """Instead, he channeled the tiny, refined pellet from Slot 3 into the tip of his finger."""
new_132_2 = """Instead, he channeled the tiny, refined pellet from Slot 4 into the tip of his finger."""
apply_edit(132, old_132_2, new_132_2, "Pellet from Slot 4")

# 18. Ch 135: four Crucible slots -> five Crucible slots
old_135 = """If Cao Cao cannot handle a common Phoenix with four Crucible slots,"""
new_135 = """If Cao Cao cannot handle a common Phoenix with five Crucible slots,"""
apply_edit(135, old_135, new_135, "Five Crucible slots (Rizevim)")

# 19. Ch 137: Merge final two paragraphs
old_137 = """She wiped the blade with a soft flannel cloth, slid it into its scabbard with a crisp click, and walked out into the courtyard to supervise the loading of the supply wagons.
Karlamine rose smoothly to her feet, sheathing her rapier with a crisp, metallic click that echoed across the stone terrace. She looked into Riser's amber eyes with quiet, resolute devotion. "The entire Underworld will be watching in two days, my King. Sixty noble houses, the Four Great Satans, and every ambitious young devil in the realm. But none of them have bled in the caldera. None of them carry the discipline of the forge. When House Phenex steps onto the arena sand, we will remind them why the Phoenix is immortal."

Riser rested a hand upon her armored shoulder, his grip firm and approving. "Well spoken, Karlamine. Tomorrow, we return to the capital as conquerors." """

new_137 = """Karlamine lowered her blade, wiped the steel with a soft flannel cloth, and slid it into its scabbard with a crisp, metallic click that echoed through the quiet armory. She looked into Riser's amber eyes with quiet, resolute devotion. "The entire Underworld will be watching in two days, my King. Sixty noble houses, the Four Great Satans, and every ambitious young devil in the realm. But none of them have bled in the caldera. None of them carry the discipline of the forge. When House Phenex steps onto the arena sand, we will remind them why the Phoenix is immortal."

Riser rested a hand upon her armored shoulder, his grip firm and approving. "Well spoken, Karlamine. Tomorrow, we return to the capital as conquerors." """
apply_edit(137, old_137, new_137, "Merge Karlamine ending in armory")

# 20. Ch 138: four integrated slots -> five integrated slots
old_138 = """its four integrated slots resting in perfect equilibrium."""
new_138 = """its five integrated slots resting in perfect equilibrium."""
apply_edit(138, old_138, new_138, "Five integrated slots")
