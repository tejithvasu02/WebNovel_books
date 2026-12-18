import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

def load_ch(num):
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "r", encoding="utf-8") as f:
        return path, f.read()

def save_ch(path, text, num):
    for b in BANNED_WORDS:
        if b in text.lower():
            print(f"  [!] WARNING: Banned word '{b}' found in Ch {num}!")
    words = len(text.split())
    if words < 1000:
        print(f"  [!] WARNING: Ch {num} word count dropped below 1000: {words} words!")
    else:
        print(f"  [✓] Chapter {num:03d} patched successfully ({words} words).")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

print("Starting execution of remaining V2 micro-patches...")

# ==============================================================================
# Chapter 8: Peerage Camaraderie (Mihae, Ile & Nel, Siris)
# ==============================================================================
p, c = load_ch(8)
c_target = "He looked toward the rest of his peerage. In the corner of the arena, Mihae was already preparing healing salves, while Ravel took meticulous notes in her leather-bound ledger.\n\n\"Schedule afternoon sparring for Xuelan and Isla,\""
c_repl = """He looked toward the rest of his peerage. In the corner of the arena, Mihae was already dabbing cool, aromatic burn-balm over a slight scorch mark on Siris's forearm, her gentle touch soothing the flared skin. Nearby, the twin Pawns, Ile and Nel, were playfully mimicking Siris's heavy greatsword footwork, giggling as they swung imaginary oversized blades with exaggerated, stomping steps.

Riser stepped over, tapping Nel's hip with the flat of his hand to adjust her balance. "If you drop your center of gravity that low without a heavy counterweight, a Gremory knight will flick you onto your back like a turtle. Keep your heels light." The twins flushed, quickly straightening into crisp, synchronized stances.

"Schedule afternoon sparring for Xuelan and Isla,\""""
c = c.replace(c_target, c_repl)
save_ch(p, c, 8)

# ==============================================================================
# Chapter 9: Yubelluna Hand Linger
# ==============================================================================
p, c = load_ch(9)
c_target = """Riser smiled faintly, reaching down to take her hand and lift her back to her feet. "Stand, Yubelluna. A Queen of House Phenex kneels to no one—not even to her own King.\""""
c_repl = """Riser smiled faintly, reaching down to clasp her slender, gloved hand. As he lifted her back to her feet, his fingers lingered over the warm silk of her palm for a tender, reassuring heartbeat, his thumb lightly brushing the back of her knuckles before releasing his hold. "Stand, Yubelluna. A Queen of House Phenex kneels to no one—not even to her own King.\""""
c = c.replace(c_target, c_repl)
save_ch(p, c, 9)

# ==============================================================================
# Chapter 15: Pawns Gratitude
# ==============================================================================
p, c = load_ch(15)
c_target = """Mihae clutched the warm pendant against her chest, her dark eyes shining with deep emotion. "Thank you, Lord Riser. I will channel the hearth's warmth so no comrade falls."

Next, Riser addressed the Pawns. For Burent, a heavy recurve crossbow constructed from flexible basalt laths, its rotary magazine reinforced with volcanic bronze."""
c_repl = """Mihae clutched the warm pendant against her chest, her dark eyes shining with deep emotion. "Thank you, Lord Riser. I will channel the hearth's warmth so no comrade falls."

Beside her, Shuriya bowed low, gripping her new cinder-flail with reverent pride, while Mira ran her fingers along the smooth, ash-tempered staff. "We will not let your fire dim, my Lord," Mira murmured softly, her twin sisters Ni and Li nodding eagerly behind her as they strapped on their runic speed bands.

Next, Riser addressed the specialized marksmen. For Burent, a heavy recurve crossbow constructed from flexible basalt laths, its rotary magazine reinforced with volcanic bronze."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 15)

# ==============================================================================
# Chapter 16: Karlamine and Siris Toast
# ==============================================================================
p, c = load_ch(16)
c_target = """The feast continued long into the late hours, filled with laughter, military toasts, and the clinking of heavy silver tankards."""
c_repl = """As the elder lords roared over their roasted wyvern platters, Karlamine and Siris approached Riser's high seat. Karlamine held a slender chalice of spiced pomegranate wine, while Siris raised a heavy pewter tankard.

"To the vanguard, my King," Karlamine said softly, her grey eyes reflecting the warm hearthfire with quiet, fierce devotion. "Wherever your boots tread in the mortal realm, my blade will carve the road."

Siris grinned, clinking her tankard against Riser's silver goblet with a solid, metallic ring. "And mine will break whoever stands in your way."

Riser drank with them, feeling the genuine, earned loyalty binding his inner circle. The feast continued long into the late hours, filled with laughter, military toasts, and the clinking of heavy silver tankards."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 16)

# ==============================================================================
# Chapter 23: Sona Blush and Intellect Praise
# ==============================================================================
p, c = load_ch(23)
c_target = """"Resigned," Sona declared, looking up to meet his eyes. "A masterclass in space control, Lord Riser. You didn't merely react to my maneuvers; you anticipated every branch of my opening book three moves before I committed."

"Tactics win battles, Sona; logistics and tempo win wars," Riser replied smoothly, gathering his captured pawns."""
c_repl = """"Resigned," Sona declared, looking up to meet his eyes. "A masterclass in space control, Lord Riser. You didn't merely react to my maneuvers; you anticipated every branch of my opening book three moves before I committed."

"You play with exceptional precision, Sona," Riser replied softly, leaning back into his chair with a genuine, admiring smile. "Most noble heirs rely on flashy bloodline magic. You possess an analytical clarity that will make House Sitri formidable for centuries. It is an honor to test my mind against yours."

Sona blinked, caught off guard by the sincere, unvarnished praise. A delicate, rosy blush touched her high cheekbones behind her silver-framed glasses before she cleared her throat, quickly regaining her composure.

"Tactics win battles, Sona; logistics and tempo win wars," Riser continued smoothly, gathering his captured pawns."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 23)

# ==============================================================================
# Chapter 27: Akeno Rain Touch & Warm Solar Pulse
# ==============================================================================
p, c = load_ch(27)
c_target = """He reached out and tapped the brass clasp of her parasol with a pale finger.

"Accept both halves of your soul, Akeno. Or remain a broken priestess playing dress-up in an old schoolhouse."

He turned away, walking past her into the gathering dusk."""
c_repl = """He reached out, his fingers lightly brushing her chilled hand as he tapped the brass clasp of her parasol. A gentle, soothing pulse of warm solar heat flowed from his touch, sinking into her cold knuckles and melting the icy tension that had gripped her fingers.

Akeno's breath hitched at the sudden, unexpected warmth.

"Accept both halves of your soul, Akeno," Riser murmured softly, his amber eyes holding hers in the quiet rain. "Or remain a broken priestess playing dress-up in an old schoolhouse."

He turned away, walking past her into the gathering dusk."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 27)

# ==============================================================================
# Chapter 55: Destruction Spheres Absorption
# ==============================================================================
p, c = load_ch(55)
c_target = """He raised his right palm, channeling the second slot of the Crucible to meet the crimson barrage.

Rias trembled, the crimson Destruction aura around her fists flickering erratically."""
c_repl = """He raised his right palm, channeling the second slot of the Crucible to meet the crimson barrage.

As the six compressed spheres of Destruction slammed into his palm in rapid succession, the alchemical intake core rotated with fierce, screaming velocity. The entropic decay of the Bael bloodline met the immovable thermodynamics of the phoenix hearth. Streams of black-red static coiled around Riser's forearms, but they did not corrode his flesh; they were stripped of their chaotic momentum, cooling into harmless crimson sparks that dissipated into the turf.

Rias trembled, the crimson Destruction aura around her fists flickering erratically."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 55)

# ==============================================================================
# Chapter 56: Duplicate Sternum Release
# ==============================================================================
p, c = load_ch(56)
c_target = """Riser stood up smoothly, releasing his hold on her sternum, stepping back two paces to give her room to breathe.

He withdrew his hand from her sternum, stepping back with the quiet discipline of a warrior whose mind was already on the next phase."""
c_repl = """Riser stood up smoothly, releasing his hold on her sternum, stepping back two paces with the quiet discipline of a warrior whose mind was already on the next phase."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 56)

# ==============================================================================
# Chapter 71: Trim duplicate setup after break
# ==============================================================================
p, c = load_ch(71)
dup_setup = """The Primordial Ember hovered between them, a solitary grain of blinding solar fire that held the mass of an entire world.

As Riser stared at the tiny speck of light, he could feel its gravitational pull tugging at the spiritual core in his chest. The five chambers of the Nirvana Crucible were spinning with frantic velocity, their intake valves straining to draw the foreign frequency inward. It was not demonic energy; it was stellar authority—the pure, thermodynamic principle of perpetual creation and destruction that governed the cosmos before the dawn of gods.

"Take it," the ancient lord commanded, his deep voice echoing across the frozen crater. "Let us see if the anvil breaks."

Riser did not hesitate.

He closed his fingers around the ember, and the universe collapsed into a single point of absolute, searing agony.

The pain was beyond anything his physical vessel had ever endured."""

smooth_continuation = """The agony that followed was beyond anything his physical vessel had ever endured."""
if dup_setup in c:
    c = c.replace(dup_setup, smooth_continuation)
    print("  [✓] Ch 71 duplicate setup removed.")
save_ch(p, c, 71)

# ==============================================================================
# Chapter 78: Clean merge of soul-chains shattering and Karlamine report
# ==============================================================================
p, c = load_ch(78)
parts = c.split("\n\n\n")
if len(parts) >= 2:
    part1 = parts[0]
    part2 = parts[1]
    
    # In part 1, keep up to soul-chains shattering in borderland
    # Find where eyes open in part 1
    cutoff_idx = part1.find("His eyes snapped open.")
    if cutoff_idx != -1:
        part1_clean = part1[:cutoff_idx].strip()
    else:
        part1_clean = part1.strip()
    
    # In part 2, connect into the physical awakening on the dais and the full report
    p2_start_idx = part2.find("When he opened his physical eyes on the basalt dais")
    if p2_start_idx != -1:
        p2_clean = part2[p2_start_idx:].strip()
    else:
        p2_clean = part2.strip()
    
    merged_78 = part1_clean + "\n\n" + """The shattering of the generational soul-chains was not merely a personal liberation; it was the cleansing of a five-hundred-year-old family curse.

As the glittering cinders of the broken shackles dissolved into the borderland void, Riser felt the heavy, dense ceiling that had capped his demonic development simply vanish. His spiritual meridians, once constricted like silt-choked pipes, widened into broad, rushing rivers of liquid fire and pure demonic authority. The dense, crushing pressure that radiated from his core was no longer that of an upper-tier noble; it was the terrifying, gravitational presence of a true Satan-class entity.

""" + p2_clean
    c = merged_78
save_ch(p, c, 78)

# ==============================================================================
# Chapter 85: Add Ember-Sight to 5-chamber list
# ==============================================================================
p, c = load_ch(85)
c_target = "The five chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding caloric density; *Energy Absorption* anchored his internal pressure against the earth; *Ash Extraction* reinforced his skeletal lattice; and *Conceptual Resonance* tuned his aura to the primordial authority of the Sun."
c_repl = "The five chambers harmonized into a single, seamless vortex: *Flame Tempering* supplied unyielding caloric density; *Energy Absorption* anchored his internal pressure against the earth; *Ember-Sight* mapped the energetic geometry; *Ash Extraction* reinforced his skeletal lattice; and *Conceptual Resonance* tuned his aura to the primordial authority of the Sun."
c = c.replace(c_target, c_repl)
save_ch(p, c, 85)

# ==============================================================================
# Chapter 87: Prop consistency (viola case)
# ==============================================================================
p, c = load_ch(87)
c = c.replace("leather violin case", "leather viola case")
c = c.replace("violin case", "viola case")
save_ch(p, c, 87)

# ==============================================================================
# Chapter 92: Remove extra quote glitch
# ==============================================================================
p, c = load_ch(92)
c = c.replace('Every one of us would follow your banner into the mouth of hell itself." "The perimeter is silent.', 'Every one of us would follow your banner into the mouth of hell itself." She paused, her voice steady with military precision. "The perimeter is silent.')
save_ch(p, c, 92)

# ==============================================================================
# Chapters 98, 99 & 100: Venue & Flow Polish
# ==============================================================================
p, c = load_ch(99)
# Trim static re-intro and flow directly from Ch 98 wolves plunging in
old_99_start = """Inside Kuoh Academy's grand gymnasium, the political tension had reached a razor's edge.

Representatives of the Three Factions sat around the triangular mahogany conference table beneath the vaulted wooden rafters. Sirzechs Lucifer, flanked by Grayfia Lucifuge, radiated a calm, dormant authority that held the room in check; Seraph Michael, accompanied by his high-ranking angelic guard, glowed with serene, celestial radiance; and Governor-General Azazel leaned back in his leather chair, a crooked smirk on his stubbled face as he twirled a gold fountain pen between his fingers.

Along the elevated perimeter balconies, the noble retinues stood in silent, watchful vigilance. In the Gremory box, Rias, Akeno, Kiba, and Koneko monitored the floor. In the Sitri box, Sona and Tsubaki kept their hands resting near their water-ward catalysts. And in the premier sovereign balcony on the eastern wall, House Phenex stood like a wall of bronze and steel—Karlamine, Siris, Xuelan, and Isla surrounding Ravel Phenex and Asia Argento, with Yubelluna standing at the balustrade.

Suddenly, the ambient temperature inside the hall plummeted sixty degrees in three seconds."""

new_99_start = """The instant the four colossal wolf silhouettes plunged through the emerald dimensional rift, Kuoh Academy's grand auditorium transformed into an arctic abbatoir.

The ambient temperature inside the vast stone hall plummeted sixty degrees in the span of a single heartbeat. High above the polished granite floor, the vaulted stone ceiling shuddered as gale-force winds of screaming Niflheim frost battered the protective runic wards. Representatives of the Three Factions leaped to their feet in unified alarm—Sirzechs Lucifer's crimson aura flaring into a protective mantle around Grayfia, Seraph Michael drawing his holy gold broadsword, and Azazel dropping his trademark smirk as light-spears ignited in his palms.

Along the elevated premier balcony on the eastern wall, the Phenex retinue held their ground with rigid, iron composure. Karlamine's hand rested on the pommel of her Uruz-tempered *Solar Edge*, Siris braced her meteoric greatsword against the stone parapet, and Xuelan and Isla stepped in front of Ravel and Asia, their eyes fixed on the predators below."""

c = c.replace(old_99_start, new_99_start)
c = c.replace("grand gymnasium", "grand auditorium")
c = c.replace("gymnasium floor", "auditorium floor")
c = c.replace("gymnasium", "auditorium")
c = c.replace("hardwood floor", "polished granite floor")
c = c.replace("wooden bleachers", "tiered stone risers")
c = c.replace("vaulted wooden rafters", "vaulted stone ceiling")
save_ch(p, c, 99)

p, c = load_ch(100)
c = c.replace("The entire gymnasium fell into stunned, breathless silence", "The entire grand auditorium fell into stunned, breathless silence")
c = c.replace("gymnasium floor", "auditorium floor")
c = c.replace("gymnasium", "auditorium")
c = c.replace("rafters of the auditorium", "vaulted stone ceiling of the auditorium")
save_ch(p, c, 100)

# ==============================================================================
# Chapter 102: Slot 4 -> Slot 5
# ==============================================================================
p, c = load_ch(102)
c = c.replace("The *Conceptual Resonance* of Slot 4", "The *Conceptual Resonance* of Slot 5")
save_ch(p, c, 102)

# ==============================================================================
# Chapter 120: Mihae, Ni & Li in Forward Camp
# ==============================================================================
p, c = load_ch(120)
c_target = """\"Lord Riser is alone at the pass,\" Yubelluna pointed out, her dark eyes flashing with suppressed anxiety.

\"He is not alone,\" Ravel replied firmly, turning toward the tent flap where Karlamine, Siris, and Isla stood in full battle gear."""
c_repl = """\"Lord Riser is alone at the pass,\" Yubelluna pointed out, her dark eyes flashing with suppressed anxiety.

At the side tables of the command tent, Mihae was methodically corking ceramic flasks of concentrated thermal draughts, distributing them to the twin scouts, Ni and Li. "The mist will leach stamina from your bones," Mihae warned softly, her healing sun-pendant glowing warmly against her chest. "Keep these against your tunics."

"We'll patrol twice as fast to stay warm, Lady Mihae," Li promised with a sharp, synchronized nod from her sister as they secured their speed bands.

"He is not alone," Ravel replied firmly, turning toward the tent flap where Karlamine, Siris, and Isla stood in full battle gear."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 120)

# ==============================================================================
# Chapter 122: Isla & Karlamine Camaraderie at Bridge Parapet
# ==============================================================================
p, c = load_ch(122)
c_target = """Isla took a slow sip from her canteen, wiping her mouth with the back of her leather sleeve. "Let them read their old scrolls, Knight Karlamine. It makes them much easier to break.\""""
c_repl = """Isla rested the heavy lower rim of her basalt kite shield against the bridge parapet, looking down at the dented holy steel scattered across the flagstones. 

"Months ago," Isla confessed softly, her voice carrying a rare, vulnerable tremor, "when Lord Riser first forged this shield in the Kuoh workshop and told me I was his iron bulwark... I wondered if a quiet Rook like me truly belonged beside you and Siris. You two have centuries of martial bloodlines."

Karlamine paused, turning to face the younger girl. She reached out and placed a firm, leather-clad hand on Isla's armored shoulder, her grey eyes warm with genuine respect. "Lineage is meaningless in the crucible, Isla. Our King did not give you that basalt shield because of your family name; he gave it to you because your spine does not bend under pressure. Today, twelve holy blades charged this narrow bridge. If your footing had slipped by half an inch, the entire eastern flank would have crumbled. You are an iron Rook of House Phenex. Never doubt that."

Isla blinked, a quiet, luminous smile breaking across her usually stoic face as she took a slow sip from her canteen. "Thank you, Knight Karlamine. Let them read their old scrolls. It makes them much easier to break.\""""
c = c.replace(c_target, c_repl)
save_ch(p, c, 122)

# ==============================================================================
# Chapter 125: Ravel & Karlamine shared pride & concern
# ==============================================================================
p, c = load_ch(125)
c_target = """"Lord Riser's furnace does not merely oppose holy power," Ravel murmured, her eyes shining with quiet pride. "It consumes the form and leaves only the base mineral. Pack this slag into the sample cases. The elders in the Phenex capital will want to see what happens when the holy relics of Heaven meet the anvil of the Phoenix.\""""
c_repl = """"Lord Riser's furnace does not merely oppose holy power," Ravel murmured, her eyes shining with quiet pride. "It consumes the form and leaves only the base mineral. Pack this slag into the sample cases. The elders in the Phenex capital will want to see what happens when the holy relics of Heaven meet the anvil of the Phoenix."

Karlamine stood beside the young strategist, her gaze drifting upward toward the towering mountain pass where sudden, rhythmic shockwaves were shaking the bedrock beneath their boots. Far above the misty treeline, flashes of gold and iridescent spear-light lit the overcast sky like trapped lightning.

"The Hero Faction leader wields True Longinus," Karlamine said softly, her hand tightening over the wire-wrapped pommel of her rapier with quiet concern. "The spear that pierced the Creator."

"It pierced a dying mortal vessel," Ravel replied with fierce, unwavering conviction, though her fingers trembled ever so slightly as she adjusted her tactical slate. "Our brother commands the perpetual furnace of the sun. Cao Cao believes he is fighting a devil king; he will discover he is attempting to extinguish a star." Karlamine smiled faintly, their shared devotion an unspoken bond forged in the same fire."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 125)

# ==============================================================================
# Chapter 136: Playful carriage teasing about Sona
# ==============================================================================
p, c = load_ch(136)
c_target = """"They look at us with hope, Brother," Ravel noted softly.

"Hope is an expensive currency, Ravel," Riser replied, his eyes focused on the tournament colosseum rising in the distance like an iron mountain."""
c_repl = """"They look at us with hope, Brother," Ravel noted softly.

She turned her gaze back inside the carriage, her blue eyes gleaming with an amused, mischievous glint as she tilted her head toward Riser. "Speaking of hope... I couldn't help but notice the way Lady Sona looked at you during the council recess, Brother. She spent three quarters of the break reviewing education ledgers, yet her eyes drifted toward your chair every time you adjusted your mantle. For someone who prides herself on icy, clinical detachment, her breathing was remarkably uneven."

Riser offered a faint, dry smirk, looking up from his military dispatches. "Sona evaluates allies through the lens of strategic efficiency, Ravel."

"Efficiency does not make a Sitri heir blush behind her spectacles," Ravel teased, smoothing her silk skirts with a satisfied hum. "Though if you intend to drag the entire Underworld forward by its collar, having the sharpest intellect in the Sitri clan looking at you like that is rather advantageous."

"Hope is an expensive currency, Ravel," Riser replied, his eyes returning to the tournament colosseum rising in the distance like an iron mountain."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 136)

# ==============================================================================
# Chapter 140: Firing Gallery Praise & Burent Blush
# ==============================================================================
p, c = load_ch(140)
c_target = """"Zero recoil, Lord Riser," Burent replied, standing at rigid attention. "The cold-iron frame absorbs the kinetic discharge before it reaches the grip, and the rotary feed is flawless. I emptied forty bolts in three seconds without a single jam."

"Good," Riser said, nodding once. "Zephyrdor's poison hounds rely on swarm tactics."""
c_repl = """"Zero recoil, Lord Riser," Burent replied, standing at rigid attention. "The cold-iron frame absorbs the kinetic discharge before it reaches the grip, and the rotary feed is flawless. I emptied forty bolts in three seconds without a single jam."

Riser stepped forward, resting a warm, heavy hand on Burent's leather-clad shoulder. His amber eyes held hers with genuine, unreserved pride. "You've trained relentlessly for this, Burent. Your focus, trigger discipline, and spatial awareness surpass any noble marksman in the Pillar registries. You and Marion have turned perimeter defense into high art."

A deep, vivid blush swept across Burent's cheeks at her King's personal praise. Her throat tightened, her breath hitching before she bowed her head in profound gratitude. "Thank you, Lord Riser... I will never let your banner fall while I have a bolt in my hands."

Beside the workbench, Marion adjusted the tension on her wire spools, a rare, fond smile gracing her lips as she dipped a respectful curtsy.

"Good," Riser said, nodding once. "Zephyrdor's poison hounds rely on swarm tactics."""
c = c.replace(c_target, c_repl)
save_ch(p, c, 140)

print("\nAll remaining V2 micro-patches processed.")
