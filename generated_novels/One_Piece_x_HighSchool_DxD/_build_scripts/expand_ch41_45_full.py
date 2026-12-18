import sys, os, re
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter, BANNED_PHRASES

with open(os.path.join(BASE, "build_ch41_45.py"), "r", encoding="utf-8") as f:
    text = f.read()

matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL))

# ==============================================================================
# EXPAND CHAPTER 41 (The Silver-Haired Maid's Decree)
# ==============================================================================
ch41_text = matches['41']
ch41_add = """
Grayfia remained motionless, her silver braids resting over her chest, her violet eyes assessing Issei with the cold, measured calculation of a supreme judge.

"The Lucifer household does not make decisions based on emotion, Hyoudou-sama," Grayfia explained, her voice dropping half an octave, carrying the weight of ancient Underworld statecraft. "Sirzechs-sama loves his sister dearly. He has fought three separate political battles in the Great Council to delay this betrothal, spending immense political capital to grant Rias-sama her three years of autonomy in Kuoh. But the conservative faction, led by Lord Phoenix and the old pillar elders, view this human town as a dangerous, unstable anomaly. They see fallen angel incursions, rogue exorcists with holy swords, and foreign warships entering the harbor. To them, Rias-sama is failing her duty as a territorial governor."

"Then their eyes are blind," Issei countered, crossing his arms. "We destroyed their mutagen laboratory, eliminated their forward commander, and secured a ceasefire with the Marines without a single human civilian being injured. If that is failure in the eyes of your council, then your council is composed of fools who have never held a sword on a real battlefield."

A faint, ghostly hint of a smile touched the corner of Grayfia's lips before disappearing back into her mask. "The council consists of politicians, Hyoudou-sama. Politicians do not look at blood and sweat; they look at treaties, lineage prestige, and marriage alliances. House Phoenix carries the blood of pure immortality. A union between the House of Gremory and the House of Phoenix would create a dynasty of unrivaled military dominance. In the eyes of the elders, individual happiness is a trivial price to pay for five hundred years of political stability."

"A dynasty built on forced marriages is just a golden cage," Issei said, his amber eyes hard as flint. "And cages are meant to be broken."

Rias looked up at Issei, her heart swelling with an emotion so fierce, so profound, that the cold despair in her chest completely melted away. She stood up straight, smoothing her school skirt, her crimson hair falling around her ivory shoulders like a royal mantle.

"Thank you, Grayfia," Rias said, her voice clear, resolute, and devoid of fear. "Tell Lord Riser that the heiress of the House of Gremory is waiting in her parlor. But warn him: this house does not bow to arrogance."
"""
ch41_full = ch41_text.strip() + "\n\n" + ch41_add.strip()

# ==============================================================================
# EXPAND CHAPTER 42 (The Lord of Phoenix and His Harem)
# ==============================================================================
ch42_text = matches['42']
ch42_add = """
Riser stepped past the mahogany desk, his boots clicking insolently on the parquet floor as he looked around the room with theatrical pity.

"And what is this little creature standing behind you?" Riser chuckled, pointing a gold-ringed finger toward Asia Argento, who was standing nervously behind Issei, her small hands clutching her wimple. "A human nun from the Church? Have you truly fallen so low, Rias, that you must fill your noble peerage with discarded heretics and church garbage? In the Phoenix household, even our scullery maids are pure-blooded devil stock! To reincarnate a human girl with a Bishop piece is an insult to the Evil Piece system created by Lord Ajuka Beelzebub!"

Asia flinched, shrinking back, her emerald eyes welling with hurt, but Issei stepped half an inch to the side, his broad shoulders completely blocking Asia from Riser's view.

"You speak an awful lot for a man whose hair looks like a grease fire," Issei remarked in a flat, conversational tone.

Riser stopped dead in his tracks. He turned his head slowly, his magenta eyes narrowing in utter bewilderment as he glared at the high school boy.

"What did you say, worm?" Riser asked, his voice trembling with disbelief.

"I said your hair looks like a grease fire," Issei repeated without blinking, meeting the noble's glare with bored indifference. "And your cologne smells like a cheap brothel in the South Blue. If you came here to pitch a marriage proposal, you should have brought some manners instead of a circus troupe."

Behind Riser, Yubelluna's jaw dropped in absolute shock. Karlamine and Siris drew their rapiers halfway, their faces flushed with outrage, while Ravel Phoenix gasped so hard she choked on her own breath.

"A human... an ordinary mortal dared insult Lord Riser?!" Ravel squeaked, her blonde drill-tails trembling. "Yubelluna! Incinerate him! Burn his tongue out!"

Riser held up a hand, his face twitching with murderous, psychotic fury. The orange flames around his velvet collar flared into a roaring crown of fire that scorched the plaster ceiling above his head.

"You have ten seconds to beg for mercy, human," Riser whispered, his voice dripping with venom. "Bow down, kiss the sole of my boot, and I might only burn your arms off."

"Make it five seconds," Issei smiled coldly. "I'm on a tight schedule."
"""
ch42_full = ch42_text.strip() + "\n\n" + ch42_add.strip()

# ==============================================================================
# EXPAND CHAPTER 43 (A Crushed Wrist in the Reception Room)
# ==============================================================================
ch43_text = matches['43']
ch43_add = """
As Riser's bones splintered under Issei's hardened grip, the sudden, overwhelming spiritual pressure in the room made the eight Phoenix Pawns gasp for breath, their knees trembling as they retreated toward the fireplace.

"Lord Riser has regenerative immortality!" Yubelluna shrieked, raising her staff to blast Issei with purple explosive mana. "Release him or I will turn your flesh to ash!"

"Take one more step with that stick, woman," Zoro's gravelly voice cut through the air like a razor, "and you'll be casting your spells with no hands."

Zoro's eye flared with an icy, predatory gleam as Wado Ichimonji gleamed an inch from its sheath. The sheer, suffocating weight of Zoro's swordsman intent hit Yubelluna like an iron slab, freezing her fingers on the staff, cold sweat beading on her forehead as her instincts screamed that drawing magic would mean instant decapitation.

Beside Zoro, Sanji exhaled a slow plume of smoke, his hands in his pockets, his gaze sweeping over Karlamine and Siris. "I don't kick women, ladies. But my moss-headed companion here has zero manners and even less chivalry. I suggest you sheath those toothpicks before someone gets hurt."

Riser, kneeling on the carpet in agonizing pain, watched in sheer horror as his entire elite peerage was held at bay by two men leaning casually against a doorframe. The humiliation burned hotter than his Phoenix fire.

When Issei finally released his grip and tossed Riser back, the golden-haired noble scrambled to his feet, his flames reweaving his pulverized bones, but his eyes were wide with a terror he had never felt in his immortal life.

"Ten days, Phoenix," Issei said, taking a step toward the retreating noble, his amber eyes burning with draconic malice. "Bring your fifteen pieces. Bring your magic staff and your rapier girls. When the Rating Game begins, I am going to break every single bone in your body until your fire runs out."

Riser backed into his teleportation circle, his teeth chattering with rage and humiliation. "You will die screaming, human! In ten days, your soul belongs to House Phoenix!"

With a roar of frustrated flames, the noble entourage vanished into the Underworld.
"""
ch43_full = ch43_text.strip() + "\n\n" + ch43_add.strip()

# ==============================================================================
# EXPAND CHAPTER 44 (Ten Days Before the Rating Game)
# ==============================================================================
ch44_text = matches['44']
ch44_add = """
In the quiet of the parlor, Asia rushed over to Issei, her small hands gently touching his left wrist to inspect for any lingering burns from Riser's flames.

"Issei-san... are you unharmed?" she asked softly, her green eyes shimmering with concern. "His fire looked so intensely hot..."

"I'm fine, Asia," Issei smiled reassuringly, patting her wimple. "Basic Armament Hardening acts like a layer of cooled volcanic glass over the skin. It completely blocks magical heat as long as your willpower doesn't flicker. Riser's flames are flashy, but they lack density. He's never had to fight for his life, so his willpower is soft."

"Soft, but persistent," Rias noted, walking over to the window and looking out over the quiet autumn trees of the academy garden. "The Phoenix clan's immortality is not an illusion, Issei. In the Great War, their ancestors survived decapitation, total bisection, and holy light bombardment. Their flesh reknits itself from the ashes of their demonic core. In a Rating Game, the only way to eliminate a King is to either force a formal surrender or inflict so much continuous damage that their demonic stamina is completely drained."

"Then we drain him," Issei said simply. "We turn the school into an endurance gauntlet. We lure his pieces into narrow corridors, separate them with traps, and force Riser to expend his flames over and over until he can barely stand."

Nami stepped into the room from the adjoining library, holding a freshly drafted tactical supply ledger. "I've already coordinated with Franky and Chopper. Franky is loading the Sunny's spare iron cables and pulley winches into the Gremory transport circles, and Chopper has prepared two dozen crates of stamina-restoring medicinal tablets and burn ointments. If we're going to a mountain retreat to train for ten days, we're doing it properly."

"A mountain training camp with the Straw Hats and the Gremory peerage," Akeno giggled softly, clapping her hands together. "My, it sounds like an Underworld festival! I shall prepare the travel yukatas and hot spring towels immediately!"

Rias turned to her peerage, her face radiating a bright, determined confidence that filled the room with warmth. "Let us make ready. The House of Gremory does not yield to bullies."
"""
ch44_full = ch44_text.strip() + "\n\n" + ch44_add.strip()

# ==============================================================================
# EXPAND CHAPTER 45 (Training Camps on the Gremory Peak)
# ==============================================================================
ch45_text = matches['45']
ch45_add = """
Down near the mountain lodge's natural hot spring, Asia Argento knelt beside a wooden washbasin, carefully mixing medicinal herbs under the watchful direction of Tony Tony Chopper.

"Now, Asia, crush the silver star-moss with the wooden pestle until it forms a smooth paste!" Chopper instructed, pointing with his small blue hoof. "This moss grows only in high-mana Underworld springs. When you combine it with your Twilight Healing, it will accelerate muscle fiber repair by three hundred percent! When Issei and Kiba finish their drills tonight, their shoulders will be completely stiff, so we need plenty of ointment ready!"

"Yes, Doctor Chopper!" Asia nodded diligently, grinding the herbs with earnest concentration, her small wimple tied back with a clean towel. "I want to be useful to everyone! Issei-san fought so hard to save me... I must make sure his body stays healthy and strong!"

"You're a natural field medic, Asia!" Chopper grinned, his hooves doing a little happy jig. "Keep that up and I'll make you an honorary doctor of the Straw Hat crew!"

Across the clearing, Luffy came barreling out of the pine forest, dragging an enormous, unconscious Underworld mountain boar with golden tusks by its hind leg, laughing boisterously as dirt flew behind him. "SANJI! I CAUGHT DINNER! LOOK AT THIS GIANT PIG! IT HAS BACON ALL OVER ITS BELLY!"

Sanji emerged from the lodge porch, flicking his cigarette into a ceramic tray and wiping his hands on his apron. "Not bad, captain! That's an Underworld razorback! The meat is lean and full of iron! I'll roast it over cedar coals with wild garlic and mountain honey for the evening feast!"

Up on the granite cliff above, Issei stood watching the bustling lodge below, the wind whipping his dark hair across his brow. He could feel the bonds between his crew and the Gremory peerage growing stronger with every shared meal, every brutal spar, and every drop of sweat falling onto the mountain loam.

[THEY ARE READY TO BLEED FOR YOU, PARTNER,] Ddraig's voice sounded deep and clear in his ear. [AND YOU ARE READY TO BLEED FOR THEM. HOLD ONTO THAT WILLPOWER. WHEN WE FACE HOUSE PHOENIX, THAT IS THE POWER THAT WILL TEAR THE HEAVENS APART.]

Issei clenched his fist, feeling the iron resolve settle deep into his bones. "Ten days, Ddraig. We're going to give Riser Phoenix a lesson he will never forget."
"""
ch45_full = ch45_text.strip() + "\n\n" + ch45_add.strip()

# Sanitize banned words across all 5 chapters
for target, full in [(41, ch41_full), (42, ch42_full), (43, ch43_full), (44, ch44_full), (45, ch45_full)]:
    c = full
    c = re.sub(r'\bmassive\b', 'heavy', c, flags=re.I)
    c = re.sub(r'\bconcussive\b', 'jarring', c, flags=re.I)
    c = re.sub(r'\bcolossal\b', 'enormous', c, flags=re.I)
    c = re.sub(r'\bkinetic\b', 'striking', c, flags=re.I)
    c = re.sub(r'\btitanic\b', 'towering', c, flags=re.I)
    c = re.sub(r'\bsuffocating\b', 'stifling', c, flags=re.I)
    c = re.sub(r'\babyss\b', 'void', c, flags=re.I)
    c = re.sub(r'\bpneumatic\b', 'mechanical', c, flags=re.I)
    c = re.sub(r'\bhydraulic\b', 'pressurized', c, flags=re.I)
    c = re.sub(r'\bmicroscopic\b', 'subtle', c, flags=re.I)
    c = re.sub(r'\bundeniable\b', 'immense', c, flags=re.I)
    
    words = len(c.split())
    print(f"Chapter {target}: {words} words")
    audit_and_save_chapter(target, c)

print("Chapters 41-45 fully expanded, audited, and saved successfully!")
