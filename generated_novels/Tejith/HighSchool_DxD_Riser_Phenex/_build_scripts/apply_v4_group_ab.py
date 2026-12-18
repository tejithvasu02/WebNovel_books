from pathlib import Path

ROOT = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
CH_DIR = ROOT / "chapters"


def replace_exact(ch_num: int, old: str, new: str) -> None:
    p = CH_DIR / f"chapter_{ch_num:03d}.md"
    txt = p.read_text(encoding="utf-8")
    if old not in txt:
        raise ValueError(f"Ch {ch_num:03d}: target not found -> {old[:80]!r}")
    p.write_text(txt.replace(old, new), encoding="utf-8")


def apply_group_a():
    fixes = [
        # Eye-color alignment
        (13, "Sirzechs stopped laughing, his amber eyes settling", "Sirzechs stopped laughing, his blue-green eyes settling"),
        (51, "Yubelluna replied, her dark eyes flashing with pride", "Yubelluna replied, her violet eyes flashing with pride"),
        (60, "Venelana lowered the cloth, her violet eyes clouded with distress", "Venelana lowered the cloth, her amber eyes clouded with distress"),
        (64, "Yubelluna's high cheekbones, her dark eyes shining with profound devotion", "Yubelluna's high cheekbones, her violet eyes shining with profound devotion"),
        (65, "Yubelluna reported softly, her amber eyes filled with quiet devotion", "Yubelluna reported softly, her violet eyes filled with quiet devotion"),
        (105, "Yubelluna raised her golden staff, her amber eyes burning with sovereign pride", "Yubelluna raised her golden staff, her violet eyes burning with sovereign pride"),
        (192, "Sirzechs leaned forward, resting his chin on his hands, his amber eyes gleaming", "Sirzechs leaned forward, resting his chin on his hands, his blue-green eyes gleaming"),
        (212, "Sirzechs stepped up to Riser, his amber eyes shining", "Sirzechs stepped up to Riser, his blue-green eyes shining"),
        (227, "Sirzechs Lucifer murmured, his amber eyes shining with pride", "Sirzechs Lucifer murmured, his blue-green eyes shining with pride"),

        # Trihexa head count (Ch 180)
        (180, "The beast's seven heads reared back in unified agony", "The beast's six remaining heads reared back in unified agony"),

        # Solar Edge blade alloy (Ch 115)
        (115, "The blade, a masterwork of silvered steel crafted by the royal smiths of House Phenex", "The blade, a masterwork of volcanic basalt and Fallen-Ash alloy forged in the Kuoh crucible"),
        (115, "The silvered steel groaned. A blinding arc of white fire", "The dark basalt edge groaned. A blinding arc of white fire"),

        # Riser hair spelling consistency (blond -> golden)
        (212, "placing it gently upon Riser's blond brow.", "placing it gently upon Riser's golden brow."),
        (219, "whipped his blond hair across his brow.", "whipped his golden hair across his brow."),
        (234, "resting upon his blond brow.", "resting upon his golden brow."),
    ]
    for ch, old, new in fixes:
        replace_exact(ch, old, new)


def apply_group_b():
    # 1. Rewrite Ch 20 as evening arrival, vault calibration, perimeter drill & pre-dawn Ravel arrival
    ch20 = """# Chapter 20: First Light Over Kuoh

Twilight settled over the forested ridge above Kuoh Town as the evening rain thinned to a quiet silver mist.

Inside the newly warded subterranean training vault beneath the Kuoh manor, the air smelled of fresh mortar, cooling iron, and damp cedar. Riser stood at the center of the hexagonal stone floor, his charcoal coat draped neatly over a wooden weapon rack, dressed in a loose black linen training shirt with the sleeves rolled past his elbows.

Before him stood fourteen of his retainers in a disciplined semicircle, their travel gear already unpacked and stowed in the manor's residential wing. Even after the dimensional crossing from Lilith, not a single member of the household showed signs of fatigue.

"Before we step onto Kuoh Academy's grounds tomorrow morning, we calibrate our sensory discipline to the human realm," Riser said, his voice carrying cleanly across the stone chamber. "In the Underworld, ambient demonic mana hides minor leaks. Here, among half a million unshielded mortals and a dozen competing supernatural watchers, careless aura projection is an invitation to trouble."

Yubelluna stepped forward half a pace, tapping the ferrule of her silver staff lightly against the basalt floor. "The manor's isolation array suppresses internal combustion and mana resonance up to High-Class thresholds, my Lord. However, once any retainer leaves the estate boundary, the Sitri monitoring wards in town will register unmasked demonic signatures."

"Which is why none of you will leak a single spark outside these walls," Riser replied evenly. "Isla, Xuelan—step into the center ring. Half-speed sparring, zero elemental discharge. I want your strikes felt through bone and balance alone."

For the next two hours, the subterranean vault rang with the crisp, muted thuds of leather boots on slate and wooden practice weapons meeting stone-hard forearms. Riser moved steadily around the perimeter, correcting Karlamine's wrist angle on a low parry, adjusting Siris's stance so her meteoric weight stayed centered over her hips, and testing Ile and Nel's coordination with bare-handed deflections until the twin Pawns kept pace without breaking formation.

At the far bench, Mihae organized her portable apothecary chests, labeling glass vials of thermal-salve and ginseng restoratives by lantern light, while Burent and Marion inspected the tension cords on their travel crossbows and wire spools.

Near midnight, Riser dismissed the peerage to their quarters and ascended to the ground-floor veranda.

The rain had stopped completely. Below the wooded slope, Kuoh Town lay spread across the valley floor like a quiet carpet of amber streetlights and distant railway crossings. Above the rooftops, the dark sky was clear enough to show sharp pinpricks of autumn stars.

Riser rested one hand against a cedar pillar, letting his breathing slow as he checked the three active chambers of the Nirvana Crucible. The Ancestral Flame sat quiet and dense beneath his sternum; the Heat-Absorption Core cycled ambient mountain chill without effort; and Ember-Sight waited calmly behind his eyes.

*This town is a powder keg disguised as a sleepy suburb,* Riser thought, looking toward the distant dark smudge of forest where Kuoh Academy waited. *Fallen angels lurking near the shrines, a Gremory heiress playing at rebellion, and an unawakened Longinus walking to school with no idea what sleeps in his arm.*

He did not force an early scan through the mist. Tonight belonged to settling the house, anchoring the wards, and letting his household rest on solid ground.

Just before dawn, as pale grey light began to edge the eastern mountain ridge, a quiet chime sounded from the reception hall's private transit seal.

Riser walked inside to find Ravel stepping off the small household teleportation circle, flanked by two Phenex couriers carrying bound leather dispatch cases. Despite having worked through the night in Lilith to clear the final overseas filings, her posture was crisp, her blonde drills neat, and her reading spectacles gleaming in the lantern light.

"All customs receipts, Sitri protocol notices, and third-year academy transcripts are stamped and cleared, Brother," Ravel reported, handing him a slim leather portfolio. "Your courtesy appointment with Sona Sitri is confirmed for ten sharp."

"You didn't sleep," Riser noted mildly, accepting the portfolio and resting a warm hand briefly on her shoulder.

"I can sleep after you have met the Student Council," Ravel countered with a faint smile, already adjusting her cuffs. "Mihae prepared fresh tea in the dining loggia. Eat before the mist burns off—the driver has the vintage sedan fueled in the lower courtyard."

Riser glanced toward the tall east-facing windows. Pale golden light was finally cresting the distant hills, spilling across the damp pine needles and lighting the path toward the morning's opening move.
"""
    (CH_DIR / "chapter_020.md").write_text(ch20.strip() + "\n", encoding="utf-8")

    # 2. Update Ch 21 to include Ch 20's dawn Ember-Sight scan cleanly from the balcony/loggia
    old_ch21_anchor = (
        "Three slots turned in steady alignment: the Ancestral Phenex Flame anchoring his physical resilience and pure pyromancy; "
        "the Heat-Absorption Core digesting ambient thermal energy; and Ember-Sight providing absolute clarity over the town's unseen currents. "
        "The transition across realms had settled without spiritual recoil, leaving his demonic reserves brimming with quiet density."
    )
    new_ch21_block = old_ch21_anchor + """

Stepping briefly to the carved stone rail of the loggia before breakfast, Riser focused his willpower and engaged *Ember-Sight*. A faint golden ring flared around his amber pupils, unfolding the waking valley into a crisp web of thermal and spiritual signatures.

To the east, near an abandoned Shinto shrine nestled in a dark grove of pines, a cold, jagged aura of fallen angel light flickered beneath the trees—Raynare and her small cadre of Grigori scavengers, watching the roads like predatory birds. Turning his gaze toward the center of the valley, Riser locked onto an overgrown Western-style building on the edge of Kuoh Academy's campus, where four distinct demonic signatures hummed: Rias Gremory's broad crimson flare, Akeno Himejima's layered flame hiding sharp sparks of holy lightning, Kiba Yuuto's pale wind, and Koneko Toujou's dense senjutsu stone. And walking along the lower road in a wrinkled uniform was a fifth, erratic signature—Issei Hyoudou, with a rhythmic draconic heartbeat slumbering inside his left wrist.

*Rias hasn't even begun to train him,* Riser noted coldly, releasing *Ember-Sight* as footsteps approached behind him."""
    replace_exact(21, old_ch21_anchor, new_ch21_block)

    # 3. Fix Ch 45 scene order (move Old Schoolhouse pre-bell huddle before Grayfia's bell & "Let the game begin!")
    ch45_p = CH_DIR / "chapter_045.md"
    ch45_txt = ch45_p.read_text(encoding="utf-8")
    part_bell_marker = '"The preparation period has expired," Grayfia announced. "Combatants, deploy."'
    part_huddle_marker = "Inside the Old Schoolhouse, the final seconds before the bell were suffocated by tense anticipation."
    part_after_begin = "Instantly, the battlefield came alive."
    part_end_line = "Then, Grayfia's voice thundered from the heavens, and the three bells of fate tolled across the dimensional replica."

    idx_bell = ch45_txt.index(part_bell_marker)
    idx_after_begin = ch45_txt.index(part_after_begin)
    idx_huddle = ch45_txt.index(part_huddle_marker)
    idx_end = ch45_txt.index(part_end_line)

    intro = ch45_txt[:idx_bell].strip()
    bell_and_begin = ch45_txt[idx_bell:idx_after_begin].strip()
    combat_start = ch45_txt[idx_after_begin:idx_huddle].strip()
    huddle_body = ch45_txt[idx_huddle:idx_end].strip()

    ch45_new = "\n\n".join([intro, huddle_body, bell_and_begin, combat_start]) + "\n"
    ch45_p.write_text(ch45_new, encoding="utf-8")

    # 4. Fix Ch 46 duplicate roof bombardment / Akeno lightning sequence cleanly while keeping >= 1,050 words
    ch46_new = """# Chapter 46: The Chessboard of Floating Spires

The central courtyard of Kuoh Academy became a crossfire of elemental destruction.

Kiba Yuuto sprinted across the gravel path, his speed turning his body into a blur of grey school uniform and flashing steel. He had spent two weeks in the mountains drilling his linear acceleration until his calves bled, and now he moved at twice the velocity he had displayed during Riser's initial visit. He aimed straight for the main academic building, intending to breach the rear entrance and flank the Phenex command post.

*Crack!*

A three-foot spike of azure ice punched through the asphalt two inches in front of Kiba's boot, showering his trousers in razor-sharp frost.

Kiba threw himself into a forward roll, coming up with his silver sword raised in a parry.

High on the roof of the science block, Marion stood behind the concrete parapet with her long-range elemental cannon rested across the ledge. She chambered a fresh cylinder of compressed blue mana, her sharp eyes tracking Kiba through a runic sighting scope. Beside her, Burent adjusted the elevation gear of her heavy flame mortar, launching three compressed spheres of orange fire in a high arc toward the bicycle shed where Kiba tried to regroup.

*Boom! Boom! Boom!*

The detonations tore through the corrugated metal roofs and courtyard gravel, scattering burning embers and scorched earth across the pavement. Every time Kiba tried to build linear momentum, another ice lance shattered the flagstones ahead of him or an explosive mortar shell tore up his sprint angle with mathematical precision.

"Target has shifted toward the central fountain," Marion reported calmly into her throat microphone. "His acceleration is decreasing by twelve percent. The ambient heat is exhausting his leg muscles."

"Understood," Burent replied, racking a heavy explosive slug into her chamber. "Funneling him toward Karlamine's sector."

Down by the circular stone fountain, Kiba threw himself behind the masonry rim, breathing hard as sweat mixed with grey soot across his cheeks. He summoned three separate holy-eroded broadswords to deflect falling shrapnel, yet every exit lane he tested snapped shut under synchronized crossfire.

"They aren't trying to hit me," Kiba realized, his pulse racing with cold clarity. "They're herding me like cattle! They're forcing me toward the eastern wing!"

"Their artillery has overlapping fields of fire!" he shouted into his communication earpiece. "President, I'm pinned down fifty yards from the main building! I can't break through without cover!"

"Akeno, suppress the roof!" Rias's voice crackled through the crystal from the Old Schoolhouse.

Above the pine trees, Akeno dove through the artificial cloud bank, her priestess robes fluttering as she wove a broad golden magic circle across the night sky. "Thunder, heed my call! Smite the towers of flame!"

A jagged cascading waterfall of yellow lightning roared down from the clouds, aimed squarely at Marion's artillery nest on the science roof.

Before the lightning could strike the tiles, the twin Pawns, Ile and Nel, sprinted across the courtyard lawn with crisp synchronization. They drove two heavy basalt stakes into the soil and locked their fingers into a mutual warding weave, raising a glowing orange basalt dome fifty feet above the science building.

The lightning crashed straight into the floating stone array, discharging in frantic yellow branches that vibrated down the stakes into the damp earth without scorching a single roof tile.

"Artillery protected!" Nel called up toward the hovering Queen with a bright, mocking wave. "Thank you for the mana, Lady Priestess! Our basalt battery is fully charged, and your lightning density is under sixty percent!"

Akeno's violet eyes widened in disbelief. Her lightning—the fearsome elemental authority that had terrified stray devils and rival peerages across Kuoh—had been caught and grounded by two low-ranking Pawns using disciplined runic engineering.

"Advance along corridor two," Ravel's voice chimed cleanly through their earpieces from the pavilion. "Kiba's retreat vector is blocked. Karlamine is closing from the fountain."

From the northern colonnade, Karlamine stepped out into the drifting smoke, her hand resting lightly upon the hilt of *Solar Edge* as she began sealing Kiba's last escape route.

Meanwhile, on the eastern flank, Koneko Toujou had bypassed the open lawn entirely, using the dense hedge line of the sports field to slip toward the gym corridor.

Her small boots made zero sound on the wet grass. Her golden cat eyes glowed in the shadows, tracking the heat signatures inside the covered colonnade. She knew she was outmatched in magical casting, but in raw, close-quarters physical force, she had never met a devil who could withstand her senjutsu-infused fists.

She rounded the corner of the brick storage shed, leaping forward with a low, earth-shattering dropkick aimed at the support pillar of the corridor.

*Clang!*

A wall of dark, meteoric iron dropped out of nowhere, blocking her kick in mid-air.

Koneko's boot struck the flat of a six-foot greatsword with the force of an oncoming train. The shockwave blew the surrounding hydrangeas to shreds, cracking the concrete paving beneath the defender's boots.

Standing behind the broad iron blade, holding it steady with two gauntleted hands, was Siris.

The Phenex Knight grinned down at the small nekomata, her blonde hair whipped by the backdraft, her plate armor gleaming with dull crimson runes.

"Nice kick, kitten," Siris grunted, her muscles tightening beneath her steel pauldrons. "Now let's see how much weight you can carry."
"""
    (CH_DIR / "chapter_046.md").write_text(ch46_new.strip() + "\n", encoding="utf-8")

    # 5. Fix Ch 98 duplicate Loki arrival / balcony overlap while keeping >= 1,020 words
    ch98_new = """# Chapter 98: Loki's Green-Faced Malice

Odin's grin vanished in an instant.

The atmospheric temperature inside the grand auditorium dropped forty degrees in the span of three heartbeats.

A bitter, unnatural chill swept through the room—not gradual cooling, but a predatory invasion of primordial winter. Frost crept across the polished marble floor in jagged, crystalline veins at ten feet per second, blooming across the tall stained-glass windows in spidery sheets. Water in the porcelain cups froze solid, cracking the ceramic with sharp pops, while the ironwood legs of the diplomatic tables groaned and split under the thermal shock. Every exhalation from the delegates turned into pale ice crystals that fell like hail.

"Lord Odin!" Rossweisse cried out, raising her Valkyrie staff as an intricate, defensive runic circle of Asgardian gold flared around her boots. "The dimensional boundary above the academy has suffered a catastrophic breach! An external authority is overriding the multi-layered wards!"

"Alert the vanguard!" Michael commanded, rising from his chair as his twelve golden wings unfolded in majestic brilliance. The Seraphim paladins snapped into a tight perimeter around the Chief Seraph, their silver poleaxes crackling with holy radiance to hold back the advancing ice.

Sirzechs Lucifer stood from the triangular table, his crimson overcoat billowing as his demonic aura flared to life. "Grayfia! Evacuate the junior delegates!"

"At once, Lord Sirzechs," Grayfia responded, her hands moving in rapid spatial gestures as emergency teleportation circles lit up beneath the gallery tiers.

Above the central dais, the reinforced stone ceiling did not merely crack; it unraveled into a shower of frozen stone blocks.

A towering, circular rift tore open through the masonry, framed by swirling ribbons of sickly emerald fog and jagged black ice. From the howling vortex descended a figure suspended upon an updraft of freezing northern gale.

It was Loki, the Norse God of Mischief.

He was slender, pale, and clad in flowing green robes embroidered with sinister, serpent-like runic scripts. A golden circlet pulsing with malevolent Asgardian seidr rested upon his dark, slicked-back hair, framing a face twisted into vicious amusement. His sharp emerald eyes burned with apocalyptic malice as he looked down upon the gathered leaders of the Three Factions.

"What a pathetic, sickening sight," Loki sneered, his voice grating like rusted iron scraped across stone. "The great devil Satans, the Chief Seraph of Heaven, and the Governor of the Fallen... groveling like frightened cattle over parchment and ink! And worst of all... the Allfather of Asgard, sitting among them like a doddering old drunkard!"

Odin stood slowly from his chair. His casual, buffoonish demeanor had vanished completely.

The single blue eye beneath his traveler's hat burned with cold divine fury. The wolf-pelt mantle across his broad shoulders bristled, and a low rumble of thunder vibrated through the floorboards as he stared at his rogue god.

"Loki," Odin spoke, his voice dropping into a register that made the stone pillars tremble. "You have broken the sovereign decree of Asgard. You have brought northern sorcery into foreign territory during an international peace conference. Withdraw to Asgard this instant, or I will feed your bones to Geri and Freki."

Loki threw his head back, laughing with hysterical mockery as emerald runes flared around his sleeves.

"Withdraw? To your stagnant mead-halls, old man? While the cosmos rots in comfortable decay?" Loki snarled, spreading his arms wide. "The biblical God is dead! The original Satans are dust! Ragnarok was written in the stars before your eye was plucked! These weaklings seek peace because they fear the end—today, the blood of the Three Factions and the Allfather shall water the roots of Yggdrasil!"

From the premier balcony, Riser observed the rogue god with cold, analytical detachment.

Through *Ember-Sight*, he saw instantly why the multi-layered summit wards had failed: Loki was channeling an Asgardian entropic field—a conceptual winter that attacked the energetic links of spells directly, freezing the flow of mana until barriers turned brittle and snapped like dry twigs.

"He did not come alone," Riser murmured to Karlamine. "Look at the rift."

"Lord Riser!" Karlamine stepped forward, her rapier partially drawn. "The beasts!"

Down on the summit floor, Rossweisse's silver staff vibrated violently as she identified the sinister green runes swirling around Loki's golden circlet.

"The Runes of Naglfar!" the Valkyrie cried out, her voice tight with ancient horror. "He has bound his seidr to the ship of corpses! He is drawing upon the frozen tides of Niflheim to feed the beasts!"

Odin slammed the butt of his staff against the floor, raising a wall of golden Norse runes to shield the retreating diplomats. "Beware their jaws, Sirzechs! Michael! Those are not wild animals—those are the direct whelps of Fenrir! A single scratch from their teeth will rot a god's flesh and turn devil regeneration into poison!"

Within the churning emerald fog above the ceiling, four pairs of glowing blood-red eyes ignited in the darkness.

A beat later, four towering silhouettes plunged through the shattered rift onto the summit floor.
"""
    (CH_DIR / "chapter_098.md").write_text(ch98_new.strip() + "\n", encoding="utf-8")

    # 6. Fix Ch 199 duplicate second-half Xuelan combo -> Isla & Xuelan crush Spartan shield-wall (keeping 4 total eliminations before Ch 200)
    ch199_part1 = "\n\n".join((CH_DIR / "chapter_199.md").read_text(encoding="utf-8").split("\n\n")[:22])
    ch199_part2 = """The sudden destruction of their frontline champions shattered the psychological certainty of the Spartan formation.

For millennia, the phalanx of Ares had relied on the belief that no demonic force could crack their interlocking bronze wall from the front. Yet in less than two minutes, Karlamine had dismantled their flanking Knights, and Xuelan had reduced two of their proudest heavy broadswords to glittering dust.

"Close ranks!" Leonidas II barked from the rear ridge, hammering the butt of his spear against the marble. "Lock shields! Do not let the Rook carry momentum inside the phalanx!"

Eight remaining Spartan hoplites snapped their heavy round shields together in a tight semicircle, bracing the lower rims against the stone and thrusting eight long bronze spears outward like a wall of iron thorns. From behind the shields, two lesser officers chanted a war-hymn of Olympus, turning the bronze surfaces dull crimson with shared physical reinforcement.

"Hold the edge, Xuelan," Isla said calmly, stepping smoothly up beside her fellow Rook. She unslung her broad basalt tower shield from her forearm, planting its thick stone rim squarely into the cracked marble with a dull, heavy thud.

"They think locking shields makes them a mountain," Xuelan replied, rolling her shoulders as blue frost and golden flame swirled lightly around her twin gauntlets. "Let's show them what happens when real stone pushes back."

The two Phenex Rooks did not charge recklessly onto the spear points. They moved in lockstep—Isla a half-stride ahead as the moving fortress, Xuelan tucked tightly behind her shoulder.

When the eight Spartan spears thrust forward in unison to skewer Isla's flank, the hardened tips struck the face of her basalt shield. Sixty percent of the impact force dispersed instantly into the stone beneath Isla's boots, sending pale dust puffing from the cracks without pushing her back an inch.

Before the hoplites could retract their shafts, Xuelan stepped around Isla's right edge and drove a sharp, open-palm shockwave of compressed heat directly into the center of their locked shield rims.

*Boom!*

She did not strike to shatter bone; she struck to break geometry. The sudden pulse of superheated air wedged between the overlapping bronze shields, blasting the eight Spartans apart across the marble plateau and forcing three of them onto their knees as their spear formation buckled.

"Follow through—don't give them time to reform!" Ravel's clear voice echoed inside their earpieces from the tactical slate. "Drive them back toward the olive grove! Marion's silk lines are anchored along the tree trunks!"

Isla slammed her heavy iron boot down, sending a localized seismic tremor rippling across the flagstones that tripped the retreating Spartans' footing and pushed the entire eight-man line backward off the open marble terrace into the waiting shadows of the trees.

Xuelan raised her steaming gauntlet, trading a crisp high-five with Isla that echoed like a pistol shot across the plateau. "Let them call for their war god. House Phenex holds this ground."
"""
    (CH_DIR / "chapter_199.md").write_text(ch199_part1.strip() + "\n\n" + ch199_part2.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    apply_group_a()
    apply_group_b()
    print("Applied Group A and Group B fixes successfully!")
