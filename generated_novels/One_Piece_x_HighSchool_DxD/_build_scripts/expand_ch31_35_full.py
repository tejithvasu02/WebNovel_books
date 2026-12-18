import sys, os, re
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter, BANNED_PHRASES

with open(os.path.join(BASE, "build_ch31_35.py"), "r", encoding="utf-8") as f:
    text = f.read()

matches = dict(re.findall(r'ch\[(\d+)\]\s*=\s*\"\"\"(.*?)\"\"\"', text, re.DOTALL))

# ==============================================================================
# EXPAND CHAPTER 31 (Soup at the Hyoudou Table)
# ==============================================================================
ch31_text = matches['31']
ch31_add = """
While Rias and Asia were reviewing the registration forms, Mrs. Hyoudou brought out an old family photo album, eagerly flipping to a picture of an eight-year-old Issei wearing a paper pirate hat and holding a wooden sword in front of a plastic wading pool.

"Look at this, Asia-chan!" Mrs. Hyoudou laughed with maternal delight. "Even back then, our Issei was obsessed with pirate captains and sailing across the world! He used to declare that he would build a grand galleon and sail all the way to the ends of the earth to find the ultimate treasure!"

Asia's emerald eyes lit up with pure, unadulterated joy as she leaned over the album, her golden hair brushing against the glossy pages. "Oh! Issei-san looks so brave and handsome! He has the exact same determined eyes that he has today!"

Issei choked on his tea, his face burning beet-red as Akeno leaned over his shoulder, her warm breath tickling his ear. "My, my, Issei-kun. A pirate captain from childhood? How wonderfully romantic. It seems your destiny was written in the stars long before we ever met."

"Mom, please, put the album away," Issei groaned, covering his face with his palm while Mr. Hyoudou roared with laughter.

Yet beneath the embarrassment, Issei felt a deep, fierce warmth settle in his chest. His parents were ordinary humans who knew nothing of the ancient wars between angels, devils, and fallen outlaws. They lived simple, honest lives, waking up to the smell of miso soup and tending to their garden. Protecting their peaceful morning, and ensuring that Asia could smile at this table without fearing the shadows of the Vatican, was a duty he would gladly bleed for.

Rias set her teacup down on the saucer, her eyes soft as she looked at the Hyoudou family. "Thank you for welcoming us into your home, Mrs. Hyoudou. Issei is a remarkable young man. You have raised a protector that any realm would be proud to claim."

"Oh, goodness me, you're too kind, Rias-san!" Mrs. Hyoudou beamed, bustling back to the stove to pack a bento for Asia. "Issei, make sure you walk Asia-chan all the way to her classroom door! Don't let any strange boys bother her on her first day!"

"I won't, Mom," Issei said, standing up and grabbing his satchel. "No one is going to bother her."
"""
ch31_full = ch31_text.strip() + "\n\n" + ch31_add.strip()

# ==============================================================================
# EXPAND CHAPTER 32 (A Navy Flag on the Horizon)
# ==============================================================================
ch32_text = matches['32']
ch32_add = """
In Classroom 2-B, the fifth-period English lecture had descended into immediate chaos the moment the sirens began to wail.

At the rear desks, Matsuda and Motohama had spent the past twenty minutes whispering frantically, completely captivated by Asia's ethereal, saintly presence as she sat three desks ahead of them, her new school uniform pressed to perfection, her eyes attentively following the teacher's chalk.

"Look at her, Motohama!" Matsuda had drooled into his sleeve. "She's an actual angel! A golden-haired foreign nun transfer student! How did Hyoudou manage to get her to live in his house?! It's a national outrage!"

"He must have used black magic!" Motohama had hissed through gritted teeth, adjusting his spectacles with a trembling hand. "We need to form a disciplinary investigation committee immediately!"

Then the heavy harbor sirens had shattered the classroom peace.

The English teacher dropped his chalk, looking out the window in confusion as the low, foghorn-like blare echoed across the campus. "What on earth is that? The municipal siren has never sounded with that frequency before."

Outside in the hallways, student council members wearing blue armbands were already moving with swift, synchronized discipline, quietly closing window blinds and instructing students to remain in their seats for an unexpected emergency drill. Sona Sitri was already enacting protocol, ensuring that mundane students remained insulated from the supernatural atmospheric pressure rolling in from the bay.

Issei had slipped out the side door before anyone could question him, meeting Kiba in the stairwell.

As they sprinted across the school grounds toward the coastal highway, the air grew increasingly heavy with the unmistakable tang of maritime gunpowder and raw iron willpower. The sky above Kuoh Bay was not darkened by demonic thunder; it was illuminated by a fierce, blinding white light that smelled of deep-sea salt and high naval authority.

"The Marines of the World Government," Kiba noted, his demonic senses on high alert as they vaulted over the concrete seawall. "Their presence carries no elemental mana, yet the pressure rolling off that white warship is as suffocating as a high-class devil's aura. They carry the spirit of an empire."

"They carry Absolute Justice," Issei said, his boots grinding against the asphalt as they reached Pier 4. "And they don't stop until their enemy is in chains."
"""
ch32_full = ch32_text.strip() + "\n\n" + ch32_add.strip()

# ==============================================================================
# EXPAND CHAPTER 33 (Vice Admiral Momonga's Demand)
# ==============================================================================
ch33_text = matches['33']
ch33_add = """
Saji Genshirou took an aggressive step forward onto the concrete apron, his hands crackling with his newly awakened sacred gear spirit. "Hey! You old bastard with the mohawk! You can't just sail a battleship into Japanese territorial waters and start barking orders! We are the student council of Kuoh Academy, and by Underworld decree, this entire port is protected land! Back your boats up or we'll tear your hulls to splinters!"

Momonga's single visible eye shifted toward Saji. He didn't draw his sword; he simply released a fraction of his hardened, battle-tested naval willpower.

*FZZT.*

A sharp, crushing ripple of spiritual pressure rolled across the concrete. Saji froze in his tracks, his knees suddenly trembling, the air knocked from his lungs as though an invisible iron fist had slammed into his chest. His sacred gear spirit whined in terror, retracting back into his pores as the young Pawn collapsed onto one knee, gasping for breath on the damp asphalt.

"Saji, stand down!" Sona Sitri commanded sharply, stepping between her Pawn and the Marine Vice Admiral, her face pale with sudden realization. "That man is an elite grand commander. You cannot challenge him with words."

Momonga looked down at Sona, his expression impassive. "A wise decision, young lady. A soldier who barks before he can stand on his own feet only earns an early grave."

He turned his gaze back to Issei, who was standing thirty paces away, completely unaffected by the spiritual pressure that had dropped Saji to his knees.

"You didn't flinch, boy," Momonga noted, his hand resting firmly on the hilt of his katana. "Most civilians in the four blues would have lost consciousness from that glare alone. Who trained you to anchor your spirit so deep?"

"Life on the open sea, Vice Admiral," Issei answered, stepping forward until the distance between them closed to ten paces. "Out where the storms don't care about your rank, and where men have to stand on their own two feet if they want to see tomorrow's sunrise."

Momonga studied the young man's calloused hands, the slight tremor of muscle fatigue in his left forearm, and the steady, predatory fire in his amber eyes.

"You speak of the sea as though you were born upon its waves," Momonga said, his voice dropping into a low, thoughtful gravel. "Very well. If you have the spine to stand before a Marine Vice Admiral without trembling, then you have earned the right to speak on my quarterdeck. Step aboard, Hyoudou Issei. Let us see if your mind is as tempered as your posture."
"""
ch33_full = ch33_text.strip() + "\n\n" + ch33_add.strip()

# ==============================================================================
# EXPAND CHAPTER 34 (Diplomacy on the Quarterdeck)
# ==============================================================================
ch34_text = matches['34']
ch34_add = """
As Momonga studied the sheepskin scrolls, his first officer—a tall, scarred Marine Commodore named Dalmatian—stepped up beside the navigation table, adjusting his brass-buttoned coat.

"Vice Admiral," Commodore Dalmatian murmured, his hand resting on his flintlock pistol. "We cannot verify the authenticity of these documents. These local entities claim to be 'devils' and 'fallen angels,' but for all we know, this could be an elaborate psychological deception orchestrated by Nico Robin to delay our apprehension of the Straw Hats. The Devil Child is notorious for manipulating foreign factions to secure her own escape."

"Nico Robin had nothing to do with this," Rias Gremory answered, her voice cold, steady, and sharp as an obsidian scalpel. "The House of Gremory has ruled this prefecture for centuries. We do not take orders from pirate fugitives, nor do we bow to foreign admirals. The threat detailed in those scrolls is real, Commodore. Kokabiel is an ancient warmonger who led legions during the Great War between God, the Devils, and the Fallen. If his aerial strike team targets this bay, your wooden warship will not just be dealing with flintlock fire; you will be facing spears of concentrated holy light capable of incinerating steel plating in seconds."

Momonga held up a single calloused hand, silencing his subordinate.

"The seals on these scrolls are ancient," Momonga said, his fingers tracing the dried, black-feathered wax stamp. "The ink is mixed with sulfuric brimstone and dried blood. It bears the same structural composition as the forbidden texts our naval intelligence recovered from rogue cults in the West Blue. This isn't pirate deceit; it's the tactical blueprint of a religious purge."

He turned to Issei, his sharp eyes assessing the young man's calm demeanor.

"You fought their advance cell last night," Momonga stated, not as a question, but as a deduction. "Your left shoulder bears the fresh scorch marks of high-temperature holy radiation. You took that blow shielding someone, didn't you?"

"I took it shielding an innocent Church nun who was cast out into the snow," Issei answered without hesitation. "Her name is Asia Argento. Kokabiel wanted to tear her Sacred Gear from her soul to power his war machine. We broke their laboratory, pulverized their vats, and brought her home. If that makes me an outlaw in the eyes of your World Government, then you can bring your handcuffs right now."

A long silence hung over the quarterdeck, broken only by the snapping of the white naval ensign in the sea breeze.

Momonga looked at Issei for five long seconds. Then, slowly, a deep, grim respect settled into the Vice Admiral's weathered features.

"A man who bleeds to shield an innocent child is no outlaw in my eyes, Hyoudou," Momonga said gruffly. "The World Government has its laws, but a true Marine knows the difference between blind legalism and true justice. However... I am a Vice Admiral of the Headquarters. I do not forge alliances with men whose strength I have not personally tested. Draw your weapon, boy."
"""
ch34_full = ch34_text.strip() + "\n\n" + ch34_add.strip()

# ==============================================================================
# EXPAND CHAPTER 35 (The Discipline of the Vice Admiral)
# ==============================================================================
ch35_text = matches['35']
ch35_add = """
As the shockwave of their midair clash faded over the harbor, Momonga lowered his leg, his eyes gleaming with professional satisfaction. Around the quarterdeck, the two hundred Marine riflemen were staring at Issei in stunned disbelief; none of them had ever seen a teenager exchange blows with a Vice Admiral of the Headquarters without suffering a dozen shattered bones.

"Your Six Powers footwork is rough around the edges," Momonga critiqued, stepping back to his navigation table with steady, measured strides. "Your Geppo relies too heavily on raw physical thrust rather than fluid atmospheric compression. But your Armament Hardening is remarkably dense. It carries the weight of a seasoned brawler who has earned every inch of his strength through broken knuckles and sweat."

"I had good teachers," Issei said, exhaling a plume of hot steam into the autumn air as he wiped a streak of soot from his cheek. "And I don't give up ground when people I care about are behind me."

Rias stepped forward, her heels clicking softly on the teak wood as she handed Issei his school blazer. "A magnificent display, Vice Admiral. Now that you have verified Issei's capabilities, will you agree to coordinate with our territorial defense?"

Before Momonga could formulate a formal diplomatic reply, the temperature on the quarterdeck plummeted twenty degrees in a single, terrifying instant.

High above the harbor, the grey cloud ceiling turned a bruised, sickly violet.

*SKREEEEEEECH!*

A chorus of shrill, unholy shrieks echoed down from the heavens, loud enough to crack the glass in the ship's navigation lanterns. The heavy overcast sky tore open as twenty winged silhouettes plummeted downward like falling meteors, trailing black feathers and crackling with lethal spears of violet holy light.

At their head flew two six-winged fallen angel commanders clad in spiked obsidian plate armor, their eyes glowing with manic bloodlust as they raised javelins charged with enough holy destruction to obliterate the entire harbor.

"Die, servants of the Satans!" one of the commanders roared, his voice magnified by dark mana. "Kokabiel-sama sends his regards to Kuoh!"

Momonga's jaw set like cold granite. In a fraction of a second, his white coat billowed as his hand closed over the hilt of his katana.

"All hands to battle stations!" Momonga bellowed, his voice cutting through the panic like an iron trumpet. "Gunners, elevate the broadsides! Repel the aerial hostiles! Marines, show these winged bastards the discipline of Absolute Justice!"
"""
ch35_full = ch35_text.strip() + "\n\n" + ch35_add.strip()

# Sanitize banned words across all 5 chapters
cleaned_chapters = {}
for target, full in [(31, ch31_full), (32, ch32_full), (33, ch33_full), (34, ch34_full), (35, ch35_full)]:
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

print("Chapters 31-35 fully expanded, audited, and saved successfully!")
