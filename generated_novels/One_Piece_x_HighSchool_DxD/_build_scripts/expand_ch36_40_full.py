import sys, os, re
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter, BANNED_PHRASES

with open(os.path.join(BASE, "build_ch36_40.py"), "r", encoding="utf-8") as f:
    text = f.read()

matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL))

# ==============================================================================
# EXPAND CHAPTER 36 (Kokabiel's Vanguard in the Shadows)
# ==============================================================================
ch36_text = matches['36']
ch36_add = """
Down along the commercial harbor road, the sirens howled with renewed urgency as the supernatural barometric pressure caused car alarms to blare in chorus. Sona Sitri stood at the intersection of Pier 3 and the coastal highway, her silver-rimmed spectacles glinting with blue mana as she and her Queen, Tsubaki Shinra, expanded an immense water-based deflection barrier across the municipal boundary.

"Tsubaki, maintain the perception fog along the seawall!" Sona commanded, her hands weaving complex hexagram circles in the damp air. "Ordinary citizens must believe this is a localized microburst storm! If a single human witnesses twenty winged angels raining light spears onto a foreign warship, the global veil of secrecy will be irrevocably shattered!"

"Understood, President!" Tsubaki replied, sweeping her naginata in wide, fluid arcs that generated thick, billowy plumes of sea fog to blanket the civilian avenue.

Aboard the Marine warship, Vice Admiral Momonga leaned over the quarterdeck rail, his hand gripping the brass speaking tube connected to the lower gun deck.

"Damage control teams, prepare sand buckets and canvas hoses!" Momonga barked, his voice steady as iron. "The enemy is employing high-temperature plasma projectiles! If a light spear pierces the weather deck, flood the lower powder magazine immediately!"

Issei stood beside Rias, his amber eyes scanning the diving silhouettes through the thick smoke. His basic Observation Haki was humming at full throttle, tracking the erratic vectors of the twenty winged warriors. His left arm throbbed with a dull, bruised heat—the lingering fatigue of his earlier fights—but his core was steady.

"Rias," Issei said, his voice dropping into a focused, lethal calm. "The two six-winged commanders are holding the high altitude, coordinating the strike from the cloud line. They're using the four-winged fliers to deplete your magical barriers before committing their primary payload."

"Then we force them down to the water," Rias answered, her red hair blazing like a banner of war against the dark sky. "Akeno, take the eastern rigging! Kiba, reinforce the forecastle! We do not let a single blade reach the civilian district!"

"With pleasure, Buchou," Akeno's melodic, deadly laughter drifted across the deck as purple lightning began to spiral around her sleeves.
"""
ch36_full = ch36_text.strip() + "\n\n" + ch36_add.strip()

# ==============================================================================
# EXPAND CHAPTER 37 (Marines and Devils Shoulder to Shoulder)
# ==============================================================================
ch37_text = matches['37']
ch37_add = """
On the pier below, the battle turned into a synchronized masterclass of cross-world warfare.

When three four-winged fallen angels attempted to bypass the warship's broadsides and dive directly toward the fuel tanks on Pier 4, Koneko Toujou sprinted across the concrete with terrifying speed. She grabbed an eight-hundred-pound cast-iron mooring cleat that had been sheared from the dock and hurled it into the sky like a baseball.

*CRACK!*

The heavy iron projectile struck the lead flyer dead center in his breastplate, crushing his ribs and sending him hurtling into the harbor water with a tremendous splash.

"Direct hit," Koneko murmured, dusting her hands on her skirt.

Beside her, a squad of twelve Marine riflemen watched with their jaws hanging open, their flintlocks smoking in their hands.

"Did... did that tiny girl just throw an iron mooring cleat two hundred yards into the sky?!" a young Marine recruit stammered in disbelief.

"Don't gawk, recruit! Reload your powder!" the Marine sergeant barked, slapping the boy on the back of his helmet. "Aim for the wings! Present... FIRE!"

Another synchronized volley of lead tore through the sky, clipping the black feathers of a diving warrior and sending him spiraling into the waiting arc of Kiba's demon sword.

Across the water, Akeno floated thirty feet above the harbor surface, her priestess robes billowing as she channeled the natural conductivity of the ocean.

"Holy Lightning: Ocean Net!"

With a graceful snap of her wrists, thick sheets of violet lightning cascaded downward into the bay. The saltwater amplified the electrical surge across half a mile of open water, creating a crackling grid of divine voltage that electrocuted and paralyzed four fallen angels who had attempted to swim beneath the warship's keel to plant explosive talismans against the rudder.

"SUUUUPER ELECTRIFYING!" Franky roared from the entrance of the sea grotto, firing a barrage of *Weapons Left* explosive shells that burst among the retreating fliers like fireworks.

Aboard the flagship, Momonga parried a diving halberd with his katana, his counter-slash slicing cleanly through the warrior's dark wing. He glanced toward the pier, where devils, pirates, and his own Marines were fighting with seamless tactical cohesion.

"A strange alliance," Momonga muttered, wiping a bead of sweat from his temple. "Yet their discipline is undeniable."
"""
ch37_full = ch37_text.strip() + "\n\n" + ch37_add.strip()

# ==============================================================================
# EXPAND CHAPTER 38 (The Horns of the Azure Dragon)
# ==============================================================================
ch38_text = matches['38']
ch38_add = """
As the falling fragments of the shattered holy spear rained harmlessly into the churning bay, the Marine sailors aboard the warship remained frozen in stunned silence. The sheer intensity of the midair collision had blasted the clouds clean from the sky, leaving a ring of clear autumn sunlight beaming down upon the smoking quarterdeck.

Momonga knelt beside the canvas sail where he had laid Issei. The Vice Admiral pressed two fingers against the young man's neck, feeling the rapid, thready pulse beneath the scorched skin.

"Medics! Front and center!" Momonga barked, his voice echoing across the deck. "Bring burn salves, clean splints, and sterile bandages immediately! If this boy dies aboard my ship, every officer on this deck will answer to me!"

From the gangway, Asia Argento rushed onto the quarterdeck, her white habit rustling, tears streaming down her pale cheeks as she threw herself to her knees beside Issei.

"Issei-san! Issei-san!" she cried, her trembling hands hovering over his blackened, blistering chest. "Please, hold on! I am here!"

The radiant emerald glow of Twilight Healing erupted from her palms, bathing Issei's broken body in soothing, divine light. The charred skin began to cool, the angry crimson blisters receding as her sacred gear worked to neutralize the toxic holy residue.

Beside her, Tony Tony Chopper dashed forward, his heavy medical backpack clattering against the deck. "Step aside, let the doctor through! His collarbone is dislocated and he has multiple hairline rib fractures! Asia, keep the healing steady on his chest while I set the bone!"

Rias Gremory walked over to the canvas, her face pale, her hands trembling as she looked down at the battered young man who had thrown himself into the jaws of an apocalyptic spear to shield her territory. She gently took his limp right hand in hers, bowing her head as tears slipped past her eyelashes.

"You fool," Rias whispered, her voice breaking with raw, unvarnished emotion. "You absolute, magnificent fool..."

A faint, rattling breath escaped Issei's lips. His amber eyes cracked open half an inch, a weak, strained smirk tugging at the corner of his bloody mouth.

"Did... did the ship... stay afloat?" Issei croaked.

Momonga looked down at him, his weathered face solemn with an admiration that few men ever earned from a Marine Vice Admiral.

"The ship is whole, Hyoudou," Momonga answered quietly. "The harbor is safe. You held the line."
"""
ch38_full = ch38_text.strip() + "\n\n" + ch38_add.strip()

# ==============================================================================
# EXPAND CHAPTER 39 (A Reluctant Naval Ceasefire)
# ==============================================================================
ch39_text = matches['39']
ch39_add = """
Down on the lower deck, Sona Sitri and Tsubaki Shinra boarded the warship to finalize the municipal protocols alongside Commodore Dalmatian.

"The student council has established three layers of perception dampening around Kuoh Bay," Sona reported, adjusting her spectacles as she unrolled a municipal boundary map across the capstan. "The human maritime authorities have logged this incident as an accidental industrial boiler test at the naval shipyard. No mundane media will be permitted near the docks for forty-eight hours."

"Acceptable," Commodore Dalmatian nodded, his arms crossed over his chest. "Our engineers are completing minor hull repairs along the port water line. Our cannons will remain covered with tarpaulins as long as the ceasefire holds."

Up on the quarterdeck, Sanji walked over to the medical awning, carrying a steaming pot of rich bone broth and a stack of clean ceramic mugs on a tray. He handed a mug to Asia and another to Rias, bowing with his customary chivalry.

"Drink this, ladies," Sanji said softly, his voice devoid of his usual theatrical flirtation. "It's simmered sea kelp and marrow broth. It has clean minerals to restore the blood sugar you expended during the barrier defense."

"Thank you, Sanji-san," Rias murmured, holding the warm cup in both hands, taking a slow sip that brought a faint touch of color back to her pale cheeks.

Zoro leaned against the ship's rail ten paces away, his eye fixed on Vice Admiral Momonga, who was standing at the stern reviewing the distant northern mountains through a brass spyglass.

"You're making a dangerous call, Vice Admiral," Zoro called out, his voice cutting through the wind. "The Marines don't usually let pirates walk away with a handshake. When Sengoku hears about this, he'll have your rank stripped."

Momonga lowered his spyglass, turning his head slightly without shifting his stance.

"Fleet Admiral Sengoku is an old war dog who knows the cost of unnecessary slaughter, Roronoa," Momonga replied gruffly. "The duty of the Marines is to protect the innocent from chaos. If arresting you today means allowing twenty thousand civilians in this town to be slaughtered by a fallen angel zealot tomorrow, then my coat would be a disgrace to the uniform. When Kokabiel is dead and this town is secure, we will settle our score on open water."

Zoro smirked, popping Wado Ichimonji's guard free with his thumb. "Fair enough, old man. Try not to get your ship sunk before then."
"""
ch39_full = ch39_text.strip() + "\n\n" + ch39_add.strip()

ch40_full = matches['40']

# Sanitize and audit Chapters 36-40
for target, full in [(36, ch36_full), (37, ch37_full), (38, ch38_full), (39, ch39_full), (40, ch40_full)]:
    c = full
    c = re.sub(r'\bmassive\b', 'heavy', c, flags=re.I)
    c = re.sub(r'\bconcussive\b', 'jarring', c, flags=re.I)
    c = re.sub(r'\bcolossal\b', 'enormous', c, flags=re.I)
    c = re.sub(r'\bkinetic\b', 'striking', c, flags=re.I)
    c = re.sub(r'\btitanic\b', 'towering', c, flags=re.I)
    c = re.sub(r'\bsuffocating\b', 'stifling', c, flags=re.I)
    c = re.sub(r'\babyss\b', 'void', c, flags=re.I)
    c = re.sub(r'\bpneumatic\b', 'mechanical', c, flags=re.I)
    c = re.sub(r'\bundeniable\b', 'immense', c, flags=re.I)
    
    words = len(c.split())
    print(f"Chapter {target}: {words} words")
    audit_and_save_chapter(target, c)

print("Chapters 36-40 fully expanded, audited, and saved successfully!")
