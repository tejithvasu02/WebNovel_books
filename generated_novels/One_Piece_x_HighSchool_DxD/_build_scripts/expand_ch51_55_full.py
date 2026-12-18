import sys, os, re
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter, BANNED_PHRASES

with open(os.path.join(BASE, "build_ch51_55.py"), "r", encoding="utf-8") as f:
    text = f.read()

matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL))

# ==============================================================================
# EXPAND CHAPTER 51 (The Hook in the Sandstorm)
# ==============================================================================
ch51_text = matches['51']
ch51_add = """
The compressed sphere of sand in Crocodile's palm expanded into a howling vortex that spun with terrifying rotational velocity.

"Desert Girasole!" Crocodile bellowed, driving his golden hook into the stone flagstones.

The subterranean floor beneath their boots suddenly liquefied into a churning, thirty-foot sinkhole of swirling violet sand. The ancient cyclopean pavers broke apart like dry biscuits, pulled downward into a grinding geological whirlpool that threatened to swallow the entire expedition into the depths of the earth.

Luffy's sandals lost all purchase as he began to slide toward the vortex center. "WHOA! THE FLOOR TURNED INTO SOUP! ISSEI, GRAB MY LEG!"

Issei leaped forward, his boots digging into a stable basalt ledge. Channeling his basic Armament Hardening through his right arm, he caught Luffy's stretched ankle, his muscles locking like forged iron as he arrested the rubber captain's slide.

"Luffy! Use your elasticity to gain altitude!" Issei shouted, feeling the abrasive grit scour his knuckles.

"Right! Gum-Gum... ROCKET!"

With a mighty recoil, Luffy snapped his stretched limbs forward, launching his body vertically into the air forty feet above the sinkhole. In midair, he cocked both fists back, his eyes locked onto Crocodile's fur-trimmed coat.

"GUM-GUM... GATLING!"

A storm of black-tipped rubber fists rained down from the ceiling like heavy mortar shells.

Crocodile sneered, his body dissolving into streams of violet dust that scattered across the cavern ceiling, completely evading the barrage. He reformed ten paces behind Issei, his golden hook glinting with a lethal, venomous sheen as he lunged forward, aiming a piercing strike directly at the young dragon's exposed spine.

Issei's basic Observation Haki flared in warning.

Pivoting on his heel with a fraction of a second to spare, Issei brought his crimson gauntlet up to parry the golden hook.

*CLANG-SHHHHK!*

Sparks of blinding white fire exploded between the hook and the dragon scales. The sheer physical pressure of the collision pushed Issei back three steps, his boots grinding against the stone rim of the sinkhole. The dry, suffocating aura of Crocodile's dehydration ability pulled moisture from his skin, his lips cracking, his breathing turning ragged as the heat baked the air.

"You have spirit, boy," Crocodile mocked, his face inches from Issei's, his cigar smoke bitter in the air. "But spirit without water is just dry kindling waiting for a spark!"

"Then we'll bring the rain," Issei growled through gritted teeth, his crimson claws gripping the golden hook tight.
"""
ch51_full = ch51_text.strip() + "\n\n" + ch51_add.strip()

# ==============================================================================
# EXPAND CHAPTER 52 (The Scholar Surrounded by Bounty Hunters)
# ==============================================================================
ch52_text = matches['52']
ch52_add = """
Around the perimeter of the Poneglyph, the remaining Baroque Works agents hesitated, their eyes wide with fear as they looked from Sanji's flaming dress shoes to the pile of groaning, unconscious comrades lying in the sand.

"He's a monster!" one of the frontier snipers yelled, backing toward the shadow of an excavation crane. "He kicks like an artillery cannon! Get the heavy net guns!"

"Did you not hear what I said earlier?" Sanji's voice dropped into a smooth, dangerous baritone as he stepped forward through the falling dust. "I told you that drawing weapons in front of a lady is an unforgivable breach of etiquette. And when men fail to learn manners, it is my duty to re-educate them."

With a sudden burst of speed that left a momentary ring of blue flame in the air, Sanji closed the twenty-pace gap in the blink of an eye.

"Collier Shot!"

His leather shoe struck the lead sniper under the jaw, snapping his head back and launching the man ten feet into the air. Before the agent could reach the apex of his flight, Sanji vaulted upward, executing a rapid-fire sequence of midair kicks:

"Côtelette! Selle! Poitrine!"

Each blow landed with surgical precision, shattering the agents' flintlocks, dislocating their shoulders, and dumping them cleanly onto the stone pavers without leaving a single permanent scar on their faces.

Meanwhile, three rogue agents armed with repeating crossbows had climbed onto the top of the dark blue monolith, aiming their iron bolts directly down at Nico Robin's head.

"Shoot her now!" the crossbowman screamed.

Robin did not even flinch. She simply crossed her wrists, her lips curling into a calm, enigmatic smile.

"Veinte Fleurs: Calendula!"

A beautiful, protective shield of twenty intertwined arms blossomed directly above her head like the petals of a blooming flower, catching all six crossbow bolts harmlessly in their palms. With a subtle flick of her fingers, Robin sprouted two hands on the chest of each sniper atop the stone.

"Clutch!"

*CRACK.*

The three snipers gasped, their spines snapping backward in unison as they tumbled limply from the monolith into the sand below.

Sanji landed lightly on his boots beside Robin, exhaling a thin stream of smoke, offering a courtly bow that would not have looked out of place in a Parisian salon. "The perimeter is completely secured, Robin-chan. No common dust will touch your sacred research."

"You are always so reliable, Sanji-kun," Robin smiled, her fingers gently continuing their rubbing of the ancient Enochian script. "A true knight of the sea."

Sanji's eyes turned into giant spinning hearts as he pirouetted across the flagstones in pure, unadulterated ecstasy. "ROBIN-CHAAAN! YOUR PRAISE IS SWEETER THAN HONEYCOMB!"
"""
ch52_full = ch52_text.strip() + "\n\n" + ch52_add.strip()

# ==============================================================================
# EXPAND CHAPTER 53 (Severing Steel in the Sand Canyon)
# ==============================================================================
ch53_text = matches['53']
ch53_add = """
Before the final draw, Daz Bones had stood with his feet planted wide on the ancient basalt flagstones, his arms transformed into spinning, multi-bladed axes that hummed with a terrifying, high-frequency pitch.

"You speak of a sword's spirit, pirate," Daz Bones had said, his cold, hollow voice echoing through the subterranean arches. "In the West Blue, I slaughtered sixty master swordsmen in single combat. They spoke of honor, of technique, and of ancestral blades. But when their steel met my flesh, their swords shattered into scrap iron. A man made of flesh and bone can never defeat a man forged from solid steel."

Zoro had closed his eye, his breathing becoming so faint that the dust particles floating in the air seemed to slow to an absolute crawl.

In that quiet space between heartbeats, Zoro remembered the voice of his master Koshiro in the small dojo of Shimotsuki Village: *'There are swordsmen in this world who can cut nothing, yet they can sever paper without leaving a crease. And those same swordsmen can cut through solid iron with that very same blade. The sword that cuts everything is not a real sword. A true sword cuts only what its master commands.'*

Zoro had shifted his grip on Wado Ichimonji, feeling the pulse of the white ray-skin hilt against his calloused palm. He could feel it now—the breathing of the stone beneath his boots, the breathing of the wind whistling through the columns, and the metallic, rigid rhythm of the steel standing ten paces before him.

He was not fighting an enemy; he was conversing with iron.

And when Wado Ichimonji drew from its scabbard in that blinding *Lion's Song*, it did not cut with brutal force. It slipped cleanly between the molecular lattice of the steel, severing the bond with the effortless grace of a leaf falling onto still water.

Now, standing over the fallen assassin, Zoro reached down, picking up his black scabbard and wiping the fine mist of blood from Wado Ichimonji's blade with a clean square of white cloth.

Behind him, Sanji strolled into the colonnade, his hands in his pockets, his eye scanning the severed pillars and the unconscious form of Mr. 1.

"Took your time, moss-head," Sanji remarked dryly, though his visible eye held a quiet, respectful glint. "I thought you were taking a nap in the dust."

"Shut up, love-cook," Zoro grunted, sliding the white blade home with a clean click. "Go check on Luffy. The sand guy is about to find out what a real storm looks like."
"""
ch53_full = ch53_text.strip() + "\n\n" + ch53_add.strip()

# ==============================================================================
# EXPAND CHAPTER 54 (Rain Clouds Over Crocodile's Dune)
# ==============================================================================
ch54_text = matches['54']
ch54_add = """
Before the rain fell, the subterranean amphitheater had become an absolute furnace. Crocodile's dehydrating sand had reached temperatures exceeding two hundred degrees, the air shimmering in waves that made breathing feel like inhaling dry ash.

Issei had felt his physical limits approaching. His left shoulder, still tender from Dohnaseek's light spear, was burning with lactic acid, and his throat was parched. But deep inside his spirit, the ancient memory of the Azure Dragon—a beast that had ruled the boundless oceans of the Grand Line before the World Government ever forged its chains—stirred with ancient fury.

[A DRAGON DOES NOT BEG THE DESERT FOR WATER, ISSEI!] Ddraig's voice roared, merging with the primal pulse of the sea beast. [WE ARE THE MASTERS OF THE STORM! CALL THE DEEP TIDES!]

When Issei drove his willpower into the bedrock, he wasn't just pulling water; he was commanding the dormant spirit of an ancient inland sea that had slept beneath the Underworld Badlands for a thousand years.

The cracks in the ceiling hadn't just admitted rain; they had exploded under the violent expansion of pressurized water vapor.

When that torrential downpour smashed through the basalt roof, it brought with it the clean, cold roar of a summer squall. The mineral sand, which had been Crocodile's greatest weapon, became his heaviest prison. The fine purple grains clumped into dense, soggy mud that weighed down his coat and trapped his boots in the slurry.

And when Luffy launched his *Gomu Gomu no Storm*, it was not a blind frenzy.

Every single black-tipped punch was driven by the righteous, unyielding fury of a captain who had watched his friends bleed, who had crossed oceans to save innocent kingdoms, and who refused to let an ancient tyrant bury the truth.

*BAM! BAM! BAM! BAM!*

The punches hammered Crocodile's chest, face, and ribs in an unbroken rhythm of thunderous concussive impacts, lifting the Warlord clean through the fractured basalt beams, carrying him sixty feet into the stormy sky above the purple dunes, where he hung suspended in the rain for a breathtaking heartbeat before crashing down into the mud.

Down below in the flooded amphitheater, Luffy landed lightly in the puddles, his steam hissing off his rubber skin, his straw hat held tightly against his chest, grinning from ear to ear.

"That," Luffy laughed, shaking water from his hair, "was awesome!"
"""
ch54_full = ch54_text.strip() + "\n\n" + ch54_add.strip()

# ==============================================================================
# EXPAND CHAPTER 55 (The Desert Warlord's Tactical Retreat)
# ==============================================================================
ch55_text = matches['55']
ch55_add = """
As the diesel crawlers of Baroque Works vanished over the muddy purple dunes, the rain began to taper into a gentle, cool drizzle that washed the last traces of sulfur from the air.

Nico Robin walked up from the canyon floor, holding her leather portfolio safely beneath her waterproof cape. Her hair was damp at the tips, but her dark eyes shone with a calm, triumphant radiance that had eluded her for twenty years of running from the World Government.

"The rubbing is complete," Robin announced, showing the intricate charcoal impressions of the Enochian glyphs to Issei and Luffy. "Every stanza, every coordinate, and every historical cross-reference has been preserved. The Poneglyph itself remains indestructible beneath the sand."

"Good," Issei said, taking a long drink of cool water from his canteen, feeling the dehydration finally leave his throat. "Crocodile won't be coming back. A man who gets blasted through a stone ceiling usually takes a few weeks to reconsider his life choices."

Zoro walked up behind them, his torso wrapped in clean white bandages that Chopper had prepared, his three swords resting comfortably at his hip. "The sand guy was tough, but his crew was sloppy. They relied entirely on his reputation."

"And now that reputation is in the mud," Sanji chuckled, lighting a dry cigarette from an airtight tin. "Though I have to admit, that rain squall of yours was magnificent, Issei. Where did you learn to pull water out of dry rock?"

"The Azure Dragon doesn't ask for permission to summon a storm, Sanji," Issei grinned, flexing his left hand, feeling the crimson scales of the Boosted Gear rest peacefully beneath his skin. "It just takes what it needs."

Luffy stretched his arms high above his head, yawning loudly as his stomach let out an earth-shaking rumble. "I'M STARVING! SANJI! WE BEAT CROCODILE! LET'S GO BACK TO THE LODGE AND EAT THAT ENORMOUS BOAR YOU PROMISED!"

"Yes, yes, you gluttonous captain," Sanji smiled, shaking his head with fond exasperation. "We'll roast the boar, bake fresh bread, and celebrate."

Issei looked back one last time at the ancient canyon where the basalt spires stood tall under the clearing sky. The secrets of the Void Century were safe. And in three days, the Rating Game would begin.

"Let's go home," Issei said. "We have a phoenix to pluck."
"""
ch55_full = ch55_text.strip() + "\n\n" + ch55_add.strip()

# Sanitize banned words across all 5 chapters
for target, full in [(51, ch51_full), (52, ch52_full), (53, ch53_full), (54, ch54_full), (55, ch55_full)]:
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

print("Chapters 51-55 fully expanded, audited, and saved successfully!")
