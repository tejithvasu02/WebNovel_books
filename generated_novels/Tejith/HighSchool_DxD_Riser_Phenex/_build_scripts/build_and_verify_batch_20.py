import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

def verify_chapter(num, title, text):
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
    return full_text, words

# ==============================================================================
# CHAPTER 195
# ==============================================================================
ch195_title = "Team Phoenix Registers"
ch195_content = """
The grand tournament registration pavilion in the central plaza of Lilith was a scene of dazzling international splendor. 

Constructed from polished white limestone and roofed with banners woven from enchanted silk, the pavilion bustled with the representatives of seventy-two mythological factions. Scribes from Asgard sat beside bronze-armored heralds from Mount Olympus, while celestial bureaucrats from the Jade Palace stamped registration seals alongside winged angelic registrars from Heaven. The air hummed with the multilingual chatter of gods, heroes, and demonic lords, creating an atmosphere charged with high-stakes anticipation.

At precisely ten in the morning, Riser Phenex stepped onto the elevated marble dais of the registration pavilion.

He was flanked by his Queen, Yubelluna, and his tactical manager, Ravel. Riser wore a tailored charcoal three-piece suit cut from enchanted wool, with gold cufflinks bearing the twin firebird sigil of House Phenex and a crimson silk cravat pinned with a small star-ruby. His posture was straight, calm, and effortlessly regal, radiating the unhurried authority of a sovereign who had stood on the front lines of an apocalypse and walked away victorious.

The head registrar—a senior devil magistrate from the House of Astaroth, wearing the gold spectacles of the International Rating Game Committee—rose immediately to his feet, executing a deep, formal bow.

"Lord Riser Phenex," the magistrate greeted, his hands trembling slightly with professional reverence as he smoothed a sheet of enchanted parchment across the desk. "It is an immense honor. The entire committee has been awaiting the arrival of House Phenex. May we confirm your official team designation and roster for the premier bracket?"

"Team Sol Phenex," Riser replied, his baritone voice carrying effortlessly across the crowded pavilion, silencing the ambient conversations of nearby foreign delegations. "King: Riser Phenex. Queen: Yubelluna. Knights: Karlamine and Siris. Rooks: Isla and Xuelan. Bishops: Ravel Phenex and Mihae. Pawns: Burent, Marion, Shuriya, Ile, Nel, Ni, Li, and Mira. All fifteen retainers are registered under the ancestral charter of House Phenex, fully certified under the Keter Formula piece-value regulations."

Ravel stepped forward, placing a polished leather folio upon the desk. Inside was the complete biometric and magical telemetry of all fifteen retainers, accompanied by the alchemical inspection certificates issued by the Devil Council's military bureau.

The magistrate adjusted his spectacles, his eyes scanning the documents with intense admiration. "Fifteen registered pieces, zero external mercenaries, zero borrowed gods. An authentic household peerage operating under pure sovereign harmony. The committee confirms your eligibility with top-seed status in Quadrant Alpha."

The registrar dipped an enchanted brass stylus into a vial of molten golden ink, pressing his official signet against the parchment. A brilliant flash of amber light erupted from the document, burning the solar firebird crest deep into the registration registry stone embedded in the pavilion floor.

Across the registration hall, foreign scouts and mythic champions turned to stare in dead silence.

A contingent of Greek hoplites under the banner of Ares lowered their bronze spears, their eyes widening as they recognized the young devil who had decapitated Trihexa's third head and flown alongside Great Red. Beside them, Norse einherjar with braided blond beards exchanged solemn, respectful nods, recognizing a warrior whose strength had been tempered in the fires of true combat.

Riser did not acknowledge the stares, nor did he indulge in boastful displays. He signed his name upon the final charter with a smooth, elegant flourish of his fountain pen, blew lightly on the ink to dry it, and turned to Ravel.

"The seal is set," Riser said, his voice quiet and steady. "Have the retainers assemble in the armory. We begin our equipment inspections before the opening bell."

"Right away, brother," Ravel answered with a proud smile, gathering her ledgers as they departed the pavilion under the reverent gaze of the gathered realms.
"""

# ==============================================================================
# CHAPTER 196
# ==============================================================================
ch196_title = "Custom Forged Master-Armor"
ch196_content = """
In the subterranean armory of the Phenex estate, the heat from the alchemical hearths radiated with the warm, comforting intensity of a volcanic spring.

Racks of newly forged battle regalia lined the stone walls, reflecting the golden torchlight from their mirror-polished surfaces. Under the personal supervision of Lord Phenex and the master alchemists of the clan foundries, every piece of armor for the fifteen retainers had been completely redesigned and remanufactured following the lessons learned during the Trihexa war.

No longer were their breastplates forged from standard underworld steel; they were cast from an advanced basalt-adamantine alloy, inlaid with ultra-fine threads of pure Phoenix gold that conducted solar mana with zero thermal dissipation.

Isla stood at the center of the armory, adjusting the reinforced leather harness of her newly minted tower shield. 

The shield was a masterpiece of dwarven-devil hybrid engineering. Standing five feet high and three feet wide, its surface was carved from high-density basalt, polished to a dark obsidian sheen and etched with the interlocking Norse runes of Uruz and Berkana. 

"The weight distribution is extraordinary, Lord Riser," Isla remarked, testing the shield's balance with a crisp shoulder plant against an iron dummy. The impact produced a dull, heavy thud, but Isla's boots remained firmly rooted to the flagstones. "In our previous matches, deflecting a heavy blunt strike sent shockwaves into my collarbone. Now, the impact feels as though it flows straight into the floor."

"That is the runic grounding matrix," Riser explained, walking up to inspect the shield's center boss. He tapped the glowing gold inlay with his knuckle. "The rune Uruz provides unbreakable primal mass, while the Berkana channels excess kinetic momentum downward through the anchor spikes into the terrain. When you brace, you are not merely standing on stone; you become the mountain itself."

Beside Isla, Xuelan strapped on her newly forged cestus. The heavy iron-plated gauntlets were inlaid with twin channels of glacial blue sapphire and solar ruby, allowing her to cycle between sub-zero frost and blinding Phenex flame with a single flex of her fingers.

Karlamine drew her revised rapier, holding the slender blade horizontally before her eyes. The steel was so thin it seemed almost transparent, yet when she channeled a spark of her solar mana along the fuller, the blade vibrated at high frequency, emitting a clear, musical hum that sliced through the air with effortless sharpness.

"The balance point has shifted two inches toward the guard," Karlamine observed with a bright smile. "My thrust velocity will increase by fifteen percent without fatiguing my wrist."

Siris rested her heavy meteoric greatsword across her shoulder, admiring the runic etchings along its broad blade. "And this broadsword feels like an executioner's dream. Even an armored giant would be sliced clean in two."

Across the armory, Burent, Marion, Shuriya, and the remaining Pawns were calibrating their specialized gear. Burent loaded fresh twenty-round magazines of cold-iron bolts tipped with explosive alchemical charges into her twin repeating crossbows; Marion checked the tensile strength of her silvered wires; and Shuriya tested the heat retention of her basalt cinder-chains.

Riser surveyed his fifteen retainers, feeling the quiet satisfaction of a commander whose army was equipped to perfection.

"You have trained your bodies to the limit," Riser addressed them, his baritone ringing through the stone chamber. "Now, your weapons match the caliber of your spirits. In this tournament, the world will see that House Phenex does not rely on fortune. We rely on preparation, discipline, and absolute mastery."
"""

# ==============================================================================
# CHAPTER 197
# ==============================================================================
ch197_title = "Opening Round in Mount Olympus"
ch197_content = """
The transition through the dimensional portal was smooth, marked only by a gentle hum of spatial compression as the Keter Formula generated the pocket realm.

When the light cleared, Team Sol Phenex found themselves standing upon the sun-drenched marble plateau of **The Thermopylae Basin**, high within the simulated mythological landscape of Mount Olympus.

The terrain was breathtaking in its classical grandeur. A broad plateau of polished white marble and limestone flagstones stretched three miles wide, dotted with towering Corinthian columns, ruined temples dedicated to ancient gods, and groves of ancient gnarled olive trees whose silver-green leaves rustled in the dry Mediterranean breeze. To the south, sheer granite cliffs plunged four thousand feet into the foaming, azure waters of the Aegean Sea, while to the north, a narrow mountain gorge flanked by razor-sharp rock faces formed a natural strategic bottleneck.

Across the sunlit plateau, three hundred yards away, their first-round opponents stood assembled in rigid, terrifying battle order.

**Team Spartan Iron**.

Commanded by Leonidas II, the direct descendant of the legendary king of Sparta and the premier mortal champion of Ares, the twelve hoplites presented an impenetrable wall of martial power. They wore heavy bronze cuirasses polished to a dark golden glow, greaves etched with the fierce visage of the war god, and crested Corinthian helmets that completely concealed their faces, leaving only the fierce gleam of their eyes visible through narrow slit visors.

In their left hands, they held heavy bronze aspis shields, three feet wide and reinforced with divine enchantments that dispersed magical bombardment. In their right hands, they gripped nine-foot dory spears tipped with leaf-shaped bronze heads that hummed with Ares's bloodthirsty blessing.

Above the battlefield, the booming voice of the tournament announcer—a high-ranking angelic herald named Zephon—echoed across the heavens, broadcast to billions of spectators across every mythological realm.

"Welcome, citizens of the cosmos, to Round One of the Azazel Cup!" Zephon's voice resonated with divine thunder. "In the northern quadrant, we present the premier phalanx of Olympus, the unyielding wall of Ares: Team Spartan Iron! Facing them is the sovereign vanguard of the Underworld, the unbroken victors of the Trihexa breach: Team Sol Phenex!"

The roar of cheering crowds from the spectator dimensions echoed faintly through the sky like distant summer thunder.

"Match rules: complete incapacitation or boundary expulsion! Killing strikes strictly prohibited! Combatants, ready your weapons... Match start!"

With a synchronized roar that shook the marble colonnades, the twelve Spartan hoplites slammed their spears against their bronze shields.

"Spartans, lock shields!" Leonidas II bellowed, his voice rough as grinding stones. "Advance in locked phalanx! Pin the devils against the sea cliffs and drive them into the Aegean!"

The Spartans moved forward as a single, terrifying organism, their boots stamping against the marble in rhythmic, earth-shaking unison. Their bronze shields overlapped with airtight precision, creating an impenetrable wall of metal from which nine-foot spears bristled outward like the spines of an armored porcupine.

Riser stood calmly upon a raised temple portico, his hands resting lightly on the balustrade, his amber eyes dissecting the advance with cold, mathematical precision.

"They believe their bronze is unyielding," Riser said softly, his voice cutting through the stamping of boots. "Karlamine. Show the Greeks how a Phenex Knight moves."

Karlamine stepped forward, unfastening the silver clasp of her travel cape, her slender rapier drawing from its scabbard with a crisp, whispering hiss of tempered steel.

"By your command, my King," Karlamine replied, her lips curving into a sharp, confident smile as she blurred into high-speed motion across the marble floor.
"""

# ==============================================================================
# CHAPTER 198
# ==============================================================================
ch198_title = "Karlamine Outduels the Spartan Knights"
ch198_content = """
Karlamine moved across the white marble plateau not like an armored soldier, but like a ribbon of golden silk caught in a gale.

Her boots barely touched the limestone flagstones as her flame-enhanced mobility engaged. Within the span of two heartbeats, she had crossed two hundred yards of open ground, entering the striking radius of the Spartan phalanx with blinding, fluid acceleration.

"First rank, thrust!" the Spartan right-flank commander roared.

Three bronze spears lunged forward simultaneously, their enchanted tips whistling through the air in a synchronized triangle designed to skewer Karlamine's chest, throat, and hip. The combined force was enough to punch through an enchanted iron gate.

Karlamine did not attempt to block.

With a movement of breathtaking elegance, she executed a rapid half-pivot, dropping her center of gravity by six inches. The three bronze spears grazed past her shoulder armor, missing her flesh by less than an inch.

In the same continuous motion, Karlamine's slender rapier flashed in a high-frequency arc.

The tip of her blade, superheated by her refined solar mana, struck the wooden shaft of the center spear. The enchanted wood did not splinter; it was sliced through with the effortless precision of a hot wire passing through butter. The severed spearhead tumbled harmlessly to the marble floor.

Before the disarmed hoplite could recover his balance, Karlamine stepped inside his guard.

She reversed her grip, driving the pommel of her rapier straight into the bronze visor of his helmet. The impact was clean, focused, and delivered with the sharp, jarring force of an alchemical punch. The Spartan's head snapped backward, his eyes rolling back into his skull as he collapsed onto his shield, rendered unconscious before his knees touched the flagstones.

"First piece disabled!" Zephon's announcer crystal chimed in the sky.

The adjacent Spartan hoplite bellowed in fury, dropping his spear and drawing a heavy bronze xiphos sword, swinging it in a vicious horizontal sweep aimed at Karlamine's neck.

Karlamine did not retreat. Under Riser's rigorous instruction in the volcanic caldera, she had drilled against heavier broadswords for hundreds of hours. She raised her rapier in a high parry, catching the bronze blade near her crossguard.

As the blades met, Karlamine channeled an ultra-dense pulse of Phenex solar vibration through the steel.

The high-frequency thermal vibration traveled down the bronze blade like an electric charge. The Spartan felt his hand turn numb as the bronze hilt superheated to three hundred degrees in a fraction of a second. His fingers instinctively released the burning grip, leaving his chest completely exposed.

Karlamine spun with fluid grace, delivering a sweeping low kick that swept the hoplite's legs out from under him, sending his heavy bronze bulk crashing onto his back. She pressed the glowing tip of her rapier against the seam of his throat armor.

"Surrender, warrior," Karlamine said calmly, her grey eyes cool and steady behind her bangs. "Your phalanx is already broken."

The Spartan looked up at the elegant devil knight, feeling the blistering heat radiating from her blade, and lowered his hands in honorable submission.

"Second Spartan piece retired!" the crystal announced.

Across the spectator galleries in Olympus, Ares sat forward in his golden throne, his fists clenching around his armrests as he stared at the screen. "That girl isn't relying on devil magic," Ares growled, his fierce eyes wide with disbelief. "She is reading the spear vectors before my men even commit to their thrusts! Who taught a Phenex noble to duel with that level of precision?"

Up on the marble portico, Riser smiled faintly, watching his Knight dismantle the pride of Sparta with effortless grace.
"""

# ==============================================================================
# CHAPTER 199
# ==============================================================================
ch199_title = "Xuelan's Frost-Flame Shatters Bronze"
ch199_content = """
Enraged by the rapid elimination of their right flank, two towering Spartan champions—veterans of the Peloponnesian campaigns who had been elevated to heroic status by Ares—broke from the center formation.

They abandoned their long spears, drawing two-handed bronze broadswords that glowed with a dark, blood-red divine aura. With earth-shaking battle cries, they leaped twenty feet into the air, bringing their heavy blades down in an overhead execution strike aimed directly at Karlamine's exposed back.

"Karlamine, clear!" a booming voice shouted from the left.

Karlamine did not even look back; she ducked smoothly, trusting her comrade implicitly as she rolled out of the impact zone.

Dropping from the sky like a fallen meteor, Xuelan landed directly between the two descending Spartans. Her heavy iron boots cracked the marble flagstones beneath her feet, sending spiderweb fissures racing ten yards across the plateau.

"Rook piece, Xuelan!" the Chinese devil warrior announced, her dark hair whipping in the gale as she raised her iron-plated cestus with both hands.

The two Spartan broadswords crashed down upon her raised forearms simultaneously.

The resulting impact produced a deafening metallic clang that resonated across the entire basin. Had Xuelan been an ordinary devil, the sheer downward force of two divine bronze blades would have crushed her collarbones and driven her into the dirt.

Yet Xuelan did not budge an inch.

Within her left gauntlet, the glacial blue sapphire flared to life. An aura of absolute sub-zero frost erupted from the iron plates, encasing the two bronze broadswords in a thick layer of crystalline permafrost. The divine bronze, supercooled to negative two hundred degrees in a split second, underwent rapid molecular contraction, turning brittle and fragile like thin glass.

"Frost binds," Xuelan whispered with a sharp grin.

Simultaneously, within her right gauntlet, the solar ruby detonated with blinding golden flame.

"Flame shatters!"

Xuelan drove her right fist forward in a blinding double-punch that struck the flats of both frozen broadswords.

The thermal shock between absolute frost and ten-thousand-degree solar flame tore the crystalline bronze apart. With a sound like shattering ice, both heavy broadswords exploded into hundreds of harmless bronze shards that showered across the marble flagstones.

Before the stunned Spartans could comprehend the destruction of their divine weapons, Xuelan stepped inside their reach.

She pivoted smoothly on her heel, driving her left elbow into the sternum of the first warrior, then snapped her right palm into the chin of the second. The combined impact sent both six-foot-four champions flying thirty yards through the air, crashing through a row of decorative Corinthian columns before tumbling limp into an olive grove.

"Two more Spartan pieces incapacitated!" Zephon's voice announced from the clouds, accompanied by a chorus of gasps from the mythological viewing boxes. "Team Sol Phenex has dismantled four frontline champions without suffering a single scratch!"

Isla stepped up beside Xuelan, resting her basalt tower shield against the marble with a satisfied grunt. "Clean work, sister. Though you broke their blades so thoroughly that our foundry teams won't even be able to melt them down for scrap."

Xuelan laughed, wiping a streak of frost from her gauntlet. "A broken sword cannot be raised a second time, Isla. Let them pick up the pieces in the infirmary."
"""

# ==============================================================================
# CHAPTER 200
# ==============================================================================
ch200_title = "Marion's Puppet Armies on the Plain"
ch200_content = """
With four of their frontline champions eliminated in less than two minutes, the remaining eight Spartans realized that standard phalanx tactics were useless against the overwhelming individual mastery of the Phenex retainers.

Leonidas II raised his blood-red standard, his voice cutting through the dust of shattered columns.

"Regroup on the eastern redoubt!" Leonidas commanded. "Form defensive square around the temple ruins! Auxiliary skirmishers, deploy javelins and suppress their vanguard!"

The surviving hoplites fell back in disciplined order, retreating toward a ruined temple of Apollo situated between two sheer limestone ridges. Their auxiliary javelin throwers unslung bundles of five-foot bronze darts, preparing to unleash an aerial barrage that would blanket the plateau in divine fire.

"They are attempting to turtle in the high ground, Lady Ravel," Marion reported calmly from the middle terrace.

The young Pawn stood upon a broken marble altar, her slender fingers already twitching with delicate, spider-like dexterity. From the alchemical pouches at her waist, dozens of miniature basalt joint-frames detached, expanding rapidly as they hit the ground until they formed twenty-four life-sized wooden and stone combat puppets, their joints wrapped in flexible Phoenix gold cords.

Ravel observed the Spartan retreat through her tactical scrying grid, her stylus marking the choke points with cold precision. "Do not let them establish a fortified square, Marion. Channel their retreat toward the western gully where their shield overlap is broken."

"Understood, Lady Ravel," Marion whispered, her dark eyes focusing intently.

Marion swung her hands forward in an intricate pattern.

Hundreds of ultra-thin silvered wires, invisible to the naked eye and dipped in conductive solar oil, snapped taut across the plateau. The twenty-four basalt puppets sprang into motion with horrifying, mechanical speed. They did not attack the hoplites directly; instead, they moved in synchronized flanking arcs, dragging the silver wires along the ground to form an expanding web of trip-lines and barrier fences.

Whenever a Spartan hoplite attempted to step backward toward the temple ruins, the silver wires caught his greaves, jerking his legs from beneath him and forcing him to break formation.

At the same time, the puppets raised miniature crossbows mounted on their forearms, discharging volleys of low-impact alchemical smoke pellets that bathed the temple approach in dense, sulfurous yellow fog. The Spartans' line of sight was completely erased; their shouted commands were swallowed by the hissing smoke, and their locked square fractured into isolated, disoriented pockets of two and three men.

"The web is complete, Lady Ravel," Marion reported, her fingers holding the tension of twenty-four puppets with effortless grace. "The Spartan King is isolated at the canyon entrance."

Up on the high ruined colonnade three miles to the west, Burent knelt behind a marble balustrade, resting the long barrel of her customized obsidian heavy crossbow against the stone.

"Target acquired," Burent reported through the link, her voice as flat and steady as frozen ice.
"""

# ==============================================================================
# CHAPTER 201
# ==============================================================================
ch201_title = "Burent's Snipe Across Three Miles"
ch201_content = """
Three miles was an impossible distance for conventional archery.

Between Burent's perch on the western colonnade and the narrow canyon mouth where Leonidas II stood, the air was disrupted by rising thermal updrafts from the marble plateau, shifting crosswinds from the Aegean Sea, and localized gravitational shears generated by the Keter Formula. To hit a target at that range required more than keen eyesight; it required a complete sensory synchronization with the atmospheric currents of the world.

Burent closed her left eye, leaning her cheek against the smooth walnut stock of her heavy crossbow.

Inside her skull, the mental link to Ravel's tactical scrying array fed real-time wind shear data directly into her visual cortex. Simultaneously, the third slot of Riser's Nirvana Crucible—the omnidirectional Ember-Sight that he shared with his retainers through their peerage bond—illuminated the battlefield like a thermal wireframe.

Through the dense sulfurous smoke deployed by Marion's puppets, Burent saw the distinct, blazing red thermal silhouette of Leonidas II. The Spartan King was barking orders, his bronze shield raised as he attempted to rally his disoriented men.

Burent's breathing slowed, her heart rate dropping to forty beats per minute.

She drew the bowstring back with a smooth, practiced pull of her cocking lever, seating an alchemically balanced bolt of cold-iron into the groove. The bolt was inscribed with microscopic wind-cutting runes and tipped with a concentrated pellet of white-gold solar plasma.

"Wind speed: twelve knots from the southwest," Burent whispered to herself. "Thermal lift: plus four degrees. Gravity variance: zero-point-zero-two."

She adjusted the elevation dial on her obsidian scope by three micro-clicks.

She waited for the precise heartbeat between the ocean gusts, when the air over the gorge went momentarily still.

She squeezed the hair-trigger.

The heavy crossbow discharged with a soft, pneumatic snap.

The cold-iron bolt left the rail at Mach 6, wrapping itself in a needle-thin cone of compressed golden fire that punched a clean, circular hole through the sulfurous smoke. The projectile did not drop with gravity; the wind-cutting runes held its trajectory in a laser-straight horizontal vector that crossed three miles of open terrain in less than half a second.

Down at the canyon mouth, Leonidas II felt a sudden, instinctive dread that made the short hairs on his neck stand on end.

He began to swing his heavy bronze shield around to cover his chest—

Too late.

The golden bolt struck the exact center of his shield boss. The concentrated solar plasma detonated upon impact, releasing an explosive burst of pure thermal pressure that shattered the bronze reinforcement, punched clean through his breastplate, and lifted the two-hundred-and-fifty-pound Spartan warrior completely off his boots.

Leonidas II flew forty feet backward through the air, crashing through the dimensional boundary ward that marked the edge of the arena ring.

The emergency medical teleportation anchor flashed brilliant sapphire, extracting the unconscious Spartan King from the pocket realm before his body hit the Aegean rocks below.

A moment of stunned, absolute silence hung over the entire stadium.

Then, Zephon's announcer crystal erupted with deafening fanfare:

"Team Spartan Iron King retired by boundary expulsion! Match concluded! The victory in Round One goes to Team Sol Phenex in three minutes and forty-two seconds!"

The spectator galleries in Heaven, Grigori, and the Underworld erupted into thunderous, standing cheers. On the Mount Olympus observation terrace, Ares kicked over a stone brazier in pure, raging disbelief, while Athena leaned back in her chair with a slow, appreciative smile.

High on the western colonnade, Burent lowered her crossbow, ejected the spent casing with a crisp snap of her wrist, and offered a calm, formal bow toward Riser's portico.

Round One was finished. House Phenex had arrived.
"""

# ==============================================================================
# CHAPTER 202
# ==============================================================================
ch202_title = "The Hindu Vanguard Clash"
ch202_content = """
The second-round draw brought an entirely different mythological challenge to Team Sol Phenex.

Having dismantled the physical bronze phalanx of Olympus in under four minutes, Riser's peerage was drawn against **Team Agni**—the elite combat vanguard representing the Vedic fire-gods of the Hindu mythological sector.

The artificial pocket dimension generated for this match was designated as **The Thar Sands**.

It was a scorching, endless expanse of crimson sandstone dunes, bordered to the north by the ruined battlements of an ancient Vedic fortress. The atmospheric temperature in this realm hovered at a blistering one hundred and thirty degrees Fahrenheit, with dry, scouring winds that whipped fine quartz sand through the air like airborne glass. The terrain possessed zero natural cover; it was a wide, open crucible designed for pure, unadulterated elemental clash.

Opposite Team Phoenix stood the twelve warriors of Team Agni.

Unlike the heavily armored Greeks, the Hindu combatants wore minimal physical protection. They were dressed in loose-fitting silk dhotis of saffron and vermilion, their bare chests, forearms, and brows painted with intricate white ash mantras dedicated to the cosmic fire. Their skin glowed with a deep, radiant bronze luster, and from their bodies emanated a continuous, shimmering heat haze that distorted the air for twenty yards around them.

At their head stood **Maharatha Agnihotra**—a legendary fire-ascetic blessed with four muscular arms, each wielding a curved, razor-sharp talwar sword forged from celestial brass that crackled with sacred Vedic fire.

Yubelluna stood beside Riser on a low sandstone ridge, her crystal staff resting upright on the sand, her sharp violet eyes analyzing the radiant mantras covering the opposing warriors.

"Lord Riser, their flame signatures are deeply concerning," Yubelluna warned in a quiet, analytical tone. "This is not standard elemental pyromancy, nor is it demonic fire. They command the *Homa*—the sacred sacrificial fire of the Vedic altars. In mythological law, their flame is designed to burn away sin, spiritual impurities, and demonic vitality. Standard devil regeneration will be suppressed upon contact with their blades."

"I am aware," Riser replied calmly, his hands resting easily in the pockets of his tailored trousers. His dark crimson coat fluttered in the scorching desert wind, but his skin remained as cool and tranquil as marble.

Behind them, Karlamine, Siris, Isla, and Xuelan stood assembled with the eight Pawns, their weapons readied, their expressions focused and disciplined.

"Do we engage with long-range alchemical suppression, brother?" Ravel asked from the tactical console, ready to signal Burent and Marion.

"No," Riser answered softly, stepping forward past his retainers onto the open red sand. "They believe their sacred fire is absolute because they have only ever clashed with impure demonic curses. They have never encountered a sovereign hearth that burns with the heat of the true sun."

Riser turned his gaze toward his fifteen retainers, offering them a calm, reassuring smile. "Form ranks fifty paces behind me. This match will be settled King to King."

Across the red dunes, Maharatha Agnihotra raised his four flaming talwars, their brass blades reflecting the harsh desert sun as he unleashed a booming chant in ancient Sanskrit that shook the sandstone ruins.

The trial of fire was about to begin.
"""

# ==============================================================================
# CHAPTER 203
# ==============================================================================
ch203_title = "Agni's Sacred Fire Meets the Crucible"
ch203_content = """
Maharatha Agnihotra did not waste breath on verbal boasts; he let his sacred fire speak for his lineage.

With a deep, resonant chant that made the quartz sand beneath his feet boil into red glass, the four-armed champion accelerated across the dunes like a blazing chariot of wrath. His four curved talwars spun in intricate, overlapping figure-eights, gathering the ambient solar prana of the desert into a roaring tidal wave of sacred crimson fire sixty feet high and two hundred yards wide.

The heat was terrifying.

The sandstone battlements of the ruined fortress five hundred yards away began to melt, their stone cornices dripping like candle wax. Ordinary high-class devils caught within that aura would have seen their demonic mana unraveled and their flesh turned to blackened cinder before the blades even touched their skin.

Riser Phenex did not draw a weapon. He did not step backward, nor did he signal his Queen to cast protective barriers.

With his hands resting casually at his sides, the Phoenix King walked forward with slow, measured strides across the red dunes, stepping directly into the path of the sixty-foot wall of sacred Vedic fire.

"Lord Riser!" several younger devil nobles gasped in the spectator galleries in Lilith, leaping to their feet in sheer terror.

The wave of sacred flame engulfed Riser completely.

A blinding pillar of crimson fire shot five thousand feet into the desert sky, completely obscuring the young devil sovereign from view. The roar of the burning prana sounded like the screaming of ten thousand temple horns, washing over the sand in waves of scorching heat that forced the front ranks of spectators to shield their eyes.

Inside the center of the inferno, Riser stood perfectly still.

Within his chest, the Nirvana Crucible did not merely activate; it roared with ravenous, ecstatic hunger.

Slot 2—the **Heat-Absorption Core**—threw open its alchemical maw to absolute capacity. The sacred Vedic flame, designed to purge impurities, was drawn into the spinning stone vessel in violent, spiraling cataracts.

The ancient stone vessel welcomed the sacred fire. The Nirvana Crucible was not an impure demonic artifact; it was an alchemical engine forged in the discipline of absolute self-perfection. To the crucible, the sacred mantras of Agni were not a poison, but the finest, most refined thermal fuel it had ever encountered.

Simultaneously, Slot 4—the **Runic Solar Matrix**—engaged. The Norse runes Uruz and Sowilo resonated with the Vedic prana, stripping away the hostile intent and fusing the sacred heat directly into Riser's solar meridians. Far from burning his cells, the flame of the Hindu gods revitalized his marrow, polishing his spiritual core until it gleamed like pure celestial gold.

The sixty-foot wave of fire began to collapse inward, sucked into Riser's chest like water draining into an abyssal whirlpool.

Two seconds later, Riser Phenex walked out from the center of the dying inferno.

His tailored coat was unblemished; his crimson silk tie was perfectly aligned; and not a single hair on his brow was singed. His amber eyes burned with twin rings of radiant, white-gold solar fire, shedding a soft, tranquil light that pushed back the desert heat in a fifty-yard radius.

Maharatha Agnihotra froze in mid-stride fifty paces away, his four flaming talwars trembling violently in his grip. His bronze skin was pale with absolute, paralyzing disbelief.

"You... you walked through the sacred sacrificial fire of Agni?" the champion breathed, his voice cracking with shock. "You did not chant a mantra... you did not wield a divine relic... how can an impure devil endure the flame of the cosmos?"

Riser stopped ten paces before the four-armed warrior, his baritone steady, calm, and filled with sovereign disdain.

"Your fire is sacred because you worship it as an outside force, Maharatha," Riser answered softly. "You pray to your fire; you beg it for protection. But I do not worship flame. I am the forge, and the flame obeys my command."
"""

# ==============================================================================
# CHAPTER 204
# ==============================================================================
ch204_title = "World-Engulfing Prominence"
ch204_content = """
"Now," Riser continued, his voice carrying the deep, unshakeable resonance of an absolute monarch, "observe how House Phenex answers your hospitality."

Riser did not draw back his fist, nor did he assume a martial stance.

He simply raised his right hand, extending his middle finger and thumb into the scorching desert air, and snapped his fingers.

The snap produced no loud bang. It was a crisp, dry click that echoed across the dunes with the quiet finality of a lock falling into place.

An instant later, the sovereign output of Slot 6—the **Crown of the Sol Phoenix**—detonated outward in an expanding, horizontal disc of pure white-gold solar fire.

It was not a chaotic wave of destruction; it was a display of absolute thermal authority.

The white-gold radiance washed over the desert plain in a three-hundred-foot circle. It did not scorch the sand into black slag, nor did it burn the flesh of the Hindu warriors. Instead, it operated on a conceptual level, radiating a pure, sovereign stellar frequency that asserted absolute dominion over every lower-tier flame in the realm.

The moment Riser's solar light touched the four talwars of Maharatha Agnihotra, the sacred crimson flames dancing upon the brass blades sputtered and died.

The glowing ash mantras painted across the skin of the twelve Hindu warriors flickered, faded, and vanished completely, stripped of their divine prana by the overwhelming presence of a true celestial sun. The sacred fire that had defined their martial heritage for centuries simply yielded, recognizing that a higher sovereign had claimed the sky.

The twelve warriors of Team Agni collapsed to their knees upon the red sand, their physical bodies completely unburned, but their magical reserves drained to absolute zero.

Maharatha Agnihotra stared at his dark, cold talwars, his four hands trembling as he fell forward onto his knees, his forehead touching the warm quartz sand in humble, honorable defeat.

"A fire that commands fire," the Hindu champion murmured, his voice thick with profound reverence. "We yield to the Phoenix King."

Above the silent desert, Zephon's announcer crystal flashed brilliant gold, its trumpet fanfares ringing across the heavens:

"Team Agni incapacitated! The victory in Round Two goes to Team Sol Phenex!"

For three heartbeats, the entire spectator cosmos remained dead silent, stunned by the sheer, effortless majesty of the victory. Then, a thunderous, rolling wave of applause swept through the stands across all realms. In the Asgardian gallery, Thor slammed his tankard onto the table with a hearty, booming laugh of appreciation, while in the Underworld, millions of devil citizens wept with uncontainable pride.

Riser lowered his hand, turning his back upon the kneeling champions with composed, noble dignity.

His fifteen retainers stepped forward to join him, their eyes glowing with fierce pride as they fell into step behind their King.

Two rounds completed; two mythological titans dismantled; and not a single drop of Phenex blood spilled.

House Phenex was ascending to the summit of the world, and nothing in creation could stand in their way.
"""

print("Checking and verifying Batch 20 (Chapters 195-204)...")
chapters = [
    (195, ch195_title, ch195_content),
    (196, ch196_title, ch196_content),
    (197, ch197_title, ch197_content),
    (198, ch198_title, ch198_content),
    (199, ch199_title, ch199_content),
    (200, ch200_title, ch200_content),
    (201, ch201_title, ch201_content),
    (202, ch202_title, ch202_content),
    (203, ch203_title, ch203_content),
    (204, ch204_title, ch204_content),
]

for num, title, text in chapters:
    full_text, words = verify_chapter(num, title, text)
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

print("\nBatch 20 verified and saved successfully!")
