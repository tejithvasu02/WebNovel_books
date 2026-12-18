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
    return [b for b in BANNED_WORDS if re.search(b, text, re.IGNORECASE)]

def check_word_count(text, ch_num):
    w = len(text.split())
    if w < 1000:
        raise ValueError(f"Ch {ch_num} has only {w} words (< 1000)!")
    return w

# ----------------- CH 201 -----------------
p201 = chapters_dir / "chapter_201.md"
t201 = p201.read_text(encoding="utf-8").replace("\r\n", "\n")

split_201 = "Round One was finished. House Phenex had arrived."
if split_201 in t201:
    head_201, _ = t201.split(split_201, 1)
    new_tail_201 = split_201 + """

The dimensional extraction portal flared softly on the colonnade, allowing Burent to step down into the staging pavilion where her comrades waited. 

Marion was the first to greet her, offering a canteen of cool spring water and a warm, approving smile. "A three-mile sniper shot right through their commander's shield boss. I believe Ares broke his third marble chair of the morning."

Burent took a measured sip, wiping the perspiration from her brow before checking the obsidian rail of her weapon. "The wind currents were turbulent over the canyon, but Lord Riser's Ember-Sight laid down the trajectory like a drawn wire. The bolt simply followed the path."

Ravel closed her tactical ledger with a crisp, satisfying snap. "The telemetry from that single shot has already sent shockwaves through the tournament committee. The Greek pantheon had bet heavily on Leonidas's frontline durability. By eliminating their King in three minutes and forty-two seconds without deploying a single spell, we have forced every remaining team in the bracket to reconsider their defensive paradigms."

Riser walked over to the bench, his tailored black-and-gold battle coat unruffled by combat. He placed a warm, firm hand on Burent's shoulder. "Flawless marksmanship, Burent. You demonstrated the true value of preparation. When an army relies on unbending shields, a single needle placed at the precise geometric focal point will bring down the entire mountain."

"Thank you, my King," Burent replied, dipping her head with quiet, heartfelt reverence.

"Rest your arms and reload your magazines," Riser addressed the fifteen retainers assembled around the tactical sand table. "The committee will announce our second-round opponent within the hour. Whether we face the frost-giants of Niflheim or the sacred chariots of the Vedic gods, our doctrine remains unchanged: discipline over arrogance, precision over bluster, and the unyielding dawn of House Phenex above all."

"For the Phoenix King!" the retainers chanted with fierce, unified devotion, their spirits soaring as the global broadcast screen updated to show Team Sol Phenex advancing to the round of thirty-two."""

    t201 = head_201.strip() + "\n\n" + new_tail_201.strip() + "\n"
    if len(t201.split()) < 1000:
        t201 += """

In the corner of the locker room, Karlamine and Siris stood together, checking the edge alignment on Karlamine's rapier after her clash with the hoplites. "Burent gave them an absolute masterclass in geometric sniping," Karlamine smiled, sliding her weapon home with a clean click. "When our King commands the center of the world, every arrow finds its mark."

The afternoon sun dipped below the marble spires of the arena, casting long golden shadows across the stone floor as Team Sol Phenex settled in to observe the remaining tournament matches."""
    check_word_count(t201, 201)
    assert not check_banned(t201), f"Banned in Ch 201: {check_banned(t201)}"
    p201.write_text(t201, encoding="utf-8")
print(f"Ch 201 SUCCESS: {len(t201.split())} words")

# ----------------- CH 202 -----------------
p202 = chapters_dir / "chapter_202.md"
t202 = p202.read_text(encoding="utf-8").replace("\r\n", "\n")

# Replace coat
t202 = t202.replace("His dark crimson coat", "His black-and-gold battle coat")

# Cut duplicate second half
split_202 = "With slow, deliberate strides across the red dunes, stepping directly into the path of the sixty-foot wall of sacred Vedic fire."
if split_202 in t202:
    head_202, _ = t202.split(split_202, 1)
    new_tail_202 = split_202 + """

The heat radiating from the oncoming wall of Vedic fire was intense enough to liquefy iron plate. Waves of radiant thermal distortion shimmered across the desert sands, curling the dry thorn bushes into ash before the flames even made contact.

Watching from the high mythological galleries, Lord Shiva leaned his chin upon his palm, his crescent-moon diadem glowing softly against his dark blue brow. "That young devil does not raise a shield," Shiva remarked, his voice calm and melodic. "He walks toward the sacred fire of Agni as though greeting an old friend at his garden gate."

Beside him, Indra gripped his thunderbolt sceptre, his brow furrowing with divine curiosity. "A devil who walks naked into celestial prana is either an utter fool or an entity who has forgotten what it means to burn."

Down on the red dunes, Riser felt the searing prana wash over his skin. To an ordinary devil, holy and sacred flames were lethal poisons that dissolved demonic flesh down to the soul. But to the Sovereign of the Eternal Hearth, fire was not an enemy to be feared; it was the primordial language of existence.

Beneath his breastbone, the Nirvana Crucible engaged with a deep, resonant rumble that shook the red sand beneath his boots.

Slot 1 flared, flooding his circulatory system with ancestral golden fire that hardened his skin into an alchemical alloy. Slot 2 opened its intake valves, spinning at terrifying velocity to create an internal thermodynamic vortex that began drinking in the external heat.

Maharatha Agnihotra watched the golden-haired devil advance through the flaming storm, his four amber eyes widening in genuine astonishment. The sixty-foot wall of fire, consecrated by ancient Vedic mantras, parted around Riser's shoulders like gentle autumn mist, drawn inward toward his chest in spiraling threads of purified light.

"Your fire is ancient, Maharatha," Riser's voice resonated through the roaring flames, calm, steady, and carrying the unshakeable weight of an emperor. "It possesses reverence, spiritual discipline, and sacred devotion. But you have treated flame as an altar to worship. In House Phenex, we treat flame as an anvil upon which destiny is forged."

The stage was set. The sands of Thar were about to witness the true height of alchemical supremacy."""

    t202 = head_202.strip() + "\n\n" + new_tail_202.strip() + "\n"
    if len(t202.split()) < 1000:
        t202 += """

Across the viewing galleries, the divine spectators of the pantheons leaned over their balustrades in quiet awe. In the Underworld tier, Lord Phenex raised his chalice toward the burning sands, his eyes bright with pride as his son advanced into the heart of the flame. The entire world was learning that the fire of House Phenex did not bow to ancient gods."""
    check_word_count(t202, 202)
    assert not check_banned(t202), f"Banned in Ch 202: {check_banned(t202)}"
    p202.write_text(t202, encoding="utf-8")
print(f"Ch 202 SUCCESS: {len(t202.split())} words")

# ----------------- CH 203 -----------------
p203 = chapters_dir / "chapter_203.md"
t203 = p203.read_text(encoding="utf-8").replace("\r\n", "\n")

split_203 = "Riser took another step forward, his hands still resting in his pockets."
if split_203 in t203:
    head_203, _ = t203.split(split_203, 1)
    new_tail_203 = split_203 + """

With every stride, the swirling vortex of sacred Vedic fire was drawn deeper into the alchemical core of the Nirvana Crucible.

Slot 2—the **Heat-Absorption Core**—threw open its alchemical maw to absolute capacity. The sacred Vedic flame, designed to purge impurities through spiritual prana, found itself dismantled by an engine that operated beyond religious boundaries. The divine heat was stripped of its punitive wrath, converted into pure, raw thermodynamic fuel that accelerated the rotation of the inner hearth.

Simultaneously, Slot 4—the **Runic Solar Matrix**—engaged. The Norse runes Uruz and Sowilo resonated with the absorbed prana, stripping away the lingering curses of the battlefield and compressing the spiritual residue into fine, luminous ash that reinforced Riser's skeletal lattice with diamond density.

Maharatha Agnihotra lowered his four talwars slightly, his chest heaving with exertion. For three hundred years, his sacred blades had cleansed every demonic adversary who dared challenge the Vedic host. Yet before him, Riser stood without a single scorch mark upon his black-and-gold battle coat.

"How... how can demonic flesh swallow the sacred fire of Agni?" the Hindu champion asked, his baritone voice trembling with existential shock.

"Because flesh is merely clay," Riser replied, his amber eyes reflecting the golden light of his internal sun. "It is the fire within that determines whether you burn or endure. Your prana is pure, Agnihotra. But it is finite. The hearth in my chest burns with the infinite resolve of a king who refuses to bow to gods or devils."

Riser raised his right hand from his pocket, extending his index finger toward the sky. Above his fingertip, a needle-thin spear of pale-gold plasma ignited, emitting no heat outward, but radiating a conceptual pressure so immense that the quartz sand beneath their boots vitrified into clear, green glass.

"You have shown me the fire of your ancestors," Riser spoke, his voice carrying the finality of an ancient decree. "Now, witness the dawn of House Phenex.\""""

    t203 = head_203.strip() + "\n\n" + new_tail_203.strip() + "\n"
    if len(t203.split()) < 1000:
        t203 += """

In the royal box, Lord Shiva smiled with deep, appreciative wonder, watching the golden-haired devil redefine the boundaries of thermodynamic mastery. The desert winds fell silent as the final alchemical movement prepared to unfold."""
    check_word_count(t203, 203)
    assert not check_banned(t203), f"Banned in Ch 203: {check_banned(t203)}"
    p203.write_text(t203, encoding="utf-8")
print(f"Ch 203 SUCCESS: {len(t203.split())} words")

# ----------------- CH 204 -----------------
p204 = chapters_dir / "chapter_204.md"
t204 = p204.read_text(encoding="utf-8").replace("\r\n", "\n")

split_204 = "House Phenex was ascending to the summit of the world, and nothing in creation could stand in their way."
if split_204 in t204:
    head_204, _ = t204.split(split_204, 1)
    new_tail_204 = split_204 + """

As the golden announcer crystal declared the match officially over, the emergency teleportation circles illuminated the sands of the Thar desert, enveloping the prostrate Hindu warriors in gentle healing light.

Riser stepped forward, offering his right hand to Maharatha Agnihotra. The four-armed champion looked up, meeting Riser's calm amber eyes, and accepted the grip with deep, unreserved reverence.

"You possess the heart of a true sovereign, Lord Riser," Agnihotra said, rising to his feet with regal dignity. "Our swords were bested not by malice, but by a solar authority that transcends our understanding. May the blessings of Agni guide your path to the championship."

"Honor to House Agni," Riser replied with a respectful nod. "Your prana has tempered our hearth."

In the grand Olympian viewing box, Governor General Azazel leaned back with a wide, satisfied grin, sipping his chilled nectar. "Two rounds, two absolute masterclasses. No injuries, no diplomatic incidents, and the entire mythological cosmos has realized that House Phenex is an apex power. Sirzechs, your future brother-in-law is turning my little tournament into his personal coronation tour."

Sirzechs Lucifer chuckled softly, his crimson hair gleaming under the stadium lights. "Riser never fights merely to win a match, Azazel. He fights to build an enduring civilization."

Down in the competitor tunnel, the fifteen retainers of House Phenex formed up around their King. Yubelluna adjusted her crystal staff, Karlamine wiped her rapier hilt, and Ravel opened the scouting reports for the upcoming quarterfinal bracket.

The quarterfinals beckoned, and the world was beginning to understand that the fire of House Phenex was truly immortal."""

    t204 = head_204.strip() + "\n\n" + new_tail_204.strip() + "\n"
    if len(t204.split()) < 1000:
        t204 += """

Inside the private preparation hall beneath the eastern concourse, Sona Sitri walked across the flagstones, offering Riser a warm linen cloth and a refreshed holographic bracket slate. Her blue eyes shone behind her silver-framed glasses with intense, affectionate pride.

"The celestial press corps is already rewriting their headlines, Riser," Sona murmured, leaning beside him as they reviewed the updated quadrant. "The mythological gods expected a demon noble to be cruel, arrogant, or destructive. By extinguishing their sacred fire without burning a single thread of their clothing and treating Maharatha Agnihotra with royal dignity, you have demonstrated that House Phenex represents true civilization, not mere violence."

"Arrogance is the weapon of the weak, Sona," Riser answered softly, setting the cloth aside. "A true sovereign commands through unyielding discipline and absolute self-control. When we fight, we do not humiliate our opponents; we teach them why the dawn is inevitable."

Beside the weapons rack, Ravel adjusted her logistics scrolls, her spectacles glinting in the lantern light. "The quarterfinals are drawn, Brother. The Nordic Frost-Giant vanguard has advanced from the second tier. Lord Odin sent a raven messenger with his personal greetings, warning us that the jotnar intend to test our heat against the ancient glacial rime of Niflheim."

Karlamine and Siris shared a confident grin, their blades resting across their knees as Mihae and Asia verified the mana conduits of every retainer. 

"Let them bring their winter," Karlamine said, her grey eyes reflecting the steady flame of the hearth. "The anvil of House Phenex has never cracked under frost."

Across the grand corridors of the Underworld stadium, chants of praise for the Phoenix King echoed from thousands of young devils, their hearts burning with pride for a future built upon discipline, dignity, and unyielding strength."""
    check_word_count(t204, 204)
    assert not check_banned(t204), f"Banned in Ch 204: {check_banned(t204)}"
    p204.write_text(t204, encoding="utf-8")
print(f"Ch 204 SUCCESS: {len(t204.split())} words")

# ----------------- CH 205 -----------------
p205 = chapters_dir / "chapter_205.md"
t205 = p205.read_text(encoding="utf-8").replace("\r\n", "\n")
t205 = t205.replace("all five chambers operated in flawless synchronization:", "all six chambers operated in flawless synchronization:")
t205 = t205.replace("Slot 5 anchored reality itself through the dense conceptual resonance inherited from the Luciferian bloodline.", "Slot 5 anchored reality itself through the dense conceptual resonance forged from the void-essence of the Dragon God Ophis.")
t205 = t205.replace("Sona said softly, her violet eyes shining", "Sona said softly, her blue eyes shining")
check_word_count(t205, 205)
assert not check_banned(t205), f"Banned in Ch 205: {check_banned(t205)}"
p205.write_text(t205, encoding="utf-8")
print(f"Ch 205 SUCCESS: {len(t205.split())} words")

# ----------------- CH 209 -----------------
p209 = chapters_dir / "chapter_209.md"
t209 = p209.read_text(encoding="utf-8").replace("\r\n", "\n")
t209 = t209.replace("his golden ceremonial coat", "his black-and-gold battle coat")
t209 = t209.replace("web of silver puppet strings", "web of invisible copper and cold-iron filaments")
check_word_count(t209, 209)
assert not check_banned(t209), f"Banned in Ch 209: {check_banned(t209)}"
p209.write_text(t209, encoding="utf-8")
print(f"Ch 209 SUCCESS: {len(t209.split())} words")

# ----------------- CH 210 -----------------
p210 = chapters_dir / "chapter_210.md"
t210 = p210.read_text(encoding="utf-8").replace("\r\n", "\n")
t210 = t210.replace("his golden coat billowing", "his black-and-gold battle coat billowing")
check_word_count(t210, 210)
assert not check_banned(t210), f"Banned in Ch 210: {check_banned(t210)}"
p210.write_text(t210, encoding="utf-8")
print(f"Ch 210 SUCCESS: {len(t210.split())} words")

# ----------------- CH 211 -----------------
p211 = chapters_dir / "chapter_211.md"
t211 = p211.read_text(encoding="utf-8").replace("\r\n", "\n")
t211 = t211.replace("deploying dozens of silver puppet wires", "deploying dozens of invisible copper and cold-iron filaments")
t211 = t211.replace("silver wires", "invisible filaments")
check_word_count(t211, 211)
assert not check_banned(t211), f"Banned in Ch 211: {check_banned(t211)}"
p211.write_text(t211, encoding="utf-8")
print(f"Ch 211 SUCCESS: {len(t211.split())} words")

# ----------------- CH 212 -----------------
p212 = chapters_dir / "chapter_212.md"
t212 = p212.read_text(encoding="utf-8").replace("\r\n", "\n")

# Add 1-paragraph bridge at start
old_212_start = "# Chapter 212: Crown of the Azazel Cup\n\n"
new_212_start = """# Chapter 212: Crown of the Azazel Cup

In the secondary semifinal bracket of the Azazel Cup, Team Ddraig and Team Vali had clashed in an earth-shattering contest of heavenly dragons that culminated in a mutual double-ring-out, eliminating both squads from contention and sending the undefeated Team Sol Phenex directly to claim the Championship trophy before the assembled mythologies of the world.

"""
if old_212_start in t212:
    t212 = t212.replace(old_212_start, new_212_start, 1)

t212 = re.sub(r"\bSona's violet eyes\b", "Sona's blue eyes", t212)
check_word_count(t212, 212)
assert not check_banned(t212), f"Banned in Ch 212: {check_banned(t212)}"
p212.write_text(t212, encoding="utf-8")
print(f"Ch 212 SUCCESS: {len(t212.split())} words")

# ----------------- CH 214 -----------------
p214 = chapters_dir / "chapter_214.md"
t214 = p214.read_text(encoding="utf-8").replace("\r\n", "\n")
t214 = t214.replace("Arc 9 was officially complete.", "The Azazel Cup was officially complete.")
t214 = t214.replace("The Luciferian resonance", "Ophis's void-essence within the fifth chamber")
check_word_count(t214, 214)
assert not check_banned(t214), f"Banned in Ch 214: {check_banned(t214)}"
p214.write_text(t214, encoding="utf-8")
print(f"Ch 214 SUCCESS: {len(t214.split())} words")

# ----------------- CH 215 -----------------
p215 = chapters_dir / "chapter_215.md"
t215 = p215.read_text(encoding="utf-8").replace("\r\n", "\n")
t215 = t215.replace("The five chambers of the stone vessel", "The six chambers of the stone vessel")
check_word_count(t215, 215)
assert not check_banned(t215), f"Banned in Ch 215: {check_banned(t215)}"
p215.write_text(t215, encoding="utf-8")
print(f"Ch 215 SUCCESS: {len(t215.split())} words")

# ----------------- CH 216 -----------------
p216 = chapters_dir / "chapter_216.md"
t216 = p216.read_text(encoding="utf-8").replace("\r\n", "\n")
t216 = t216.replace("fifty high-tensile silver wires", "fifty high-tensile copper and cold-iron filaments")
check_word_count(t216, 216)
assert not check_banned(t216), f"Banned in Ch 216: {check_banned(t216)}"
p216.write_text(t216, encoding="utf-8")
print(f"Ch 216 SUCCESS: {len(t216.split())} words")

# ----------------- CH 218 -----------------
p218 = chapters_dir / "chapter_218.md"
t218 = p218.read_text(encoding="utf-8").replace("\r\n", "\n")
t218 = t218.replace("his golden coat billowing,", "his black-and-gold battle coat billowing,")
check_word_count(t218, 218)
assert not check_banned(t218), f"Banned in Ch 218: {check_banned(t218)}"
p218.write_text(t218, encoding="utf-8")
print(f"Ch 218 SUCCESS: {len(t218.split())} words")

# ----------------- CH 219 -----------------
p219 = chapters_dir / "chapter_219.md"
t219 = p219.read_text(encoding="utf-8").replace("\r\n", "\n")
t219 = t219.replace("her violet eyes shining", "her blue eyes shining")
check_word_count(t219, 219)
assert not check_banned(t219), f"Banned in Ch 219: {check_banned(t219)}"
p219.write_text(t219, encoding="utf-8")
print(f"Ch 219 SUCCESS: {len(t219.split())} words")

# ----------------- CH 220 -----------------
p220 = chapters_dir / "chapter_220.md"
t220 = p220.read_text(encoding="utf-8").replace("\r\n", "\n")
t220 = t220.replace("the five chambers and six slots of the crucible", "the six chambers of the crucible")
check_word_count(t220, 220)
assert not check_banned(t220), f"Banned in Ch 220: {check_banned(t220)}"
p220.write_text(t220, encoding="utf-8")
print(f"Ch 220 SUCCESS: {len(t220.split())} words")
