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

# ==============================================================================
# Chapter 145: Obsession with the Red Sovereign (Already 1,118 words, fully verified)
# ==============================================================================
ch145_title = "Obsession with the Red Sovereign"
ch145_content = """The isolated boundary space nestled high within the Lilith mountain range was a desolate wasteland of grey basalt flagstones and petrified pine trees. Four towering stone obelisks stood at the cardinal edges of the plateau, projecting a dense crimson-and-silver barrier field that isolated the plateau from the scrying mirrors of the Underworld broadcasting network.

Standing forty paces across the shattered stone clearing was Vali Lucifer.

The silver-haired youth wore an open leather combat vest, dark trousers, and steel-reinforced boots. His silver dragon wings of pure light hummed with rhythmic, high-frequency energy, casting strange, elongated shadows against the mist. Behind his left shoulder hovered the ethereal, spectral visage of Albion, the Vanishing Dragon, whose ancient reptilian eyes burned with eternal hunger and centuries of unresolved enmity.

"You took your time arriving, Phenex," Vali spoke, his pale lips curving into a thin, feral smirk. "I watched your little exhibition against Sairaorg's scouts and the Hero Faction dogs. You broke Cao Cao's spear with brute thermodynamics and iron discipline. Impressive for a noble heir who was once content with cheap wine, soft women, and hollow social banquets."

Riser stood with his hands resting easily inside the deep pockets of his tailored charcoal coat. The cool mountain wind rustled his golden hair, carrying the sharp scent of ozone and pine resin, but his posture remained immovable. His boots were anchored into the granite as though he were an ancient pillar rooted into the burning mantle of the underworld itself.

"Flattery from a descendant of the Great Satan Lucifer is an expensive commodity," Riser replied smoothly, his baritone voice carrying a calm, measured cadence. Through *Slot 3: Ember-Sight*, he was already mapping the energetic geometry around Vali's frame, observing the high-velocity streams of holy-demonic mana coiling around the youth's spiritual meridians. "Though I suspect you did not request this clandestine meeting on the eve of the tournament finals merely to praise my blacksmithing."

Vali took a slow, deliberate step forward. With every pace, the ambient temperature across the plateau dropped three degrees, the silver light-field of Divine Dividing expanding outward like an iridescent dome that chilled the morning dew to frost.

"I care nothing for tournament trophies, political decrees, or the bureaucratic ramblings of the Four Satans," Vali said, his blue eyes narrowing with intense, burning obsession. "My entire existence is defined by a single purpose: to crush the Red Dragon Emperor and prove that the Vanishing Dragon reigns supreme across Heaven, Earth, and the Underworld. But every time I look at Kuoh, every time I analyze the tactical growth of the Sekiryuutei, I find your fingerprints across his path."

Vali paused, his smirk twisting into a sharp, predatory snarl.

"You broke his childish pride in the Lilith arena. You spared his life, threw away the Gremory marriage contract, and forced him to rebuild his foundation from the dirt. In doing so, you tempered the whelp into an actual warrior. You gave him the iron resolve he lacked. Tell me, Riser... why did you polish my future prey? Are you trying to raise a champion to stand against me, or do you truly believe that a low-class reincarnated devil can reach the summit of the Dragon Gods?"

Riser let out a quiet, dry chuckle that echoed off the petrified trees.

"You look at the universe through the narrow slit of a personal vendetta, Vali," Riser said, slowly withdrawing his hands from his pockets. "You believe the cosmos revolves around the ancient, tedious squabble between two overgrown lizards sealed inside gauntlets. You think I disciplined my body, overhauled my peerage, and secured the Kuoh leylines merely to prepare a sparring partner for your adolescent amusement?"

Riser took a single, authoritative step forward. The flagstones beneath his left boot cracked under an instantaneous surge of gravitational density.

"I care nothing for your draconic obsession. I tore the marriage contract because House Phenex builds its empire on martial sovereignty, not on weeping brides. And I allowed Hyoudou to live because a dead boy cannot learn the bitter truth of his own inadequacy. If he rises from the ash, he rises as a disciplined warrior. If he falls, he remains fertilizer for the Kuoh orchard. My concern is the survival of my house against the storms gathering beyond the rim of this realm."

Vali's eyes flashed with fierce, insulted rage. "Then let us see if your little house can survive the White Dragon!"

Vali launched forward.

He crossed the forty-pace gap in the fraction of a heartbeat. His speed shattered the sound barrier with a sharp crack that blasted the gravel outward in a horizontal storm of stone. His right hand flattened into a rigid spear-hand thrust aimed directly at Riser's sternum, cloaked in the brilliant, blinding radiance of Divine Dividing.

Riser did not retreat. He did not blink.

Rotating smoothly on his back heel, Riser shifted his torso by barely two inches, allowing the lethal spear-hand to graze past his lapel. His left palm snapped out, clamping around Vali's wrist with the precision of an iron vise, while his right elbow drove upward in a short, brutal arc aimed squarely at Vali's jaw.

CLANG!

The counter-strike landed with the ringing resonance of a sledgehammer striking an anvil. Vali's head snapped back, his teeth rattling as a spray of blood flew from his split lip.

"Divide!" the disembodied roar of Albion echoed from the silver wings.

A wave of intense, draining cold surged through Vali's trapped arm, rushing into Riser's wrist like a thousand parasitic needles. The concept of Divine Dividing sought to cut Riser's demonic reserves in half, siphoning the stolen energy directly into Vali's core.

Within Riser's chest, the Nirvana Crucible gave a heavy, shuddering pulse.

The central hearth rotated, engaging *Slot 1: Flame Tempering* and the intake valves of *Slot 2: Energy Absorption*. The runic frequency of Uruz locked his spiritual meridians into absolute, immutably dense geometry. The dividing magic bit into his aura, but it could not penetrate the dense outer wall of the furnace. It slid across his skin like mountain water rushing harmlessly off polished granite.

Vali's eyes widened in profound astonishment as his Sacred Gear failed to drain a single drop of power.

"Your dragon's mouth is wide," Riser murmured coldly, his grip tightening until the bones in Vali's wrist groaned under the pressure. "But my hearth has no handles for you to grasp."

With a sudden, violent torque of his hips, Riser whipped Vali through the air, hurling the silver-haired youth twenty yards across the flagstones. Vali rolled twice, planting his boots into the stone with a shower of blue sparks, his expression shifting from arrogant amusement to deadly, predatory focus.
"""
verify_and_save(145, ch145_title, ch145_content)

# ==============================================================================
# Chapter 146: Ophis in the Dimensional Gap (Expanded to 1,200+ words)
# ==============================================================================
ch146_title = "Ophis in the Dimensional Gap"
ch146_content = """Vali landed on the gravel in a low, coiled crouch, his combat boots gouging shallow trenches through the basalt flagstones. He shook out his bruised right wrist, the joint throbbing where Riser's iron grip had constricted his circulation. A thin line of crimson blood dripped down his chin from his split lip, but his blue eyes were glowing with fierce, intoxicating excitement.

"You resisted Divine Dividing without using a holy relic or an opposing dragon gear," Vali breathed, his chest rising and falling in rapid, shallow breaths. "Your mana density... it feels like an unbroken block of black iron. How many tons of pressure are you holding inside that chest of yours, Phenex?"

"Enough to ensure that parasites choke when they try to feed on my fire," Riser replied calmly, adjusting the cuffs of his white dress shirt beneath the open charcoal coat. "You rely on the natural gifts of your bloodline, Vali. You were born with the magical reserves of Lucifer and the soul of the Vanishing Dragon. You have never known what it means to build a foundation from nothing. When a spoiled prodigy meets an artisan who has tempered every link of his spine in volcanic fire, the prodigy's tricks will always shatter."

Vali chuckled, a low, rasping sound that rattled in his throat as he pushed himself up from the dirt. "A lecture from an aristocrat whose clan was famous for cowardice and backroom deals. How refreshing! But do not confuse my restraint with my ceiling, Phenex. You have survived a fraction of my dividing power. Now let us see how much pressure your iron can endure when I activate the complete armor of the White Dragon!"

Vali raised both arms, his eyes flashing with lethal intent. Deep within his spiritual core, the demonic mana of Lucifer began to fuse with Albion's light, preparing to summon the Scale Mail.

Before Vali could speak the sacred trigger phrase, the sky above the desolate mountain clearing fractured.

It was not a thunderous explosion or a violent magical blast. It was an absolute, unnatural silence that seemed to erase sound itself from the laws of physics.

The atmospheric pressure dropped to absolute zero. The howling mountain wind ceased blowing; the rustling of petrified pine needles froze mid-fall; and the golden embers radiating from Riser's internal Crucible dimmed by half as ambient reality itself fell into a state of paralyzed terror. Space folded inward like crushed velvet, tearing open a jagged, silent fissure into the infinite dimensional gap between realms.

The rift was pitch-black, yet it shimmered with the cold, dead light of distant, dying galaxies.

Floating downward through that tear came a tiny, solitary figure.

She appeared no older than a ten-year-old human child, dressed in an immaculate black gothic lolita dress adorned with intricate lace borders and dark purple silk ribbons. Her feet were bare, stepping lightly upon empty air without causing a single ripple in the fabric of space. Long, raven-black hair cascaded down past her small waist, framing a porcelain doll's face completely devoid of warmth, expression, or mortal emotion.

Her eyes were twin abysses of absolute obsidian—devoid of pupils, light, or reflection.

Ophis.

The Dragon God of Infinity. The Ouroboros. The supreme entity of the dimensional gap, whose mere presence could cause pantheons of gods to bow in terrified reverence.

In her tiny, pale hands, she held a long, slender serpent of shimmering purple light. The snake coiled lazily around her small wrists, its split tongue flicking against her pale skin in silent adoration.

She descended without a whisper of displaced air, her bare toes coming to rest upon the crown of a broken basalt pillar twenty feet above the clearing.

"Silence," Ophis whispered.

The word was barely an exhalation, yet it struck both Riser and Vali with the physical weight of an entire mountain range falling from the clouds. The ambient mana in the five-mile radius froze solid. The magical barrier obelisks around the clearing groaned, their runic arrays flickering erratically as they struggled to maintain their structure beneath the terrifying, incomprehensible presence of the Dragon God.

Vali dropped his combat stance instantly. His silver dragon wings vanished into light-particles, and he bowed his head with stiff, disciplined deference, his fingers unclenching.

"Ophis," Vali murmured, keeping his eyes fixed on the gravel beneath his boots. "You rarely leave the gap during daylight hours. Did Rizevim send word from the southern outposts?"

The tiny Dragon God did not look at Vali. Her vacant obsidian gaze swept across the clearing, ignoring the White Dragon entirely, and came to rest upon Riser Phenex.

Riser stood his ground. His spine remained straight, his shoulders square, and his boots firmly planted in the earth. Within his chest, all five chambers of the Nirvana Crucible were straining against the crushing atmospheric suppression. *Slot 1: Flame Tempering* flared at maximum heat to prevent his blood from congealing into ice; *Slot 2: Energy Absorption* drew upon his deep ancestral reserves; *Slot 3: Ember-Sight* observed the terrifying, impossible curvature of space bending around the girl's small silhouette; *Slot 4: Ash Extraction* stabilized his marrow; and *Slot 5: Conceptual Resonance* locked his soul into the immutable law of the sun.

He felt the instinctive, biological urge to fall to his knees—the primordial terror that every living creature experienced when standing before an entity of true infinity. It was an ancient fear hardwired into the genetic memory of devils, angels, and mortals alike.

He crushed that instinct beneath his heel with cold, deliberate discipline.

House Phenex did not kneel. Not to the elder devils, not to the church, and not to the gods of the void. If a King dropped his head before an outside force, the sovereignty of his entire peerage was extinguished.

Ophis tilted her head slightly, her dark tresses shifting over her shoulder. Her obsidian eyes blinked once—a slow, mechanical gesture that seemed entirely alien to human anatomy.

"Hot," Ophis said softly, her voice flat and rhythmic like drops of water falling into an empty cavern. "Not dragon fire. Not devil magic. It is old. Like the first sun before the red beast stole my silence."

Riser met her gaze without a tremor in his breath, his amber eyes reflecting the bottomless void of her stare.

"The sun does not burn for you, Ophis," Riser replied, his voice ringing through the frozen clearing. "It burns because that is its nature. What business does the Dragon of Infinity have in the private disputes of devils?"
"""
verify_and_save(146, ch146_title, ch146_content)

# ==============================================================================
# Chapter 147: Infinite Weight in Small Hands (Expanded to 1,200+ words)
# ==============================================================================
ch147_title = "Infinite Weight in Small Hands"
ch147_content = """The silence in the ruined mountain clearing stretched for several tense heartbeats, thick enough to stifle the breath in a lesser warrior's throat.

Vali remained motionless, his eyes darting between the tiny Dragon God and the blonde devil heir. For all his arrogance and unquenchable hunger for battle, Vali understood the absolute hierarchy of power. Ophis was not a warrior to be challenged in an arena; she was an existential phenomenon of the cosmos. To draw a blade against her was as meaningless as shouting at the vacuum of space. She had existed before the creation of the realms, floating in the boundless gap of infinity, desiring nothing but absolute quiet.

Yet Riser stood upright, his amber eyes meeting the bottomless black pools of the Ouroboros without flinching.

"You speak of the sun, Dragon God," Riser spoke, his voice calm, steady, and resonant despite the crushing gravity pressing against his lungs. "The sun does not ask for permission to shine, nor does it concern itself with whether the void finds its light noisy."

A flicker of strange, childlike curiosity passed through Ophis's vacant eyes. She shifted her footing upon the broken pillar, stepping off the stone and floating down to the gravel until her bare feet hovered three inches above the dirt, stopping barely five paces from Riser.

The purple snake coiled around her wrist raised its triangular head, hissing silently as its slit eyes observed the golden heat radiating from Riser's chest.

"Everything makes noise," Ophis whispered, her small face remaining expressionless. "The angels sing their loud songs. The devils scheme in their dark halls. Great Red flies across my sky, roaring his red fire and disturbing the quiet. I only want the silence."

"Then you chose strange companions," Riser noted, glancing sideways at Vali and the distant magical signatures of the Khaos Brigade. "Rizevim Lucifer and the remnants of the Old Satans do not seek silence. They seek carnage, anarchy, and the destruction of the world order. They will fill your quiet gap with the screams of dying realms."

"They promised to drive the red beast away," Ophis replied simply, as if discussing the movement of pebbles down a dry streambed. "When Great Red is gone, I will return to the gap. Then there will be quiet again."

She raised her left hand.

From the palm of her porcelain skin, a drop of pure, glistening purple venom welled up. It was not liquid in the physical sense; it was a condensed tear of infinite spatial density—a manifestation of the Ouroboros's direct dragon essence. The single droplet expanded, forming a small, crystalline vial of hardened void-glass that held a swirling miniature vortex of violet and black starlight.

The sheer mass contained within that tiny vial warped the light around her hand, creating a localized gravitational vortex that pulled loose pebbles toward her fingers. The air itself began to bend around the crystal, warping the visual horizon of the mountain range behind her.

"You have a strong hearth," Ophis said, extending her small hand toward Riser. "Dense. Unyielding. If you take this snake, your fire will not break when the red one roars. Drink it, and fight for my silence."

Vali's breath hitched audibly.

As the leader of the Vali Team and the primary contractor of the Khaos Brigade, Vali had fought dozens of brutal battles to earn Ophis's favor and secure drops of her dragon power to enhance his Sacred Gear. Now, the Dragon God of Infinity was casually offering a pure, unadulterated vial of her primal essence to a devil who had never sworn allegiance to her faction.

"Ophis..." Vali began, his voice tense and warning. "The Phenex heir is not aligned with our cause. He is a Pillar noble loyal to the current underworld government. If you grant him your power, he will turn it against the brigade!"

Ophis did not turn her head. Her dark eyes remained locked on Riser, waiting for his answer.

Riser looked at the vial of infinite void-essence.

Through *Slot 3: Ember-Sight*, he could see the incomprehensible power sealed inside the crystal. If he consumed that essence, his spiritual reservoir would multiply by ten times; his meridians would absorb the concept of absolute infinity; and his Nirvana Crucible might advance by two entire tiers in a single night.

It was the ultimate shortcut to cosmic dominance—the kind of forbidden fruit that ambitious devils sold their souls to taste.

Riser did not reach for the vial.

Instead, he kept his hands at his sides, his expression turning cold and resolute.

"I will take the vial, Dragon God," Riser said clearly. "But I will not drink it for your silence, nor will I march under the banner of your brigade."

Vali stared at Riser as if the blonde devil had lost his mind. "Are you mad, Riser? You do not dictate terms to Ophis!"

"A King accepts gifts, but he never accepts chains," Riser replied, his baritone voice ringing with absolute, unyielding sovereignty. "If I take your essence, Ophis, it will be tempered in my own furnace, subjected to the laws of my own anvil, and deployed exclusively for the protection of House Phenex and the realm I choose to govern. If your silence aligns with my order, you will have peace. If your allies bring fire to my borders, I will burn your snakes into ash. Those are my terms."

The clearing fell into an icy, breathless stillness.

Vali reached for his gauntlet, fully expecting Ophis to erase Riser from existence with a flick of her finger for such insolence. Never in the history of the world had an entity spoken to the Dragon God of Infinity with such absolute, unapologetic pride.

Instead, the tiny Dragon God tilted her head.

A faint, almost imperceptible twitch pulled at the corner of her lips. She stepped forward, placing the cold glass vial directly into Riser's open palm.

"Fascinating," Ophis whispered. "The sun is stubborn. Let us see if your anvil can hold infinity."

The moment the vial touched his skin, Riser felt the crushing density of the void sink into his bones, sealing the pact between the Phoenix King and the Dragon God.
"""
verify_and_save(147, ch147_title, ch147_content)

# ==============================================================================
# Chapter 148: The Dragon God's Silence (Expanded to 1,200+ words)
# ==============================================================================
ch148_title = "The Dragon God's Silence"
ch148_content = """The moment Riser's fingers closed around the void-glass vial, the weight in his palm was staggering.

It did not feel like holding a three-inch flask; it felt like holding the compressed core of a collapsed asteroid. The five chambers of the Nirvana Crucible inside his chest gave a violent, warning shudder, their intake valves spinning frantically as *Slot 3: Ember-Sight* mapped the terrifying density of the dragon essence sealed within the crystalline container. The localized gravity was so intense that the fibers of his leather gloves groaned under the pull.

Riser smoothly transferred the vial into his inner coat pocket, securing it against his ribs beneath a runic containment talisman he had prepared for hazardous alchemical samples. The golden runes on the parchment flared briefly as they suppressed the leaking spatial distortion, locking the essence in place.

Ophis watched his calm, measured movement without a word.

"Do not let the fire go out," she whispered softly.

Then, with the same effortless grace that had brought her into the world, the tiny Dragon God stepped backward. The space behind her folded once more, opening a silent rift of violet nebulae and absolute nothingness. She stepped across the threshold, and the dimensional tear closed instantly, leaving behind only the cold mountain wind and the smell of ozone.

The crushing atmospheric suppression vanished.

The ambient mana in the clearing surged back into motion like a released floodgate, and the four barrier obelisks ceased their frantic groaning. The wind returned, whistling through the petrified pine needles and carrying away the suffocating stillness that had gripped the plateau.

Across the gravel, Vali let out a long, ragged exhale, running a leather-gloved hand through his silver hair. He looked at Riser with an expression that hovered between profound disbelief and grudging, bewildered awe.

"You are either the most arrogant bastard in the seventy-two pillars, or you possess no survival instinct whatsoever," Vali muttered, shaking his head. "I have seen demon lords and legendary heroes soil their armor when Ophis looked at them. You spoke to her like a merchant negotiating grain tariffs."

"Courage is not the absence of fear, Vali; it is the discipline to refuse submission," Riser replied smoothly, adjusting his coat. "If I knelt to her infinity, the Crucible in my chest would have shattered under the weight of my own hypocrisy. A man who cannot stand upright before a god has no right to forge his own destiny."

Before Vali could retort, two figures emerged from the shadows of the petrified pine grove at the edge of the clearing.

The first was Arthur Pendragon, the wielder of the Holy King Sword Collbrande. He wore a crisp, modern suit with an aristocratic white scarf, his hand resting casually on the hilt of his sheathed holy blade. Beside him stood Bikou, the descendant of the Monkey King Sun Wukong, twirling a dark iron staff over his shoulder while chewing lazily on a peach pit.

"Well, that was quite the theater," Bikou laughed, hopping onto a boulder and resting his chin on his staff. "The boss girl usually doesn't give out treats unless we complete a five-star raid on a rogue pantheon. You must have made quite an impression, pretty boy."

"Hold your tongue, Bikou," Arthur instructed with quiet, aristocratic authority. He stepped into the clearing, bowing with stiff, immaculate courtesy toward Riser. "Lord Riser Phenex. I watched your duel with Cao Cao at the Romanian pass. You broke the True Longinus through sheer thermodynamic endurance and geometric swordcraft. It is an honor to witness your presence."

"Arthur Pendragon," Riser acknowledged, his amber eyes reading the holy resonance sleeping within the youth's sheathed blade. "I trust your presence here means the Vali Team has business elsewhere."

Vali stepped forward, his eyes burning with renewed battle-lust.

"Our business is right here, Riser!" Vali declared, blue and silver light flaring across his shoulder blades as his Sacred Gear hummed. "Ophis may have interrupted our warm-up, but I did not come to these mountains to exchange pleasantries with a philosopher. You hold the Dragon God's essence in your pocket, and your core resisted Divine Dividing. Show me the full heat of your forge!"

Arthur frowned slightly, stepping closer to his leader. "Vali, the communication runes from the southern border were clear. Rizevim has already initiated the secondary phase. We need to withdraw to the staging coordinates before the Underworld border guard locks down the Lilith gates."

"Five minutes," Vali snapped, his silver dragon wings snapping open with a brilliant, blinding flash of divine light. "I only need five minutes to see if the Phoenix King can bleed!"

Riser looked at the White Dragon Emperor, sensing the unyielding, primal hunger of a born warrior who lived only for the clash of power.

"Five minutes is more than enough time to teach an unruly dragon respect," Riser replied, his baritone voice dropping into a register of cold, absolute authority.

Within his chest, the five chambers of the *Nirvana Crucible* spun into harmonious alignment.

*Slot 1: Flame Tempering* flared, flooding his muscles with liquid solar heat; *Slot 2: Energy Absorption* anchored his feet to the tectonic plates of the underworld; *Slot 3: Ember-Sight* calculated the twelve pressure points across Vali's stance; *Slot 4: Ash Extraction* reinforced his skeletal lattice to withstand divine impact; and *Slot 5: Conceptual Resonance* tuned his spirit to the immovable reality of the sun.

"Come, Vali Lucifer," Riser commanded, raising his bare fists into a classic vanguard guard. "Show me the legacy of the Vanishing Dragon!"
"""
verify_and_save(148, ch148_title, ch148_content)

# ==============================================================================
# Chapter 149: Luciferian Blood in the Crucible (Expanded to 1,200+ words)
# ==============================================================================
ch149_title = "Luciferian Blood in the Crucible"
ch149_content = """The boundary clearing transformed into a crucible of raw, primal violence.

Vali did not merely charge; he unleashed the full, terrifying hybrid heritage of his bloodline. From his paternal lineage flowed the noble, peerless demonic mana of the original Satan Lucifer—a pitch-black, regal darkness that absorbed light like a bottomless trench. From his soul resonated the heavenly, divine radiance of Albion, the Vanishing Dragon, whose sacred light shone with blinding silver purity.

When the two opposing frequencies fused around Vali's frame, the resulting aura was an iridescent, opalescent vortex of black and silver power that caused the gravel beneath his boots to disintegrate into subatomic dust.

"Vanishing Dragon Balance Breaker!" Vali roared.

"Scale Mail!" the voice of Albion answered with the force of an avalanche.

White, segmented dragon armor encased Vali's body in the blink of an eye. Twin curved horns of polished silver swept back from his helm, his visor glowing with cold, cerulean draconic fury. Four massive thrusters on his back flared with concentrated light, propelling him forward with explosive, sonic velocity.

Behind the barrier line, Bikou whistled through his teeth, while Arthur Pendragon adjusted his grip on Collbrande, his expression grim.

"Vali is not holding back," Arthur murmured softly. "He has activated the complete armor without engaging the compression limiter. If the Phenex heir cannot match his output, this mountain valley will become a crater."

Riser watched the silver streak hurtling toward him. Through *Slot 3: Ember-Sight*, the world slowed to a crystalline, readable cadence.

He did not see a mythical dragon; he saw a dynamic vector of momentum, caloric expenditure, and directional torque. Vali was leading with a straight right punch, channeling ninety percent of his thrust into the fist while using his left wing-thruster to counter the rotational drift. It was a flawless, devastating strike capable of puncturing through a mountain fortress.

Riser shifted his footing by three inches.

He did not summon armor. He did not draw a blade. He lowered his center of gravity, planting his iron-shod boots into the granite, and engaged the central hearth of the *Nirvana Crucible*.

*Slot 1: Flame Tempering!*

Dense, white-gold solar fire ignited around his forearms, condensing into a pair of blazing bracers that clung tightly to his skin like molten bronze.

BOOM!

Vali's armored fist collided with Riser's crossed forearm guard dead center.

The physical shockwave exploded outward with the sound of a detonation, blowing away the top three feet of dirt across the entire clearing in an expanding shock-ring. The petrified pine trees around the perimeter snapped like toothpicks, their splinters instantly vaporized by the residual heat.

Riser's boots dug two deep furrows through the solid bedrock, sliding back six feet before his heels locked against a subterranean granite ridge.

His forearms smoked, the fabric of his coat sleeves burned away to reveal bare skin glowing like heated iron, but his bone lattice remained unbroken. The refined ash infused into his skeletal structure during the Crucible's fourth unlocking absorbed the concussive force, distributing the load evenly across his spine and thighs.

Through his visor, Vali's blue eyes widened in shock. "You blocked a direct Balance Breaker strike with bare flesh?!"

"Your form is fast, Vali," Riser said, his baritone voice calm and unhurried despite the roaring flames between them. "But your fist lacks conviction. You rely on your sacred gear to multiply your speed, yet you treat your own body as a mere carriage for the dragon."

Riser's left hand snapped forward, catching Vali's armored wrist before the White Dragon could retract his arm.

"Now feel what happens when the flame is tempered by an unbending will!"

Riser drove a devastating right palm strike straight into the center of Vali's chest plate.

*Slot 2: Energy & Heat Absorption — Inverted Output!*

Instead of absorbing heat, Riser reversed the flow of the Crucible's thermodynamic valves, discharging five thousand degrees of concentrated solar energy directly into the silver armor at point-blank range.

The white enamel of the dragon armor groaned under the sudden, staggering thermal shock. The air between their chests superheated, expanding with a deafening blast that hurled Vali backward through the air like a silver cannonball.

Vali crashed through two hundred yards of petrified forest, plowing through a sixty-foot basalt ridge before finally coming to a halt amidst an avalanche of shattered boulders.

Arthur and Bikou stared at the smoking crater in stunned silence.

"Did... did that bird just punch the White Dragon through a mountain?" Bikou asked, his peach pit dropping from his open mouth.

From the heart of the dust cloud, a pillar of silver and black light suddenly pierced the dark clouds above.

"DIVIDE!"

The furious roar of Albion echoed across the mountain peaks as the rubble detonated outward, revealing Vali standing with his chest plate glowing red-hot, his wings of light flaring with manic, terrifying fury.
"""
verify_and_save(149, ch149_title, ch149_content)

print("\nBatch 15 Part 1 (Chapters 145-149) generated successfully!")
