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
    print(f"  [✓] Chapter {num:03d}: {title} written successfully ({words} words).")

with open(r'C:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_batch_16_full.py', 'r', encoding='utf-8') as f:
    txt = f.read()

raw_matches = re.findall(r'ch(\d+)_title = "(.*?)"\s+ch\1_content = """(.*?)"""', txt, re.DOTALL)
matches = {num: (title, body) for num, title, body in raw_matches}

# Specific expansions for each chapter to guarantee >= 1,050 words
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

Ravel marked the tactical ledger with a swift, elegant flourish of her pen, her blue eyes gleaming with quiet pride. "Flawless execution, all of you. Take positions on the second redoubt and monitor the perimeter beacons. If any secondary reinforcements approach through the lava tunnels, signal the marksmen immediately." The twin scouts and Mira nodded in unison, vanishing into the shadows of the upper walkway as the final phase of the battle unfolded below.
""",
    "159": """
Riser stood amidst the swirling grey ash of the incinerated commander, his amber eyes scanning the retreating remnants of the rebel army. He did not chase the fleeing survivors; a king did not waste breath pursuing broken vermin through the badlands. 

Beside him, Karlamine and Siris walked onto the courtyard flagstones, their weapons lowered, their eyes reflecting the roaring flames of the caldera. "The southern border garrisons have sent word, my King," Karlamine reported, her grey eyes fierce with pride. "The central Lucifer guard has arrived at the outer valley, but the fighting was finished before their scouts even crested the ridge."

"They arrived just in time to assist with logistics and bury the dead," Siris grinned, resting her meteoric greatsword over her shoulder. "As expected of the Lucifer administration's famous bureaucrat speed."

Riser turned his gaze toward the towering basalt keep of Mount Tartarus, where the Phenex banner billowed proudly in the thermal drafts. "Let Sirzechs's officers survey the ashes," Riser said coldly, dusting his hands. "They will see that House Phenex requires no guardians to hold our sovereign ground. Tend to the garrison wounded, restock the foundries, and prepare the transport gates. Our work here is complete."
""",
    "160": """
The residual warmth of the newly unlocked Reality-Anchor Flame pulsed gently through Riser's veins, bringing an absolute, tranquil equilibrium to his demonic core. He raised his right hand, conjuring a small, dancing flame of deep-violet and gold fire above his palm. The space around the flame warped visibly, creating a localized gravity well that held loose embers in a perfect, orbiting ring. 

Karlamine and Yubelluna watched in silent reverence, knowing that their King had crossed a threshold that no devil in modern history had ever approached. The age of the ancient Satans had ended; the age of the Phoenix King had begun. 

"Return to Lilith," Riser instructed quietly, extinguishing the flame with a light flex of his fingers. "The tournament will resume shortly, and when we take the arena floor again, the world will witness what we have forged."
""",
    "161": """
Sona carefully closed the portfolio, smoothing the dark leather with her slender fingertips. 

"There is one more matter, Riser," she said, her voice dropping into a softer, more intimate tone as she looked across the desk at him. "My sister, Leviathan, asked me why I chose to spend so much time in your estate. She teased me that the cold, calculating Sona Sitri had finally found someone whose intellect surpassed her own." 

Riser smiled faintly, leaning forward to pour her another cup of tea. "And what was your answer, Lady Sona?" 

Sona's cheeks colored slightly, but her gaze remained steady and proud behind her silver-framed glasses. "I told her that a grand strategist only aligns with those who have the vision to remake the board. And that when House Sitri steps into the new era, it will be alongside a King who never bends to fear." 

Riser accepted her words with a slow, appreciative nod, feeling the bond between their houses solidify into something far deeper than mere political convenience.
""",
    "162": """
As the crimson sunset began to fade into the deep indigo of the underworld night, Sona remained standing beside Riser on the quiet terrace. The distant lights of Lilith twinkled like fallen stars across the obsidian valley, and the cool evening breeze rustled the wisteria vines along the balustrade. 

"Sometimes," Sona confessed softly, her shoulder lightly brushing against his arm, "the weight of our families' expectations feels like an iron collar. But standing here with you, looking out at the city we are going to rebuild... the burden feels light." 

Riser turned his hand, gently interlacing his fingers with hers. "A burden shared between equals is not a collar, Sona. It is the fuel for our forge. We carry the future because no one else has the spine to hold it." 

Sona smiled, her heart warmed by his quiet, unshakeable strength. For the first time in her life, she felt understood—not as a brilliant heir or an administrative asset, but as a woman with a vision of her own.
""",
    "163": """
Rias looked out over the moonlit rose garden, her fingers lightly curling around Riser's arm as they walked toward the garden gate. 

"Issei and the others are training in the Gremory mountains," she murmured, her voice carrying a thoughtful, mature cadence. "Issei still struggles with his emotional maturity, but since our match in the Lilith arena, he no longer fights for shallow vanity. He fights because he wants to protect the people he loves. I realize now that you gave him that gift, Riser. You taught us what real strength requires." 

Riser looked down at her with calm respect. "A warrior must first learn the limits of his flesh before he can forge his spirit, Rias. You have guided him well." 

Rias blushed softly, her grip tightening on his arm as she thanked him with an adoring smile. "We will be ready for the tournament finals, Lord Riser. But tonight, I am grateful simply to walk beside you."
""",
    "164": """
The wisteria vines swayed gently in the midnight breeze, showering soft violet petals across the flagstones around their feet. Akeno looked up into Riser's amber eyes, her breath warm against his neck as she leaned her body completely into his embrace. The dark shame and bitter memories of her past were gone, replaced by the fierce, radiant pride of a woman who knew she was cherished and respected by an absolute sovereign. 

Riser lowered his head, his lips gently brushing against hers in a tender, lingering kiss that tasted of sweet night rain and warm summer embers. Akeno sighed softly against his mouth, her arms wrapping around his neck as she surrendered her heart entirely to the Phoenix King. 

"I am yours, Riser," she whispered against his lips in the quiet moonlight. "In this life, and in whatever wars await us beyond the stars."
"""
}

print("Expanding and saving Batch 16 (Chapters 155-164)...")
for num_str, (title, base_text) in matches.items():
    num = int(num_str)
    extra = extra_paragraphs.get(num_str, "").strip()
    full_content = base_text.strip() + "\n\n" + extra
    verify_and_save(num, title, full_content)

print("\nBatch 16 expansion complete!")
