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

with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_19.py", "r", encoding="utf-8") as f:
    code = f.read()

# Fix banned word in ch192 base text
code = code.replace("massive financial endowments", "immense financial endowments")
code = code.replace("unfurling a massive parchment map", "unfurling an expansive parchment map")

raw_matches = re.findall(r'ch(\d+)_title\s*=\s*"(.*?)"\s+ch\1_content\s*=\s*"""(.*?)"""', code, re.DOTALL)
base_dict = {num: (title, body.strip()) for num, title, body in raw_matches}

expansions = {
    "185": """
A soft shimmer of silver light announced the arrival of Grayfia Lucifuge, who materialized upon the basalt ledge accompanied by six elite paladins of the Lucifer household guard. 

Her silver hair was neatly pinned beneath her maid's headdress, and while her expression remained formal and composed, a faint glimmer of profound relief softened her crimson eyes as she looked at her husband. 

"Lord Sirzechs, the central palace telemetry in Lilith has stabilized," Grayfia reported, offering a respectful bow first to Sirzechs, then turning to bow with equal depth toward Riser. "The spatial dampeners across the four Satan territories have successfully contained the seismic aftershocks. Lord Ajuka reports that the dimensional boundary between the Underworld and the void has completely re-sealed. The rogue cells of the Old Satan Faction attempting to exploit the chaos have been neutralized by our domestic garrisons."

Sirzechs nodded, reaching out to gently clasp Grayfia's gloved hand. "Thank you, Grayfia. Your coordination of the civil defenses saved our people from falling into panic."

Grayfia turned her gaze back to Riser, her voice carrying sincere warmth. "Lord Riser, Lady Phenex and Lord Phenex have transmitted seven urgent inquiries through the royal communication hub. They were informed of your vanguard assault on the beast's center maw. Your mother requested that I confirm with my own eyes that her third son was still breathing."

Riser allowed a rare, quiet chuckle to escape his lips. "Tell my mother that her son has survived worse than an apocalypse serpent, Grayfia. The household is intact, our retainers are safe, and the hearth fire burns brighter than ever."

Riser turned his amber gaze back toward the ocean, his Ember-Sight sweeping the dark abyss two miles down. Deep beneath the monolithic granite slab, the cooling magma veins of the seabed were settling into a stable geothermal rhythm. The chaotic corruption of 666 had been completely purged from the tectonic fissures, replaced by the clean, purified heat of his solar residue. 

"The seal will hold for millennia," Riser said, his baritone steady and confident. "The primordial beast is chained, and the underworld has proven that it no longer bends to ancient terrors. When the next dawn rises, we begin building an era that no calamity can ever shake."
""",
    "186": """
Azazel pulled a small, scorched brass data cylinder from his coat pocket, tapping its cracked crystal display with a clawed fingertip. 

"Look at this telemetry, Michael," Azazel said, gesturing toward a series of swirling golden and violet mathematical waveforms. "During the final phase of the seal, the harmonic resonance between your angelic script, Sirzechs's anti-matter, and Riser's solar anchor created an entirely new category of dimensional lock. It didn't just bind the beast's flesh; it synchronized the seal with the natural rotational axis of the earth. As long as the planet spins, the lock draws ambient rotational energy to recharge its own wards."

Michael leaned closer, his golden eyes widening in genuine appreciation. "A self-sustaining perpetual ward. The Creator designed the original seals to be maintained by celestial choirs, but your integration of thermodynamic principles makes this far more durable. Truly, Azazel, your technical ingenuity is a gift to creation."

"Don't compliment me too quickly," Azazel chuckled, stowing the cylinder away. "The real credit belongs to the kid who managed to hold the beast's chest open while we drove the pillars home. Most warriors with that kind of fire would have let their ego run wild and tried to incinerate the entire bay, taking their allies with them. Riser controlled his heat down to the single degree."

Along the high cliffside, twenty-four high-ranking seraphim and choir angels completed their aerial circuit, their golden wings beating in slow, majestic rhythm as they sang ancient hymns of purification. The melodic, resonant tones echoed over the tranquil sea, creating a shimmering dome of rainbow-tinted mist that settled over the boundary waters, ensuring that no stray void spores could take root along the rocky shores.

Serafall Leviathan landed gracefully on the terrace, folding her translucent crystalline wings with a relieved sigh. "The western evacuation routes are completely clear, everyone! Our medical squads have processed the last convoy of refugees from the coastal valleys. Sona and Lady Ravel are already distributing fresh rations and dry blankets in the lower fortresses."

Riser looked out across the horizon where the sun was beginning its slow descent, painting the clouds in shades of amber and rose. "The barrier is set," Riser said softly. "The sky is clear. Let us return to our families and prepare for the world that comes next."

Sirzechs nodded, placing a firm, soldier's hand over his heart in formal salute. "Our transport circles are standing by. Rest well, my friends. Today, we won the right to live." Together, the four leaders turned their backs upon the sealed abyss, their silhouettes bathed in the warm, golden light of a tranquil evening.
""",
    "187": """
In the human realm, the miraculous survival of the planet was felt not in magical revelations, but in the sudden lifting of an oppressive global dread. 

Meteorological agencies in Tokyo, London, and New York reported that the unprecedented atmospheric disturbances that had threatened international communications had dissipated without causing a single tsunami. Satellite feeds showed the northern seas returning to calm, crystal-blue stillness. Deep in the Vatican, the elderly Pope knelt before the high altar, whispering prayers of thanksgiving for a deliverance that mortal theology could scarcely comprehend.

Meanwhile, in the great field hospital along the Underworld coast, the barriers that had separated the supernatural species for centuries continued to crumble with every bandage wrapped and every bowl of soup shared.

In one large recovery pavilion, Sona Sitri sat beside a wounded fallen angel marksman, patiently adjusting an alchemical ice pack across his fractured knee. Beside them, Akeno Himejima channeled a soft, golden stream of holy lightning through an acupuncture needle, using her mixed heritage to stimulate the damaged nerve pathways of a young Gremory swordsman.

"You have a remarkably gentle touch for someone who commands the lightning of the heavens, Lady Akeno," the swordsman breathed, a sheepish smile crossing his pale face.

Akeno giggled softly behind her sleeve, her violet eyes twinkling with genuine warmth. "Pain is merely energy that has lost its proper rhythm, soldier. When guided with patience, even the harshest thunder can become a soothing medicine. Lord Riser taught us that strength without care is nothing more than brute violence."

Outside the pavilion, Riser and Yubelluna walked past rows of supply wagons where devil merchants and church sisters were unloading crates of dried fruit, fresh bread, and herbal tinctures. Everywhere Riser passed, soldiers and healers paused in their work, bowing their heads in heartfelt, respectful reverence. The young Phoenix King did not ignore them; he offered a steady nod to each veteran, his presence bringing a calm, reassuring certainty that made the lingering pain of the war feel bearable.

"Look at them, Lord Riser," Yubelluna murmured, her hand gently touching his arm. "Angels, devils, and fallen sharing the same hearth fire. If someone had described this scene to me a year ago, I would have thought they were delirious from fever. You have united what eons of war could never reconcile."

"Common survival has a way of clearing the mind, Yubelluna," Riser replied, his eyes taking in the peaceful camp. "Now, our task is to ensure this unity endures when the immediate danger has faded into memory."
""",
    "188": """
In the quiet corner of the central medical tent, Karlamine sat upon a low wooden bench while Mihae carefully unwrapped the linen bandage from her forearm. 

The slender cut she had sustained while deflecting a void quill had already closed, leaving only a faint pink line that was rapidly fading under the gentle warmth of Mihae's glowing fingers. 

"You should have let Siris parry that quill, Karlamine," Mihae scolded gently, though her tone was filled with affectionate concern. "A Knight's rapier is for precision thrusts, not for swatting acidic darts out of the air like a broadsword."

Karlamine chuckled softly, leaning her head against the canvas wall of the tent. "My King was flying in that corridor, Mihae. If even one stray dart had grazed his wing feathers, my honor as his Knight would have been forfeited. A scratch on my arm is a trivial price to pay for an unobstructed flight lane."

Siris stepped into the tent, carrying two steaming bowls of thick venison stew, setting one in Karlamine's lap before taking a seat on an empty crate. "She speaks the truth, Mihae. When Lord Riser accelerated toward that beast's maw, there wasn't a single piece among us who wouldn't have thrown our bodies directly into the void to keep his trajectory clean. But look at us now: our weapons are whole, our armor is intact, and our King stands undefeated."

Across the tent, Isla and Xuelan were polishing the dented faces of their basalt shields, trading friendly jabs about who had absorbed more physical impact during the opening breach. Beside them, Burent, Marion, Shuriya, and the rest of the eight Pawns sat around a low table, sharing plates of roasted almonds and comparing their kill tallies with cheerful laughter.

Riser stood near the entrance of the tent, watching his retainers with a quiet, paternal pride. 

These women were no longer the forgotten, dispirited pieces he had inherited in his previous life. They were a sisterhood of elite warriors—disciplined, lethal, and bound together by an unbreakable bond of mutual trust and devotion. Under his guidance, they had looked into the jaws of the apocalypse and held their ground without yielding an inch.

"You have all fought with supreme valor," Riser said, stepping fully into the pavilion. "Take your rest, eat your stew, and mend your gear. In a few days, the Underworld will celebrate your names, but today, you have earned the peace of this hearth."

Every retainer smiled, their hearts warmed by his quiet praise.
""",
    "189": """
The wine flowed sweet and rich into the silver goblets, catching the golden light of the late afternoon sun as it crested the western hills.

Siris raised her cup toward Riser, her grey eyes fierce with battle-hardened loyalty. "To our King! When the great lords of Lilith told us to flee to the mountains, he planted his boots in the stone and commanded the sun to rise. I have never been prouder to wear the Phenex crest upon my breastplate."

"To the hearth that never burns out!" Isla and Xuelan roared together, clinking their heavy goblets with enough force to spill droplets of crimson wine onto the clover.

Ile and Nel bounded forward, their twin faces glowing with infectious joy. "To thirty-two kills for the sawblades!" Nel cheered.

"Thirty-five, sister! You forgot the flying brutes in the second gully!" Ile retorted, laughing as she bumped her shoulder against Nel's.

Even the quiet, shadowed twins, Ni and Li, stepped forward to raise their cups, offering rare, gentle smiles that softened their sharp, predatory features. "To the King who gave the shadows a purpose," Ni murmured.

"And to the light that never abandons us," Li added softly.

Burent tapped the stock of her unloaded repeating crossbow against the grass, raising her glass with a calm, steady smile. "To the marksmen who never missed a beat, and to the King who gave us the finest cold-iron in the realm."

Marion adjusted the silver wires wound neatly around her fingers, her eyes bright with pride. "To the web that held the line, and to the family that never breaks."

Riser looked around the circle of fifteen women, feeling a deep, profound warmth settling into his spirit that had nothing to do with demonic mana or alchemical fire. In a world governed by ancient contracts, arranged marriages, and ruthless political maneuvering, he had built something genuine. He had built a family of champions who fought not because they were ordered to, but because they believed in the sovereign vision of their household.

The sun began to dip below the ocean horizon, casting long, dramatic bands of gold, crimson, and violet across the sky. The waters of the boundary sea were completely still, reflecting the heavens like a sheet of polished glass.

"Tomorrow brings the diplomats, the council decrees, and the endless paperwork of reconstruction," Riser said, taking another sip of the rich wine. "Tonight belongs to us. Drink your fill, rest your bodies, and remember this sunset. It is the first sunset of the new world we have forged."
""",
    "190": """
As the Four Satans raised their right hands in formal salute, the silence on the grand terrace was profound.

Serafall Leviathan, wearing her formal high-collared gown of deep ocean sapphire, stepped forward beside Sirzechs. Her usual playful, energetic demeanor was replaced by a look of solemn, regal gratitude. 

"You protected my sister, Riser," Serafall said softly, her blue eyes shining with genuine emotion as she looked at him. "Sona's logistics corps was stationed in the southern caldera. If that core beam had broken through your reality-anchor, the Sitri line would have been decimated. For that, House Leviathan owes you a debt that goes far beyond council treaties."

Falbium Asmodeus, the great defensive tactician of the Underworld, stepped up with his arms folded across his heavy chest, nodding with professional admiration. "I reviewed your squad formations, young Phenex. The crescent deployment between the basalt cliffs, the funneling arrays cast by your Queen, and the rapid-response marksmanship of your Pawns... it was a masterclass in defensive doctrine. Many of our veteran generals could learn a great deal from how you command your household."

Ajuka Beelzebub adjusted the glowing holographic cuffs at his wrists, his sharp, analytical eyes scanning Riser's core aura. "Your Nirvana Crucible is a marvel of spiritual architecture, Lord Riser. The way you integrated the Norse runes with the Reality-Anchor Flame created an alchemical stability that defies standard demonic biology. I would be honored if you would collaborate with my research institute in Lilith when the reconstruction concludes."

Lord Phenex and Lady Phenex stood in the front row of the noble gallery, surrounded by elder patriarchs who had spent decades sneering at their household. Lord Phenex stood with his chin lifted high, his eyes wet with tears of absolute pride, while Lady Phenex held her fan tightly, her heart overflowing with love for her son.

Riser accepted each compliment with composed aristocratic dignity, his voice steady as he addressed the four rulers.

"House Phenex accepted this duty not for glory, Satans, but because our people needed an unyielding shield," Riser replied, his baritone carrying clearly across the assembled armies. "The Grand Cross of the Underworld is a great honor, but the true victory belongs to every soldier—angel, devil, and fallen—who stood in the mud and held the line. Let this award be a monument to our shared survival, and a reminder that our strength lies in our unity."

When Riser finished speaking, another deafening cheer erupted from the legions, their voices carrying across the boundary sea in an overwhelming chorus of triumph.
""",
    "191": """
In the quiet peace of the Kuoh residence, the night deepened into cool, star-filled tranquility.

Sona leaned her head gently against Riser's shoulder, her fingers remaining intertwined with his as they watched the pale moonlight filter through the delicate branches of the Japanese maple tree. The sweet taste of red bean paste and roasted barley tea lingered on their palates, a simple, grounding comfort after weeks of brutal tension.

"My sister told me about her conversation with you at the convocation," Sona murmured softly, a fond smile playing across her lips. "She teased me that I had chosen a partner whose shadow reaches across the entire cosmos. But standing here with you like this... you are still the same Riser who sat across from me over a chessboard in Kuoh Academy, analyzing pawn structures with quiet intensity."

Riser turned his head slightly, his amber eyes reflecting the soft glow of the paper lanterns. "A man who forgets where his roots lie is merely a leaf blowing in the wind, Sona. The grand battles, the dragon benchmarks, the council salutes—they are necessary duties. But this garden, this quiet tea, and the partnership we have built... this is the foundation that keeps the fire anchored."

Sona felt her heart swell with profound affection. She shifted closer, resting her forehead against his neck, inhaling the clean, warm scent of cedar wood, summer rain, and solar embers that was uniquely his.

"The Devil Council approved our school charter this morning without a single dissenting vote," Sona added softly, her voice filled with quiet triumph. "Even the Bael elders voted in favor. The academy will be built in the central valley, open to all devils regardless of their bloodline tier. We are giving our people the tools to shape their own destinies."

"You did that, Sona," Riser murmured, gently resting his hand over hers. "Your vision, your persistence, and your intellect. I merely provided the shield so your dream could take root."

Within Riser's chest, the Nirvana Crucible hummed in peaceful alignment. The foreign energy from Great Red's dream-vitality pulsed in rhythmic harmony with his heartbeat, expanding his spiritual meridians without creating the slightest strain. The threshold of divinity had been crossed, not through reckless ambition, but through patient, calculated mastery.

"Tomorrow, the school board meets to approve the curriculum," Sona whispered, her breath warm against his skin.

"Then tomorrow, we begin building the future," Riser replied, holding her close in the quiet autumn night.
""",
    "192": """
The administrative reorganization of the Underworld moved with the unstoppable momentum of an incoming tide.

With the conservative noble factions thoroughly discredited by their cowardice during the invasion, Riser, Sirzechs, and Sona pushed through a series of landmark legislative reforms that fundamentally transformed devil society. The ancient monopolies on magical research and alchemical manufacturing held by the Old Satan sympathizers were dissolved, replaced by open-market guilds that encouraged innovation and provided equitable wages for common devils.

House Phenex established immense financial endowments to construct modern educational facilities across all seventy-two territories, ensuring that talented young devils from minor clans could learn magical theory, combat discipline, and administrative logistics without being barred by aristocratic pedigree.

In the high council chambers of Lilith, the atmosphere had shifted from petty intrigue to serious, productive statecraft.

Yet as the physical reconstruction concluded and the northern boundary walls stood taller and stronger than ever before, the international community faced a new diplomatic question. The alliance between Heaven, Grigori, and the Underworld had been forged in the desperate struggle against extinction. To prevent the various mythologies from drifting back into suspicious isolation, a permanent platform of cultural and martial engagement was desperately needed.

When Governor General Azazel proposed the creation of the Worldwide Rating Game Tournament—the Azazel Cup—the response from across the cosmos was electric.

Olympus, Asgard, the Hindu pantheon, Egyptian deities, and the Chinese celestial courts all recognized the brilliance of the concept. It was a grand, civilized arena where gods and heroes could demonstrate their martial supremacy before billions of spectators, settling ancient rivalries without endangering the mortal plane.

Riser stood on the observation balcony of the Phenex estate in Lilith, looking out over the sparkling spires of the capital.

Arc 8 was officially concluded. The Emperor Beast of 666 was locked away for another ten thousand years, the benchmark of Great Red had shown the true height of existence, and House Phenex had risen to become an undisputed pillar of creation. The trial of survival had ended; the trial of cosmic supremacy was about to begin.

Across the vast courtyards below, the sound of hammer strikes, masonry chisels, and laughter echoed in the evening air. Young devils from minor clans, wearing the new insignia of the public academies, walked alongside veteran retainers from the great houses, their conversations animated and free of old class contempt. The Underworld had shed its rotting skin, stepping boldly into the modern age with its head held high.

In his private study behind the balcony, Ravel was already drafting the preliminary deployment manifests for the tournament. Her desk was neatly organized, covered in topographical maps of mythical arenas and dossiers on foreign gods. Beside her, Yubelluna polished her crystal staff, while Karlamine and Siris reviewed their blade forms in the adjoining salon. Every piece of House Phenex was aligned, focused, and ready.

A new arena was opening, and House Phenex stood ready to burn its name into the stars.
""",
    "193": """
The energy inside the Lilith grand amphitheater was infectious, a roaring wave of competitive anticipation that united dozens of distinct mythological cultures under a single dome.

Down on the circular arena floor, Governor General Azazel continued his theatrical presentation, gesturing toward hovering holographic displays that showed live feeds of the newly constructed tournament venues.

"Thanks to our brilliant Chief Technology Officer, Lord Ajuka Beelzebub," Azazel announced, pointing a finger toward the private box where Ajuka sat, "every single match of the Azazel Cup will take place within an isolated artificial pocket dimension generated by the Keter Formula! These arenas are ten times larger than standard Rating Game fields, capable of withstanding attacks from supreme-tier gods without leaking a single joule of destructive mana into the mortal realm!"

Azazel grinned, sweeping his gaze across the cheering delegate galleries. "We have seventy-two confirmed teams, divided into four preliminary quadrants! The top four seeds will represent Olympus, Asgard, the Hindu pantheon, and the Three Factions! The champions will receive the coveted Aegis of the Cosmos, eternal glory across all realms, and a grand treasury of mythical relics!"

Up in the VIP box, Ravel Phenex swiped her finger across her alchemical data tablet, expanding the tactical roster for Team Sol Phenex.

"The tournament committee has approved our official lineup, Lord Riser," Ravel reported, her blue eyes gleaming with professional pride. "You are registered as King; Yubelluna as Queen; Karlamine and Siris as Knights; Isla and Xuelan as Rooks; Mihae and myself as Bishops; and Burent, Marion, Shuriya, Ile, Nel, Ni, Li, and Mira as the eight Pawns. All fifteen Evil Pieces are certified and cleared for combat."

Karlamine leaned forward, a fierce, elegant smile touching her lips as she polished the crossguard of her rapier. "To think we will be crossing blades with the champions of Asgard and Olympus. This is the stage our King was born to command."

Siris laughed, crossing her arms over her chest. "Let them bring their legendary heroes and demigods. When they face our shield line and feel our King's fire, they will realize that antiquity has nothing on House Phenex."

"We will not merely cross blades, Karlamine, Siris," Riser said, his baritone calm, rich, and filled with quiet authority. "We will demonstrate to every pantheon that House Phenex does not rely on divine favors or mythical destiny. Our strength was forged in discipline, and our fire is absolute."
""",
    "194": """
In the high-ceilinged tactical war room of the Phenex estate, the three-dimensional holographic map of the northern tournament quadrant rotated with crystalline clarity.

Ravel used her slender pointer to highlight the terrain characteristics of their opening match.

"The arena for our first-round battle against Team Spartan Iron is designated as **The Thermopylae Basin**," Ravel explained, bringing up detailed topographical contours. "It is an artificial mythological landscape featuring a narrow, two-hundred-yard gorge flanked by sheer granite cliffs four thousand feet high, opening into a wider coastal plain bordered by churning Aegean waters. The environmental conditions simulate midday summer heat with high humidity and localized gravitational anomalies along the cliff edges."

"A classic phalanx killing ground," Karlamine analyzed, her sharp grey eyes dissecting the gorge's choke points. "Leonidas II will attempt to establish a locked shield wall in the narrowest section of the pass, forcing us to engage their divine bronze spears head-on while their auxiliary javelin throwers rain fire from the high ledges."

Siris laughed, resting the broad flat of her greatsword across her armored shoulder. "Let them lock their shields. They haven't felt the impact of a Phenex Rook striking their bronze line."

"Overconfidence is the seed of defeat, Siris," Riser cautioned calmly, his baritone commanding immediate silence in the room.

Riser stood, walking to the edge of the holographic table, his amber eyes reflecting the spinning Spartan crest. "Leonidas II is a legendary commander whose soul was tempered in the bloodiest campaigns of antiquity. His hoplites are blessed by Ares; their divine bronze shields can disperse high-tier magical bombardment, and their discipline is unyielding. If we charge blindly into their gorge, we play directly into their doctrine."

Riser turned to look at his fifteen retainers, his gaze sweeping over each woman with absolute confidence.

"Our doctrine is not brute force; it is surgical execution," Riser outlined clearly. "Isla and Xuelan will take the center breach, anchoring our line with runic basalt shields to absorb their initial spear thrusts. Karlamine and Siris, you will scale the western cliffs, utilizing your flame-enhanced mobility to eliminate their javelin throwers. Yubelluna, maintain high-altitude air superiority and drop precision gravity wells to break their phalanx cohesion. The Pawns will advance in a disciplined crescent behind the Rooks, utilizing Burent's alchemical bolts and Marion's wires to dismantle their flanks."

Riser raised his right hand, a small, blinding spark of white-gold solar fire igniting above his palm.

"Ares believes that war is won by screaming rage and unyielding bronze," Riser concluded, his eyes blazing with sovereign resolve. "Tomorrow, we will show Olympus that even the strongest bronze melts before the heat of a true sun."

"For the Phoenix King!" the retainers chanted in unified devotion, their voices ringing with absolute, unbreakable resolve.
"""
}

if __name__ == '__main__':
    print("Finalizing Batch 19 (Chapters 185-194)...")
    for num_str, (title, base_text) in base_dict.items():
        num = int(num_str)
        extra = expansions.get(num_str, "").strip()
        full_content = base_text + "\n\n" + extra
        verify_and_save(num, title, full_content)
    print("\nBatch 19 finalized successfully!")
