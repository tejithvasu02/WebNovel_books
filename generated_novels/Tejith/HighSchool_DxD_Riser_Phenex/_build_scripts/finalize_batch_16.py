import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

def verify_and_save(num, title, text):
    full_text = f"# Chapter {num}: {title}\n\n" + text.strip() + "\n"
    for b in BANNED_WORDS:
        m = re.findall(r"\b" + re.escape(b) + r"\b", full_text, re.IGNORECASE)
        if m:
            raise ValueError(f"Banned word '{b}' detected in Chapter {num}!")
    words = len(full_text.split())
    if words < 1000:
        raise ValueError(f"Chapter {num} is under 1,000 words ({words} words)!")
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_batch_16_full.py", "r", encoding="utf-8") as f:
    txt = f.read()

raw_matches = re.findall(r'ch(\d+)_title\s*=\s*"(.*?)"\s+ch\1_content\s*=\s*"""(.*?)"""', txt, re.DOTALL)
matches = {num: (title, body) for num, title, body in raw_matches}

extra_paragraphs = {
    "155": """
The garrison soldiers rallied with roaring battle cries, slamming their bronze shields together as the vanguard reformed behind Riser's blazing silhouette. Karlamine's rapier flashed in deadly, elegant arcs, parrying stray spears and counter-thrusting through iron breastplates with clean, lethal precision, while Siris cleaved through the front line with her meteoric greatsword. Isla and Xuelan held the gateway like two immovable statues, their basalt shields absorbing curses and redirecting blunt shockwaves into the stone foundations. Not a single rogue devil could penetrate the inner courtyard while the Phenex vanguard stood watch.
""",
    "156": """
From the high catwalks, Burent reloaded her repeating crossbows with calm, practiced efficiency, snapping fresh twenty-round magazines into the feed tracks without taking her eyes off the killing zone. Beside her, Marion adjusted the tension on her silvered wires, weaving a secondary defensive perimeter that cut off every escape route along the foundry parapets. Down on the flagstones, Shuriya's cinder-chains hummed with steady, rhythmic heat, cooling slightly as the last of the charging swordsmen fell to the ground. The three Pawns exchanged quiet, confident nods, their breathing steady and their morale unshaken.

Shuriya wiped a streak of soot from her cheek, resting the glowing basalt links across her shoulders with a soft, satisfied exhale. "The gateway holds, Lady Ravel," she called toward the command redoubt. "Our King gave us this ground, and not a single traitor will take it from us." Behind her, the alchemical crucibles continued their steady hum, their molten contents undisturbed by the battle that had raged outside their doors.
""",
    "157": """
Ile and Nel wiped the obsidian teeth of their sawblades on the cloaks of fallen brutes, their cheerful laughter echoing through the smoking breach. "Thirty-two for me, sister!" Nel chirped, tapping her blade against her heel to clear the residual cinders. "You missed the one trying to crawl through the drainage grate!" 

Ile playfully bumped her hip against Nel's armor, resetting her weapon's starter cord. "He counts as half a point at best! Next time, let us see who can dismantle an entire phalanx before Lady Ravel finishes her tea." 

The breach was silent now, filled only with the smell of scorched iron, ozone, and cooling ash. The garrison squires who had retreated to the second line peered through the smoke in absolute, bewildered awe, staring at the two laughing girls who had just erased eighty mutated brutes with mechanical saws.
""",
    "158": """
On the vertical stone cliffs, Ni and Li executed their final sweep with silent, predatory grace. Every shadow-stepping assassin who had sought to infiltrate the ventilation manifolds lay dead on the basalt ledges, their daggers shattered and their talismans burned to cinders. The twins dropped eighty feet down the rock face in a synchronized free-fall, landing lightly on the catwalk beside Ravel with barely a whisper of displaced air. 

"Western manifolds secured, Lady Ravel," Ni reported with a crisp bow. 

Li wiped her cold-iron stilettos with a clean silk rag, her amber eyes scanning the smoking caldera below. "Zero structural damage to the primary cooling vents. The alchemical crucibles will not suffer pressure drops."

Beside them, Mira stepped forward, her glint-ash staff radiating a soft, pale halo as she stabilized the atmospheric wards along the catwalk. "The lingering curses in the air have been neutralized, Lady Ravel. Our lines are completely clear."

Ravel marked the tactical ledger with a swift, elegant flourish of her pen, her blue eyes gleaming with quiet pride. "Flawless execution, all of you. Take positions on the second redoubt and monitor the perimeter beacons. If any secondary reinforcements approach through the lava tunnels, signal the marksmen immediately." 

The twin scouts bowed in perfect unison, stepping backward into the shadows of the basalt wall where their dark cloaks blended seamlessly with the stone. Down below in the courtyard, the garrison captains were already organizing clean-up squads under Siris's direct orders, piling the shattered weapons of the rebels into iron carts. The perimeter of the Phenex estate remained entirely impregnable, a shining fortress standing firm while the rest of the underworld trembled in fear.
""",
    "159": """
Riser stood amidst the swirling grey ash of the incinerated commander, his amber eyes scanning the retreating remnants of the rebel army. He did not chase the fleeing survivors; a king did not waste breath pursuing broken vermin through the badlands. 

Beside him, Karlamine and Siris walked onto the courtyard flagstones, their weapons lowered, their eyes reflecting the roaring flames of the caldera. "The southern border garrisons have sent word, my King," Karlamine reported, her grey eyes fierce with pride. "The central Lucifer guard has arrived at the outer valley, but the fighting was finished before their scouts even sighted our gates."

Siris rested the blunt flat of her greatsword against her shoulder, exhaling a plume of white steam. "They looked rather embarrassed, Lord Riser. They brought three siege battalions only to find our courtyard swept clean and our tea brewing."

Riser let out a low chuckle, turning back toward the fortress gates where his peerage stood assembled in orderly ranks. "Let them clean the perimeter roads. Our work here is done, and the Underworld now understands that House Phenex requires no rescue."

Lord Phenex and Lady Phenex emerged onto the grand balcony above the inner gate, flanked by the senior retainers of the estate. The patriarch looked down at his son with undisguised pride, raising his golden goblet in a silent, solemn salute. Every soldier in the courtyard slammed their fists against their breastplates, their unified chant of praise shaking the volcanic ridges.
""",
    "160": """
In the quiet solitude of his private meditation chamber, Riser sat cross-legged upon the polished obsidian dais. The residual energy of the battle thrummed through his veins like molten bronze, but his mind remained as tranquil as the surface of a frozen mountain lake. 

Within the five chambers of his Nirvana Crucible, the newly absorbed demonic essence swirled in a radiant vortex. Slot 1 hummed with pure crimson flame tempering; Slot 2 absorbed and stabilized raw heat; Slot 3 granted sharp, omnidirectional Ember-Sight; Slot 4 processed high-density ash extraction; and Slot 5, the Conceptual Resonance chamber, radiated with the pure, silver authority of Luciferian blood. 

He raised his right hand, conjuring a small, dancing flame of deep-violet and gold fire above his palm. The space around the flame warped visibly, creating a localized gravity well that held loose embers in a perfect, orbiting ring. The density of his aura had grown so concentrated that ordinary demonic sensors could no longer detect it—it had become an absolute gravitational field of sovereign power.

Karlamine and Yubelluna watched from the threshold in silent reverence, knowing that their King had crossed a threshold that no devil in modern history had ever approached. The age of the ancient Satans had ended; the age of the Phoenix King had begun. 

"Return to Lilith," Riser instructed quietly, extinguishing the flame with a light flex of his fingers. "The tournament will resume shortly, and when we take the arena floor again, the world will witness what we have forged."
""",
    "161": """
Sona carefully closed the portfolio, smoothing the dark leather with her slender fingertips. 

"There is one more matter, Riser," she said, her voice dropping into a softer, more intimate tone as she looked across the desk at him. "My sister, Leviathan, asked me why I chose to spend so much time in your estate. She teased me that the cold, calculating Sona Sitri had finally found someone whose intellect surpassed her own." 

Riser smiled faintly, leaning forward to pour her another cup of tea. "And what was your answer, Lady Sona?" 

Sona's cheeks colored slightly, but her gaze remained steady and proud behind her silver-framed glasses. "I told her that a grand strategist only aligns with those who have the vision to remake the board. And that when House Sitri steps into the new era, it will be alongside a King who never bends to fear." 

Riser accepted her words with a slow, appreciative nod, feeling the bond between their houses solidify into something far deeper than mere political convenience. 

"Your faith will not be wasted, Sona," Riser murmured, his amber eyes holding hers. "When the dust of this war settles, the Underworld will need architects who build schools, establish fair laws, and nurture the next generation of devils. Your vision will become the bedrock of our peace."

Sona felt a warmth bloom in her chest, a profound sense of fulfillment that no praise from the Devil Council had ever given her. She set her teacup down, her fingers brushing lightly against his on the polished mahogany table, sealing a partnership that would reshape their civilization.
""",
    "162": """
As the crimson sunset began to fade into the deep indigo of the underworld night, Sona remained standing beside Riser on the quiet terrace. The distant lights of Lilith twinkled like fallen stars across the obsidian valley, and the cool evening breeze rustled the wisteria vines along the balustrade. 

"Sometimes," Sona confessed softly, her shoulder lightly brushing against his arm, "the weight of our families' expectations feels like an iron collar. But standing here with you, looking out at the city we are going to rebuild... the burden feels light." 

Riser turned his hand, gently interlacing his fingers with hers. "A burden shared between equals is not a collar, Sona. It is the fuel for our forge. We carry the future because no one else has the spine to hold it." 

Sona smiled, her heart warmed by his quiet, unshakeable strength. For the first time in her life, she felt understood—not as a brilliant heir or an administrative asset, but as a woman with a vision of her own.

They stood side by side in peaceful silence as the two moons rose high into the obsidian firmament, casting pale silver light across their joined hands. Tomorrow would bring the roar of the arena, the clash of sacred gears, and the schemes of old devils, but here in the stillness of the night, their alliance was cast in unbreakable stone.
""",
    "163": """
Rias looked out over the moonlit rose garden, her fingers lightly curling around Riser's arm as they walked toward the garden gate. 

"Issei and the others are training in the Gremory mountains," she murmured, her voice carrying a thoughtful, mature cadence. "Issei still struggles with his emotional maturity, but since our match in the Lilith arena, he no longer fights for shallow vanity. He fights because he wants to protect the people he loves. I realize now that you gave him that gift, Riser. You taught us what real strength requires." 

Riser looked down at her with calm respect. "A warrior must first learn the limits of his flesh before he can forge his spirit, Rias. You have guided him well." 

Rias blushed softly, her grip tightening on his arm as she thanked him with an adoring smile. "We will be ready for the tournament finals, Lord Riser. But tonight, I am grateful simply to walk beside you."

She stopped near the grand fountain, turning to face him fully under the moon's gentle glow. "My brother spoke to me yesterday. He told me that House Gremory will stand firmly beside House Phenex in whatever trials the Devil Council faces. Not because of treaties, but because Sirzechs believes in your character. And so do I."

Riser gently placed his hand over hers, offering a warm nod that sealed their mutual respect. The petty rivalries of their youth had burned away, leaving behind a deep bond forged through trial and fire.
""",
    "164": """
The wisteria vines swayed gently in the midnight breeze, showering soft violet petals across the flagstones around their feet. Akeno looked up into Riser's amber eyes, her breath warm against his neck as she leaned her body completely into his embrace. The dark shame and bitter memories of her past were gone, replaced by the fierce, radiant pride of a woman who knew she was cherished and respected by an absolute sovereign. 

Riser lowered his head, his lips gently brushing against hers in a tender, lingering kiss that tasted of sweet night rain and warm summer embers. Akeno sighed softly against his mouth, her arms wrapping around his neck as she surrendered her heart entirely to the Phoenix King. 

"I am yours, Riser," she whispered against his lips in the quiet moonlight. "In this life, and in whatever wars await us beyond the stars."

Riser held her close, feeling the steady, rhythmic beat of her heart against his chest. Golden sparks of holy lightning danced harmlessly across his fingertips, perfectly attuned to his solar aura. There was no fear between them, no lingering shadows of fallen angels or ancestral guilt—only the deep, luminous harmony of two souls who had chosen each other.

Together, they walked back through the quiet archway of the estate, ready to face whatever storms the coming dawn might bring.
"""
}

print("Finalizing Batch 16 (Chapters 155-164)...")
for num_str, (title, base_text) in matches.items():
    num = int(num_str)
    extra = extra_paragraphs.get(num_str, "").strip()
    full_content = base_text.strip() + "\n\n" + extra
    verify_and_save(num, title, full_content)

print("\nBatch 16 finalized successfully!")
