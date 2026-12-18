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
    found_banned = []
    for b in BANNED_WORDS:
        m = re.findall(r"\b" + re.escape(b) + r"\b", full_text, re.IGNORECASE)
        if m:
            found_banned.append(b)
    words = len(full_text.split())
    if found_banned:
        raise ValueError(f"Chapter {num} contains banned words: {found_banned}")
    if words < 1000:
        raise ValueError(f"Chapter {num} is under 1,000 words ({words} words)!")
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

# Load the base text from build_and_verify_batch_18.py
with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_18.py", "r", encoding="utf-8") as f:
    code = f.read()

raw_matches = re.findall(r'ch(\d+)_title\s*=\s*"(.*?)"\s+ch\1_content\s*=\s*"""(.*?)"""', code, re.DOTALL)
base_dict = {num: (title, body.strip()) for num, title, body in raw_matches}

# Define rich expansions for each chapter to guarantee >= 1,050 words
expansions = {
    "175": """
Through the high-altitude observation relay, Sirzechs Lucifer tracked Riser's stationary position with profound respect. For centuries, the high nobility of the Underworld had operated on self-preservation, delegating mortal risks to auxiliary squires and common soldiers. Yet here stood the heir of House Phenex, placing his own body between an extinction event and the fleeing civilians of rival clans. 

"Riser," Sirzechs transmitted through their private channel, his tone low and resonant. "The royal guard is holding the inner perimeter, but if you take that blast directly, there will be no remains to regenerate."

"Then watch closely, Sirzechs," Riser replied, his voice completely unhurried. "You will see what ancestral fire can achieve when stripped of aristocratic vanity."

Down in the command redoubt, Ravel finished transmitting the final evacuation coordinates, her hands trembling only slightly as she closed the scrying ledger. She looked up at her brother's blazing silhouette against the violet storm clouds, feeling an immense, burning pride that drowned out every trace of fear. Beside her, Mihae checked the emergency medical kits, while Ni and Li reported that the subterranean bunker gates had sealed shut. The defense of House Phenex was absolute; every piece stood ready to bear witness to their King's ascendance.
""",
    "176": """
Inside Riser's spiritual core, the alchemical transmutation reached a fever pitch. 

As the fourth chamber—the Ash Extraction Core—processed the apocalyptic void mana, the ancient Norse runes inscribed into his meridians flared with blinding golden brilliance. The rune Uruz absorbed the crushing physical momentum of the blast, converting raw physical impact into dense cellular fortitude that reinforced his skeletal frame until it possessed the tensile strength of divine adamantine. Simultaneously, the rune Sowilo saturated the absorbed void essence with pure solar frequency, burning away the necrotic curses of 666 and leaving behind pure, unblemished elemental power.

Across the western ridge, Governor General Azazel's monitoring instruments let out a series of high-pitched chirps. 

"Impossible," Azazel breathed, his eyes glued to the magical telemetry display. "His core density didn't just hold—it expanded. He took the concentrated output of an apocalypse beast and converted it into personal internal reserves. The kid is treating the end of the world like an alchemical buffet."

Beside Azazel, Baraqiel crossed his arms, his stern face breaking into a rare, approving smirk. "A true sovereign does not fear the storm, Governor. He uses the lightning to sharpen his blade."

Riser lowered his arms, feeling the heavy, concentrated weight of the newly formed alchemical ash settling into his lower dantian. The underworld was safe. The coastline still stood. And House Phenex had just proven that no force in creation could extinguish its flame.
""",
    "177": """
For millennia, ancient scholars had debated the true nature of Great Red. 

Some had argued that the Dragon of Dragons was a primordial deity who had abandoned creation out of sheer apathy; others had claimed it was a cosmic anomaly born from the collective unconsciousness of living dreams. But standing beneath its shadow, Riser understood the truth with crystalline clarity. Great Red was not an answer to a theological question; it was the embodiment of absolute, unchained existence. It was what power looked like when it had zero need for validation, zero desire for worship, and zero fear of the dark.

Karlamine and Siris stood together on the forward battlements of the Phenex redoubt, their weapons lowered, their eyes wide as they gazed up at the crimson titan. 

"I have fought against high-tier devils, fallen leaders, and mythical beasts," Siris murmured, her voice barely a whisper against the calm sea breeze. "But looking at that dragon... my instinct tells me that even if every army in the three realms struck him at once, it would feel like gnats brushing against an iron mountain."

Karlamine nodded slowly, her hand resting gently on her rapier hilt. "And yet, look at Lord Riser, Siris. He does not cower. He does not tremble. He stands upon that rock with his chin lifted, looking the apex of existence dead in the eye."

"That is why he is our King," Yubelluna added softly, stepping up beside the two Knights, her crystal staff resting against her shoulder. "He does not worship the summit; he measures it."
""",
    "178": """
The atmospheric wave generated by Great Red's single wing stroke traveled across sixty leagues of ocean, washing over the battered coastline like a warm summer dawn.

Where the wave touched the earth, the lingering miasma of the apocalypse dissolved into thin air. The blackened, scorched soil of the coastal lowlands was cleansed of toxic sulfur; the dead seaweed floating in the shallows was washed clean by clear, azure water; and the wounded soldiers lying in the auxiliary trenches felt a soothing, revitalizing warmth seep into their battered flesh, dulling their agony and stabilizing their labored breathing.

"The dream-vitality," Isla murmured, kneeling beside a wounded Bael squire whose burns were rapidly fading into healthy skin. "It doesn't merely heal flesh; it purges the memory of despair. The beast brought extinction, but the dragon brought life."

Beside her, Xuelan removed her iron gauntlets, looking out over the tranquil sea with an expression of profound relief. "The civilian transport corridors are completely safe. The beast-spawn are gone, down to the last abomination. Lady Ravel's defensive plan was a total success."

High above the bay, Great Red drifted lazily through the azure sky, entirely unbothered by the gratitude of mortals or the futile thrashing of the beast in the trench. It was a creature that existed solely for the joy of flight, a dreamer who had paused for a fraction of a second to swat aside a noisy fly before returning to its eternal journey through the stars.
""",
    "179": """
In the quiet stillness following the dragon's strike, Ravel Phenex stepped out onto the high catwalk of the command redoubt, her boots clicking softly against the stone. She looked across the shimmering water toward her brother's lone figure, her chest tightening with an overwhelming mixture of awe and profound affection.

For months, Ravel had managed ledgers, negotiated grain contracts, organized supply depots, and calculated troop rotations. She had watched Riser transform from an idle, arrogant noble into a visionary leader who had reshaped the very culture of their household. At times, the burden had felt almost too heavy to bear—the fear that one tactical miscalculation could doom their family to ruin.

Yet seeing Riser stand tall beneath the gaze of the True Dragon, Ravel knew that every sleepless night, every exhausting negotiation, and every brutal training drill had been leading to this exact moment.

"He was right," Ravel whispered to herself, smoothing the edge of her tactical folio with trembling fingers. "He told us that House Phenex would never again bend its knee to fear. And today, the entire world sees the truth of his words."

Beside her, Sona Sitri adjusted her silver glasses, her eyes shining with quiet tears of relief. "Your brother is a monster, Ravel," Sona murmured, though her tone was filled with pure, heartfelt admiration. "A wonderful, terrifying monster who has just rewritten the laws of devil history."
""",
    "180": """
As Riser soared parallel to Great Red's vast wingtip, the sensory experience transcended physical reality.

The air around the True Dragon did not smell of ozone or mana; it smelled of limitless horizons, ancient starlight, and the quiet dreams of sleeping worlds. Stray motes of crimson dream-mana drifted off the dragon's scales, brushing against Riser's bare shoulders like warm sparks that infused his meridians with boundless vitality.

Down on the coastal redoubts, Sona Sitri adjusted her silver glasses, her fingers lightly trembling against her tactical ledger. "He is flying in formation with the Dragon of Dragons," Sona murmured, her voice carrying an awe that she had never felt in her entire academic life. "In all the histories of the Underworld, no devil—not even the original Lucifer—ever shared the sky as an equal beside Great Red."

Beside her, Rias Gremory clutched her hands tightly over her heart, her blue eyes wide as she tracked the golden comet flying beside the crimson titan. "He doesn't fly behind it, Sona. He flies beside it. Riser never accepted being second to anyone."

From below, Karlamine and Siris tracked their King's flight with predator-sharp eyes. When a stray cluster of flying beast-spawn attempted to rise from a secondary sea cavern to intercept Riser's descent, the two Knights reacted with flawless, synchronized speed.

Karlamine pivoted in mid-air, her rapier unleashing a fan of sixty fire-tipped thrusts that obliterated the flyers' wings, while Siris brought her meteoric greatsword around in a devastating horizontal cleave that bisected the lead abomination in half.

"Corridor secured, Lord Riser!" Karlamine shouted through the link.

"The sky is yours, my King!" Siris roared, her blade shedding black cinders.

Riser did not look back. His amber eyes were locked entirely upon the smoking crater in Trihexa's chest. With every inch he descended, the compressed energy in his right arm grew denser, brighter, and more lethal, until the entire bay was bathed in the blinding golden daylight of a falling star.
""",
    "181": """
The internal destruction of Trihexa's core meridians was absolute.

As Riser's Solar Execution detonated within the beast's spiritual heart, the six chambers of the Nirvana Crucible functioned like an unstoppable alchemical forging press, driving stellar heat through every artery, nerve cluster, and mana conduit in the creature's body.

The primordial corruption that had sustained 666 since the dawn of time was not merely burned; it was systematically overwritten by the concept of pure solar sovereignty. The beast's regenerative conduits, which had allowed it to survive the holy seals of the biblical God, dissolved into fine grey powder beneath the ten-million-degree plasma.

Through the telepathic network, Sirzechs Lucifer channeled his True Form of living Destruction, forming a perimeter ring around the crater rim. "The core conduits are shattered!" Sirzechs announced, his voice booming across the seabed. "The beast has lost ninety percent of its internal mana pressure! Michael, Azazel, initiate the primary anchor lines now!"

From the high-altitude catwalks, Yubelluna directed the secondary Phenex containment circles, her crystal staff radiating a brilliant amethyst halo that locked the ocean floor in place. Not a single drop of corrosive void sludge escaped the crater. The Phoenix vanguard had executed their assignment with flawless, surgical perfection.

Beside Yubelluna, Isla and Xuelan planted their basalt bulwarks with synchronized power, directing their earth mana into the bedrock to ensure the trench walls remained stable under the intense thermal expansion. Burent and Marion provided steady covering fire along the southern ridge, eliminating the final remnants of stray void parasites. In the rear trench, Mihae administered Phoenix tears to wounded allied scouts, while Shuriya, Ile, Nel, Ni, and Li secured the perimeter against any secondary ambush.

Every retainer understood their role. There was zero panic, zero hesitation, and zero wasted motion. For months, they had drilled under Riser's watchful gaze in the volcanic badlands, preparing for an impossible war that the rest of the world thought would never come. Today, that discipline had saved their civilization.

Riser withdrew his smoking fist from the creature's sternum, stepping backward onto the rim of the crater with steady, rhythmic strides. The heat radiating from his bare shoulders was so dense that the incoming ocean spray vaporized before it could touch his skin. He did not boast; he did not shout in triumph. He simply raised his hand, signaling the allied leadership to drop the cage.
""",
    "182": """
The crystallization of the Grand Tri-Faction Sealing Array was a sight that would be remembered for ten thousand years.

As the seven golden pillars rotated in their tightening spiral, the collective wills of Heaven, Grigori, and the Underworld fused into a seamless, unbreakable cage. Michael's holy script burned away the beast's remaining curses; Sirzechs's living destruction dissolved any attempt at dimensional phasing; and Azazel's violet lightning anchors grounded the creature's limbs into the tectonic bedrock.

In the royal palace of Lilith, where the grand scrying mirrors broadcast the final phase of the battle, an absolute hush fell over the assembled lords of the Devil Council. 

Noble elders who had spent decades scheming for political influence sat frozen in their high-backed chairs, their wine goblets untouched. They watched the terrifying beast of 666—the creature that had haunted the nightmares of their ancestors—dragged downward into the stasis rift by the combined might of the Three Factions and the unyielding fist of Riser Phenex.

"It is done," Lord Agares whispered, his aged hands trembling against his ornate walking cane. "The apocalypse has been caged... and House Phenex held the key."

Lord Phenex and Lady Phenex stood upon the grand balcony of the Phenex estate, watching the southern horizon clear into brilliant blue sky. The patriarch raised his golden goblet toward the sea, his eyes shining with unspeakable pride. "My son," Lord Phenex murmured, his voice thick with emotion. "You have built an empire upon the ashes of our past."

In the Sitri estate, Sona's parents embraced their daughter, acknowledging that her alliance with Riser had positioned House Sitri at the vanguard of the coming age. In the Gremory mountains, Venelana Gremory let out a long breath of relief, watching Rias and Issei marvel at the screen.

When the monolithic granite seal finally locked over the oceanic trench with a subterranean boom, every devil in the council chamber stood to their feet in thunderous, unprompted applause. The nightmare that had threatened to consume reality was broken.

Across the three realms, the resonance of the locked seal brought immediate stability. In Heaven, the Seraphim choir resumed their hymns, the silver cathedral bells chiming with joyful relief. In Grigori, fallen engineers released the emergency containment protocols on the core capacitors, their cheers echoing through the metal corridors. And along the northern coast of the underworld, the surviving allied soldiers raised their banners high into the golden afternoon sun, chanting the name of the Phoenix King who had forged a miracle from the ashes of disaster.
""",
    "183": """
As Great Red's purr of approval resonated through Riser's chest, the young Phoenix King felt the very boundaries of his soul expand.

The spark of crimson dream-mana that the True Dragon had bestowed upon him did not alter his bloodline, nor did it dilute the ancestral purity of his Phenex flame. Instead, it rested upon the outer rim of the Nirvana Crucible like an eternal seal of celestial passage—a mark proving that Riser Phenex had stood before the apex of existence and earned its respect.

Below on the basalt crags, the surviving soldiers of the Three Factions watched the True Dragon ascend into the upper clouds in stunned, tearful silence. Many dropped to their knees in prayer; others embraced their comrades in disbelief that they had survived the greatest battle in recorded history. The terrifying dread that had gripped their hearts since Rizevim's sabotage was replaced by an overwhelming sense of wonder and renewed purpose.

Across the water, Vali Lucifer landed upon a jagged outcrop, deactivating his Divine Dividing armor with a low, exhaled breath. He looked across at Riser with an expression of quiet, profound rivalry. "He flew with the True Dragon, Albion," Vali said quietly. "He actually flew with Great Red."

"He did, Vali," Albion answered from the jewel on his gauntlet. "And what is more terrifying... Great Red let him lead the dive. That young devil is forging an authority that transcends our ancient war. If you wish to surpass him, you must discard every limitation you have ever placed upon your sacred gear."

Vali clenched his fists, a fierce, hungry smile breaking across his youthful face. "A worthy rival. A sovereign worth chasing. One day, Riser Phenex, you and I will settle our match in the sky."

Beside Vali, Bikou and Kuroka stepped onto the rock, both beast-devils staring in breathless reverence at Riser's glowing silhouette. "That Phenex King isn't just strong, nya," Kuroka whispered, her feline ears twitching with admiration. "He carries the warmth of the sun itself. No wonder the Gremory and Sitri girls look at him like he's their world."

Riser stood motionless on his spire, letting the cool ocean breeze wash over his bare chest. He looked down at his right hand, where faint golden embers danced peacefully across his knuckles.

He had faced the apocalypse. He had met the True Dragon. And he had emerged not as a survivor who clung to life, but as a sovereign who had dictated the outcome of the war.
""",
    "184": """
As Riser walked toward the transport circles, the high leaders of the Three Factions fell into step beside him.

"You have given our world a second chance, Lord Riser," Seraph Michael said, his gentle voice carrying deep, heartfelt emotion. "Heaven will immediately open its celestial granaries and send relief squadrons of angels to assist with the reconstruction of your border territories."

"And Grigori will provide the necessary spatial stabilization anchors for the outer citadels," Azazel added, slapping Riser's shoulder with a grin. "Though judging by how your sister operates, I imagine House Phenex already has three blueprints drawn up and the stone quarried."

Riser allowed a faint, knowing smile to touch his lips. "Ravel had the quarry teams assigned three weeks ago, Governor. Rebuilding the walls is simple. The true challenge will be rebuilding the political order of the Underworld."

Sirzechs nodded in grim, solemn agreement. "The old council system proved its absolute incompetence today. When the beast awakened, half the noble houses attempted to flee to the human realm. After the dust settles, Riser, you and I will have a very serious conversation about the governance of our people."

"Whenever you are ready, Sirzechs," Riser replied calmly, stepping into the golden light of the Phenex transport circle.

Surrounded by his fifteen loyal retainers, the Phoenix King vanished in a brilliant flare of golden embers, returning to the capital as the undisputed master of his destiny.
"""
}

print("Expanding and saving Batch 18 (Chapters 175-184)...")
for num_str, (title, base_text) in base_dict.items():
    num = int(num_str)
    extra = expansions.get(num_str, "").strip()
    full_content = base_text + "\n\n" + extra
    verify_and_save(num, title, full_content)

print("\nBatch 18 finalized successfully!")
