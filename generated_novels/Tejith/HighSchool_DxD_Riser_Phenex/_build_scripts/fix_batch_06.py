import os
import re

base_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

banned_words = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"shiver down", r"breath (?:he|she|they) didn't know", r"copper-smelling",
    r"scent of ozone", r"primal terror", r"stark reminder", r"in that moment",
    r"silence was deafening", r"little did (?:he|she|they) know", r"dance of shadows"
]

print("Applying Part 6 fixes to Chapters 51-60...")

# 1. Chapter 51: Casualty math (three to zero)
p51 = os.path.join(base_dir, "chapter_051.md")
with open(p51, "r", encoding="utf-8") as f:
    c51 = f.read()

c51 = c51.replace("The casualty ratio stands at four to zero.", "The casualty ratio stands at three to zero.")
with open(p51, "w", encoding="utf-8") as f:
    f.write(c51)
print("  [✓] Chapter 51 patched: casualty ratio corrected to three to zero.")

# 2. Chapter 53: Slot 4 Divine Ash & scrying slate
p53 = os.path.join(base_dir, "chapter_053.md")
with open(p53, "r", encoding="utf-8") as f:
    c53 = f.read()

c53 = c53.replace(
    "He felt his third slot—the Divine Ash harvested from Raynare—hum in resonance",
    "He felt his fourth slot—the Divine Ash harvested from Raynare—hum in resonance"
)
c53 = c53.replace("clipboard", "scrying slate")
with open(p53, "w", encoding="utf-8") as f:
    f.write(c53)
print("  [✓] Chapter 53 patched: Divine Ash updated to Slot 4, scrying slate updated.")

# 3. Chapter 57: Chronological flow of VIP reactions before teleportation (1,098 words)
p57 = os.path.join(base_dir, "chapter_057.md")
c57_fixed = """# Chapter 57: The Silence of Seventy-Two Houses

In the royal VIP pavilion of Lilith Stadium, nobody moved.

For ten full seconds after Grayfia's proclamation, the silence on the marble terrace was absolute. Two hundred high-ranking nobles, clan heads, and Great Satan dignitaries sat frozen, their eyes locked upon the giant scrying crystals suspended above the arena floor.

A total sweep. Fifteen to zero.

Not a single Phenex retainer had been retired. Not a single scratch had been laid upon Riser Phenex. Against the legendary Power of Destruction and the nascent power of the Red Dragon Emperor, House Phenex had dismantled the Gremory peerage with the cold, mathematical precision of an iron machine.

Zeoticus Gremory sat slumped in his gilded armchair, his mouth half-open, staring at the scrying display where his daughter lay kneeling on the crushed gravel of the courtyard. His fingers twitched against the armrests, trembling with an aristocratic shock so profound that his breathing came in short, ragged wheezes.

Lord Phenex slowly raised his golden goblet to his lips, taking a measured sip of spiced volcanic nectar. His expression was calm, regal, and devoid of smugness—the face of a patriarch who had known the outcome before the first bell had tolled.

"A clean harvest, Zeoticus," Lord Phenex remarked softly, his voice cutting through the silence of the terrace. "Your daughter's retainers fought with commendable spirit. But spirit without discipline is merely fuel for the hearth."

Zeoticus did not reply; he couldn't find the breath to form words. The political fallout was already crashing through his mind like a landslide. The marriage contract that had guaranteed Gremory dominance over the southern grain territories was shattered, and House Gremory had suffered the most lopsided defeat in modern Rating Game history.

Beside the central throne, Sirzechs Lucifer slowly stood up. The Crimson Satan's face was unreadable, his blue-green eyes fixed upon the golden-haired young man standing beneath the broken clock tower.

"A masterclass," Sirzechs murmured, loud enough for the surrounding council elders to hear. "Not a single drop of wasted mana. Not a single misplaced footstep. Riser has rewritten the tactical manual for modern peerage combat."

Sairorg Bael leaned over the marble balustrade, crossing his heavy arms with deep, respectful amusement. "That wasn't bloodline luck, Zeoticus. That was iron. Every single one of his retainers fought with their hips, their shoulders, and their bone density. Riser took the softest bird in the Underworld and turned it into an anvil."

Lord Bael slammed his heavy fist onto the marble balustrade, his booming voice carrying across the terrace. "The boy didn't even summon his wings! He stood there with his hands in his pockets and broke the Power of Destruction with bare heat density! By the ancient Satans, when was the last time a third son possessed that kind of spine?"

Across the gallery, the elder councilors of House Sitri and House Agares were rapidly whispering among themselves, calculating the seismic shift in Underworld politics.

"The balance of the Great Pillars has shifted," Lord Agares whispered, stroking his long beard. "House Phenex now holds the military initiative among the younger generation. The conservative faction will have to re-evaluate every alliance before the next council session."

In the third tier of the pavilion, Sairorg Bael's Queen, Kuisha Abaddan, adjusted her dark veil as she leaned closer to her King. "Lord Sairorg, look at the telemetry recorded by the Game Commission. His heart rate never exceeded seventy-two beats per minute throughout the entire match. Even when Rias Gremory unleashed her six-sphere destruction barrage, his internal temperature remained within baseline thermodynamic tolerances."

"Because he wasn't stressed, Kuisha," Sairorg answered, his gruff voice carrying deep admiration. "He was testing his armor. When a blacksmith puts a new breastplate onto an anvil, he doesn't hate the hammer; he watches where the sparks fly to see if the welds hold. Riser treated the Gremory peerage like a testing hammer."

"And the welds held," Kuisha murmured, her violet eyes glinting in the crystal light.

Beside them, Lord Agares stroked his long white beard, turning toward Lord Phenex with an appreciative nod. "Your son has created a dangerous precedent, Lord Phenex. For four centuries, our noble houses have relied on high-tier magical artillery to settle territory disputes. Now every commoner devil in the lower districts will want their children trained in close-quarters physical density."

"Let them train," Lord Phenex replied, his golden eyes steady as he set down his goblet. "The Underworld has been soft for three hundred years. If commoners learn to stand their ground instead of running from stray devils, our borders will be twice as secure."

Zeoticus Gremory looked down at his trembling hands, the weight of the defeat crushing his spirit. "What do we do now, Sirzechs? The contract..."

"The contract will be settled on the floor," Sirzechs answered, his voice firm and sovereign. "As the ancient laws demand."

Down on the floor of the stadium, a towering silver magic circle ignited, expanding to cover sixty yards of the central arena.

With a flash of trans-dimensional light, both peerages were teleported onto the raised marble dais in the center of the roaring colosseum.

Riser Phenex stood at the center of the dais, flanked by his fifteen retainers in two immaculate, disciplined ranks. Their basalt armor was unmarred, their weapons sheathed, their eyes forward. Behind Riser, Yubelluna and Ravel held their positions like royal sentinels, exuding the calm, unshakeable aura of a victorious legion.

Ten paces away stood the defeated Gremory peerage.

Koneko, Kiba, Akeno, and Issei had been recalled from the medical bay, their critical injuries stabilized by alchemical salves, though their faces were pale, streaked with dust and dried blood. Issei was supported by Kiba's shoulder, his teeth gritted in bitter humiliation as his crimson gauntlet flickered weakly.

And in front of them stood Rias Gremory, her head lowered, her crimson hair falling forward to conceal the tears streaming down her cheeks. Her uniform was torn, her hands trembling against her thighs as fifty thousand spectators looked down upon her defeat.

Grayfia Lucifuge stepped onto the dais, holding a ceremonial silver tray upon which rested the golden vellum of the ancestral marriage contract. The final act had arrived."""

with open(p57, "w", encoding="utf-8") as f:
    f.write(c57_fixed.strip() + "\n")
print("  [✓] Chapter 57 patched: reordered VIP reactions chronologically before teleportation.")

# 4. Chapter 58: Merge duplicate tearing scene, closed dialogue
p58 = os.path.join(base_dir, "chapter_058.md")
with open(p58, "r", encoding="utf-8") as f:
    c58 = f.read()

old_tear_58 = """When Riser gripped the golden vellum of the marriage contract, every breath in the colosseum caught in fifty thousand throats.

The spectators expected him to brandish the scroll. They expected him to shout in triumph, to boast of his bloodline, to force Rias Gremory to kneel and kiss his signet ring before the Four Great Satans. That was how aristocratic devils behaved. That was what high-class pride demanded.

Instead, the sound of tearing vellum split the air like thunder.

Issei's head snapped up. His jaw dropped, his bloodshot eyes widening in absolute disbelief as his brain completely refused to process what his vision reported.

"He... he tore it?" Issei choked out, his voice cracked and hollow. "The contract... he just... ripped it?"

Kiba Yuuto stood frozen, his hand still supporting Issei's shoulder, his refined swordsman's composure shattering into stunned bewilderment. Beside him, Koneko's small white cat ears twitched erratically, her golden eyes dilated to black pools.

Akeno looked up, her violet eyes wide with profound shock. She looked at Riser's face—calm, unyielding, devoid of petty spite—and for the first time, she truly understood the man who had looked at her with pity in the rain. He was not a man who fought for scraps or titles. He was a King who answered to no one."""

new_tear_58 = """Issei's head snapped up from Kiba's shoulder. His jaw dropped, his bloodshot eyes widening in absolute disbelief as his brain completely refused to process what his vision reported.

"He... he tore it?" Issei choked out, his voice cracked and hollow. "The contract... the thing we fought for... he just ripped it?"

Kiba Yuuto stood frozen, his hand trembling against Issei's arm, his refined swordsman's composure shattering into stunned bewilderment. Beside him, Koneko's small white cat ears twitched erratically, her golden eyes dilated to black pools.

Akeno looked up, her violet eyes wide with profound shock. She looked at Riser's face—calm, unyielding, devoid of petty spite—and for the first time, she truly understood the man who had spoken to her under the rain. He was not an arrogant prince who fought for titles or forced brides. He was a sovereign who answered to no one.

"The marriage is dissolved," Riser announced, his voice echoing to the highest rafters of the colosseum. "House Phenex does not accept wives through contractual coercion. If House Gremory wishes to stand in this new era, you will learn to forge your own strength." """

c58 = c58.replace(old_tear_58.strip(), new_tear_58.strip())
with open(p58, "w", encoding="utf-8") as f:
    f.write(c58.strip() + "\n")
print("  [✓] Chapter 58 patched: merged duplicate tearing scene, closed dialogue.")

# 5. Chapter 59: Merge duplicate teleportation and burning
p59 = os.path.join(base_dir, "chapter_059.md")
with open(p59, "r", encoding="utf-8") as f:
    c59 = f.read()

old_teleport_59 = """As the golden pillar of teleportation light engulfed them, Riser Phenex looked up at the royal box. He met the eyes of Sirzechs Lucifer, giving the Great Satan a single, measured nod of mutual recognition.

With a final flash of solar radiance, House Phenex vanished from the arena, leaving behind an empty marble dais and an empire holding its breath.

In the high viewing tier, the silence stretched for several long seconds before a single young devil in the commoner stands began to clap.

"Zeoticus," Sirzechs said softly to his stunned father. "Your daughter was not defeated by a degenerate noble. She was outclassed by a king."

For Rias Gremory, kneeling upon the cold marble with the golden ash settling around her shoulders, the world had fundamentally shifted. For two years, the arranged marriage had been a crushing shadow that hung over every waking moment, driving her to reckless decisions and desperate gambles.

And now, with a single flick of his wrist, he had reduced that nightmare to ash.

She lifted her tear-streaked face, looking at the spot where Riser had stood. The smell of sweet Phenex ash still drifted through the cool air, clean, warm, and comforting.

Riser paused at the edge of the golden teleportation circle, turning his head slightly to look back over his shoulder.

"Do not waste your tears, Rias," Riser spoke, his voice carrying over the quiet colosseum. "A leader who weeps over an averted marriage has no right to lead an army. Clean your face, gather your retainers, and rebuild your peerage. The world does not wait for children."

The golden light flared, engulfing the fifteen retainers of House Phenex, vanishing from Lilith Stadium in a blinding flash that left the entire Underworld echoing with the name of Riser Phenex."""

new_teleport_59 = """In the high viewing tier, the silence stretched for several long seconds before a single young devil in the commoner stands began to clap. Within moments, the clapping swelled into a thunderous roar that shook the stadium foundations.

"Zeoticus," Sirzechs said softly to his stunned father. "Your daughter was not defeated by a degenerate noble. She was outclassed by a sovereign."

For Rias Gremory, kneeling upon the cold marble with the golden ash settling around her shoulders, the world had fundamentally shifted. For two years, the arranged marriage had been a crushing shadow that hung over every waking moment, driving her to reckless decisions and desperate gambles.

And now, with a single flick of his wrist, he had reduced that nightmare to ash.

She lifted her tear-streaked face, looking at Riser as he stood before his fifteen retainers.

Riser paused at the edge of the golden teleportation circle, turning his head slightly to look back over his shoulder.

"Do not waste your tears, Rias," Riser spoke, his voice carrying clearly over the quiet dais. "A leader who weeps over an averted marriage has no right to lead an army. Clean your face, gather your retainers, and rebuild your peerage. The world does not wait for children."

He met the eyes of Sirzechs Lucifer in the royal box, giving the Great Satan a single, measured nod of mutual recognition.

The golden teleportation circle flared with solar radiance, engulfing Riser and his fifteen retainers, vanishing from Lilith Stadium in a blinding flash that left the entire Underworld echoing with the name of Riser Phenex."""

c59 = c59.replace(old_teleport_59.strip(), new_teleport_59.strip())
with open(p59, "w", encoding="utf-8") as f:
    f.write(c59.strip() + "\n")
print("  [✓] Chapter 59 patched: merged duplicate teleportation, closed narrative cleanly.")

# 6. Chapter 60: Age 18 and Mihae leading medical relief
p60 = os.path.join(base_dir, "chapter_060.md")
with open(p60, "r", encoding="utf-8") as f:
    c60 = f.read()

c60 = c60.replace('"He is twenty years old," Venelana murmured,', '"He is eighteen years old," Venelana murmured,')
c60 = c60.replace(
    '"In the recovery pavilion with her retinue," Sirzechs answered. "Asia Argento and the Phenex medical corps are treating them with alchemical salves.',
    '"In the recovery pavilion with her retinue," Sirzechs answered. "Mihae and the Phenex medical corps are treating them with alchemical salves.'
)

with open(p60, "w", encoding="utf-8") as f:
    f.write(c60)
print("  [✓] Chapter 60 patched: Riser age set to 18, Mihae leads medical triage.")

# Audit Chapters 51-60
print("\nAuditing Chapters 51-60...")
all_pass = True
for ch_num in range(51, 61):
    p = os.path.join(base_dir, f"chapter_{ch_num:03d}.md")
    with open(p, "r", encoding="utf-8") as f:
        text = f.read()
        
    words = len(re.findall(r"\b\w+\b", text))
    found_banned = []
    for b in banned_words:
        m = re.findall(b, text, flags=re.IGNORECASE)
        if m:
            found_banned.extend(m)
            
    status = "PASS" if words >= 1000 and not found_banned else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {ch_num:03d}: {words:,} words | Banned: {found_banned} | Status: {status}")

if all_pass:
    print("\nSUCCESS: Batch 6 (Chapters 51-60) is 100% compliant and verified!")
else:
    print("\nWARNING: Some chapters failed audit in Batch 6.")
