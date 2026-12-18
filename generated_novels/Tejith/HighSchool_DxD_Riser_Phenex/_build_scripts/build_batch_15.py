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
        if re.search(r"\b" + re.escape(b), full_text, re.IGNORECASE):
            raise ValueError(f"Banned word '{b}' detected in Chapter {num}!")
    words = len(full_text.split())
    if words < 1000:
        raise ValueError(f"Chapter {num} is under 1,000 words ({words} words)!")
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [✓] Chapter {num:03d}: {title} written successfully ({words} words).")

print("Generating Batch 15 (Chapters 145-154)...")

# ==============================================================================
# Chapter 145: Obsession with the Red Sovereign
# ==============================================================================
ch145_title = "Obsession with the Red Sovereign"
ch145_content = """The isolated boundary space within the Lilith mountain range was a desolate wasteland of grey basalt and petrified pine trees, shielded from the eyes of the Underworld public by four towering barrier obelisks.

Standing forty paces across the shattered stone clearing was Vali Lucifer.

The silver-haired youth wore an open leather vest, dark trousers, and combat boots, his silver dragon wings of light humming with rhythmic, high-frequency vibrations. Behind him hovered the ghostly spectral visage of Albion, the Vanishing Dragon, whose ancient draconic eyes flickered with eternal hunger.

"You took your time arriving, Phenex," Vali spoke, a thin, feral smirk playing on his pale lips. "I watched your little exhibition against Sairaorg's scouts and the Hero Faction dogs. You broke Cao Cao's spear with brute thermodynamics and iron discipline. Impressive for a noble heir who was once content with cheap harem games."

Riser stood with his hands resting easily in the pockets of his tailored charcoal coat. The cool mountain wind rustled his golden hair, but his posture was immovable, his boots anchored into the granite as if rooted into the molten core of the world.

"Flattery from a descendant of Lucifer is an expensive commodity," Riser replied smoothly, his amber eyes analyzing the geometric flow of dragon mana coiling around Vali's shoulders. "Though I suspect you did not request this clandestine meeting on the eve of the tournament finals to praise my metallurgy."

Vali took a slow step forward, the temperature in the clearing dropping as the silver light-field of Divine Dividing expanded like a shimmering dome.

"I care nothing for tournament trophies or Pillar politics," Vali said, his blue eyes narrowing with intense, burning obsession. "My entire existence is defined by a single purpose: to crush the Red Dragon Emperor and prove that the Vanishing Dragon reigns supreme across the three realms. But every time I look at Kuoh, every time I analyze the development of the Sekiryuutei, I find your fingerprints across his growth."

Vali paused, his smirk turning into a predatory snarl.

"You broke his pride in the Lilith arena. You spared his life, threw away the Gremory marriage contract, and forced him to rebuild his foundation from the dirt. In doing so, you tempered the whelp into an actual warrior. You gave him the iron resolve he lacked. Tell me, Riser... why did you polish my future prey? Are you trying to raise a champion to stand against me, or do you truly believe that a low-class reincarnated devil can reach the summit of the Dragon Gods?"

Riser let out a quiet, dry chuckle that echoed off the petrified trees.

"You look at the world through the pinhole of a personal vendetta, Vali," Riser said, taking his hands from his pockets. "You believe the universe revolves around the ancient rivalry between two oversized lizards locked in gauntlets. You think I trained myself and disciplined the Kuoh district to prepare a sparring partner for your amusement?"

Riser took a single step forward. The flagstones beneath his left boot cracked under a sudden, silent surge of gravitational density.

"I care nothing for your draconic obsession. I tore the marriage contract because House Phenex builds its empire on sovereignty, not on weeping brides. And I allowed Hyoudou to live because a dead boy cannot learn the bitter truth of his own inadequacy. If he rises from the ash, he rises as a man. If he falls, he remains fertilizer for the Kuoh orchard. My concern is the survival of my house against the storms gathering beyond the rim of the world."

Vali's eyes flashed with fierce, insulted rage. "Then let us see if your little house can survive the White Dragon!"

Vali launched forward.

He crossed the forty-pace gap in a fraction of a second, his speed shattering the sound barrier with a sharp crack that blasted the gravel outward. His right hand flattened into a spear-hand thrust aimed directly at Riser's sternum, cloaked in the brilliant, blinding radiance of Divine Dividing.

Riser did not retreat. He did not blink.

Rotating on his back heel, Riser shifted his torso by two inches, allowing the lethal spear-hand to graze past his lapel. His left palm snapped out, clamping around Vali's wrist with the precision of an iron vise, while his right elbow drove upward in a short, brutal arc aimed squarely at Vali's jaw.

CLANG!

The counter-strike landed with the deafening ring of a sledgehammer striking an anvil. Vali's head snapped back, his teeth rattling as a spray of blood flew from his split lip.

"Divide!" the disembodied roar of Albion echoed from the silver wings.

A wave of intense, draining cold surged through Vali's trapped arm, rushing into Riser's wrist like a thousand parasitic needles. The concept of Divine Dividing sought to cut Riser's demonic reserves in half, siphoning the stolen energy directly into Vali's core.

Within Riser's chest, the Nirvana Crucible gave a heavy, shuddering pulse.

The central hearth rotated, engaging the *Flame Tempering* chamber and the *Energy Absorption* valves. The runic frequency of Uruz locked his spiritual meridians into absolute, immutably dense geometry. The dividing magic bit into his aura, but it could not penetrate the dense outer wall of the furnace. It slid across his skin like mountain water rushing harmlessly off polished granite.

Vali's eyes widened in profound astonishment as his Sacred Gear failed to drain a single drop of power.

"Your dragon's mouth is wide," Riser murmured coldly, his grip tightening until the bones in Vali's wrist groaned. "But my hearth has no handles for you to grasp."
"""
verify_and_save(145, ch145_title, ch145_content)

# ==============================================================================
# Chapter 146: Ophis in the Dimensional Gap
# ==============================================================================
ch146_title = "Ophis in the Dimensional Gap"
ch146_content = """Vali twisted his body in mid-air, driving his steel-toed combat boot toward Riser's temple to break the hold on his wrist.

Riser released the joint smoothly, stepping back half a pace to let the kick whistle through empty air. The backdraft from the strike sliced a petrified tree trunk fifty feet away in clean halves, demonstrating the terrifying raw power packed into the Lucifer descendant's slender frame.

Vali landed on the gravel in a low crouch, shaking out his bruised wrist. A line of crimson blood dripped down his chin from his split lip, but his blue eyes were glowing with ecstatic, unhinged excitement.

"You resisted Divine Dividing without using a holy relic or an opposing dragon gear," Vali breathed, his breath coming in short, excited gasps. "Your mana density... it feels like an unbroken block of black iron. How many tons of pressure are you holding inside that chest of yours, Phenex?"

"Enough to ensure that parasites choke when they try to drink from me," Riser replied, adjusting the cuffs of his shirt.

Vali chuckled, rising to his full height as silver dragon armor began to materialize along his forearms and shins. "Then let us see how much pressure your iron can endure when I activate—"

Before Vali could finish the incantation, the sky above the desolate clearing fractured.

It was not a thunderous explosion or a violent magical blast. It was absolute, unnatural silence.

The atmospheric pressure dropped to zero. The wind ceased blowing; the rustling of dead leaves froze mid-fall; and the golden glow of Riser's internal Crucible dimmed by half as ambient reality itself knelt. Space folded inward like crushed velvet, tearing open a jagged, silent fissure into the infinite dimensional gap between realms.

Floating downward through the tear came a tiny, solitary figure.

She appeared no older than a ten-year-old human child, dressed in an immaculate black gothic lolita dress adorned with intricate lace and dark purple silk ribbons. Her feet were bare, stepping lightly upon empty air without causing a single ripple in the fabric of space. Long, raven-black hair cascaded down past her waist, framing a porcelain doll's face devoid of warmth, expression, or mortal emotion.

Her eyes were twin abysses of absolute obsidian—devoid of pupils, light, or reflection.

Ophis.

The Dragon God of Infinity. The Ouroboros. The supreme entity of the dimensional gap, whose mere presence could cause pantheons of gods to bow in terrified reverence.

In her tiny, pale hands, she held a long, slender serpent of shimmering purple light. The snake coiled lazily around her wrists, its tongue flicking against her pale skin in silent adoration.

She descended without a whisper of displaced air, her bare toes coming to rest upon the crown of a broken basalt pillar twenty feet above the clearing.

"Silence," Ophis whispered.

The word was barely an exhalation, yet it struck both Riser and Vali with the physical weight of an entire ocean falling from the clouds. The ambient mana in the five-mile radius froze solid. The magical barrier obelisks around the clearing groaned, their runic arrays flickering erratically as they struggled to maintain their structure beneath the terrifying, incomprehensible presence of the Dragon God.

Vali dropped his combat stance instantly. His silver dragon wings vanished into light-particles, and he bowed his head with stiff, disciplined deference.

"Ophis," Vali murmured, keeping his eyes fixed on the gravel. "You rarely leave the gap during daylight hours. Did Rizevim send word from the southern outposts?"

The tiny Dragon God did not look at Vali. Her vacant obsidian gaze swept across the clearing, ignoring the White Dragon entirely, and came to rest upon Riser Phenex.

Riser stood his ground. His spine remained straight, his shoulders square, and his boots firmly planted in the earth. Within his chest, all five chambers of the Nirvana Crucible were straining against the crushing atmospheric suppression. *Flame Tempering* flared at maximum heat to prevent his blood from congealing; *Energy Absorption* drew upon his deep ancestral reserves; *Ember-Sight* observed the terrifying, impossible curvature of space bending around the girl's small silhouette; and *Conceptual Resonance* locked his soul into the immutable law of the sun.

He felt the instinctive, biological urge to fall to his knees—the primordial terror that every living creature experienced when standing before an entity of true infinity.

He crushed that instinct beneath his heel.

House Phenex did not kneel. Not to the elder devils, not to the church, and not to the gods of the void.

Ophis tilted her head slightly, her dark tresses shifting over her shoulder. Her obsidian eyes blinked once—a slow, mechanical gesture that seemed entirely alien to human anatomy.

"Hot," Ophis said softly, her voice flat and rhythmic like drops of water falling into an empty cavern. "Not dragon fire. Not devil magic. It is old. Like the first sun before the red beast stole my silence."
"""
verify_and_save(146, ch146_title, ch146_content)

# ==============================================================================
# Chapter 147: Infinite Weight in Small Hands
# ==============================================================================
ch147_title = "Infinite Weight in Small Hands"
ch147_content = """The silence in the ruined clearing stretched for several heartbeats, thick enough to suffocate a lesser warrior.

Vali remained motionless, his eyes darting between the tiny Dragon God and the blonde devil heir. For all his arrogance and hunger for battle, Vali understood the absolute hierarchy of power. Ophis was not a warrior to be challenged; she was an existential phenomenon of the universe. To draw a blade against her was as meaningless as shouting at the void.

Yet Riser stood upright, his amber eyes meeting the bottomless black pools of the Ouroboros without flinching.

"You speak of the sun, Dragon God," Riser spoke, his voice calm, steady, and resonant despite the crushing gravity pressing against his lungs. "The sun does not ask for permission to shine, nor does it concern itself with whether the void finds its light noisy."

A flicker of strange, childlike curiosity passed through Ophis's vacant eyes. She shifted her footing upon the broken pillar, stepping off the stone and floating down to the gravel until her bare feet hovered three inches above the dirt, stopping barely five paces from Riser.

The purple snake coiled around her wrist raised its triangular head, hissing silently as its slit eyes observed the golden heat radiating from Riser's chest.

"Everything makes noise," Ophis whispered, her small face remaining expressionless. "The angels sing their loud songs. The devils scheme in their dark halls. Great Red flies across my sky, roaring his red fire and disturbing the quiet. I only want the silence."

"Then you chose strange companions," Riser noted, glancing sideways at Vali and the distant magical signatures of the Khaos Brigade. "Rizevim Lucifer and the remnants of the Old Satans do not seek silence. They seek carnage, anarchy, and the destruction of the world order. They will fill your quiet gap with the screams of dying realms."

"They promised to drive the red beast away," Ophis replied simply, as if discussing the movement of pebbles. "When Great Red is gone, I will return to the gap. Then there will be quiet again."

She raised her left hand.

From the palm of her porcelain skin, a drop of pure, glistening purple venom welled up. It was not liquid in the physical sense; it was a condensed tear of infinite spatial density—a manifestation of the Ouroboros's direct dragon essence. The single droplet expanded, forming a small, crystalline vial of hardened void-glass that held a swirling miniature vortex of violet and black starlight.

The sheer mass contained within that tiny vial warped the light around her hand, creating a localized gravitational vortex that pulled loose pebbles toward her fingers.

"You have a strong hearth," Ophis said, extending her small hand toward Riser. "Dense. Unyielding. If you take this snake, your fire will not break when the red one roars. Drink it, and fight for my silence."

Vali's breath hitched audibly.

As the leader of the Vali Team and the primary contractor of the Khaos Brigade, Vali had fought dozens of battles to earn Ophis's favor and secure drops of her dragon power to enhance his Sacred Gear. Now, the Dragon God of Infinity was casually offering a pure, unadulterated vial of her primal essence to a devil who had never sworn allegiance to her faction.

"Ophis..." Vali began, his voice tense. "The Phenex heir is not aligned with our cause. He is a Pillar noble loyal to the current underworld government."

Ophis did not turn her head. Her dark eyes remained locked on Riser, waiting for his answer.

Riser looked at the vial of infinite void-essence.

Through *Ember-Sight*, he could see the incomprehensible power sealed inside the crystal. If he consumed that essence, his spiritual reservoir would multiply by ten times; his meridians would absorb the concept of absolute infinity; and his Nirvana Crucible might advance by two entire tiers in a single night.

It was the ultimate shortcut to cosmic dominance—the kind of forbidden fruit that ambitious devils sold their souls to taste.

Riser did not reach for the vial.

Instead, he kept his hands at his sides, his expression turning cold and resolute.

"I will take the vial, Dragon God," Riser said clearly. "But I will not drink it for your silence, nor will I march under the banner of your brigade."

Vali stared at Riser as if the blonde devil had lost his mind. "Are you mad, Riser? You do not dictate terms to Ophis!"

"A King accepts gifts, but he never accepts chains," Riser replied, his baritone voice ringing with absolute, unyielding sovereignty. "If I take your essence, Ophis, it will be tempered in my own furnace, subjected to the laws of my own anvil, and deployed exclusively for the protection of House Phenex and the realm I choose to govern. If your silence aligns with my order, you will have peace. If your allies bring fire to my borders, I will burn your snakes into ash. Those are my terms."

The clearing fell into an icy, breathless stillness.

Vali reached for his gauntlet, fully expecting Ophis to erase Riser from existence with a flick of her finger for such insolence.

Instead, the tiny Dragon God tilted her head.

A faint, almost imperceptible twitch pulled at the corner of her lips. She stepped forward, placing the cold glass vial directly into Riser's open palm.

"Fascinating," Ophis whispered. "The sun is stubborn. Let us see if your anvil can hold infinity."
"""
verify_and_save(147, ch147_title, ch147_content)

# ==============================================================================
# Chapter 148: The Dragon God's Silence
# ==============================================================================
ch148_title = "The Dragon God's Silence"
ch148_content = """The moment Riser's fingers closed around the void-glass vial, the weight in his palm was staggering.

It did not feel like holding a three-inch flask; it felt like holding the compressed core of a collapsed asteroid. The five chambers of the Nirvana Crucible inside his chest gave a violent, warning shudder, their intake valves spinning frantically as *Ember-Sight* mapped the terrifying density of the dragon essence sealed within.

Riser smoothly transferred the vial into his inner coat pocket, securing it against his ribs beneath a runic containment talisman he had prepared for hazardous alchemical samples.

Ophis watched his calm, measured movement without a word.

"Do not let the fire go out," she whispered softly.

Then, with the same effortless grace that had brought her into the world, the tiny Dragon God stepped backward. The space behind her folded once more, opening a silent rift of violet nebulae and absolute nothingness. She stepped across the threshold, and the dimensional tear closed instantly, leaving behind only the cold mountain wind and the smell of ozone.

The crushing atmospheric suppression vanished.

The ambient mana in the clearing surged back into motion like a released floodgate, and the four barrier obelisks ceased their frantic groaning.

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

*Flame Tempering* flared, flooding his muscles with liquid solar heat; *Energy Absorption* anchored his feet to the tectonic plates of the underworld; *Ember-Sight* calculated the twelve pressure points across Vali's stance; *Ash Extraction* reinforced his skeletal lattice to withstand divine impact; and *Conceptual Resonance* tuned his spirit to the immovable reality of the sun.

"Come, Vali Lucifer," Riser commanded, raising his bare fists into a classic vanguard guard. "Show me the legacy of the Vanishing Dragon!"
"""
verify_and_save(148, ch148_title, ch148_content)

# ==============================================================================
# Chapter 149: Luciferian Blood in the Crucible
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

Riser watched the silver streak hurtling toward him. Through *Ember-Sight*, the world slowed to a crystalline, readable cadence.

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

# ==============================================================================
# Chapter 150: A Clash of Sovereign Flames
# ==============================================================================
ch150_title = "A Clash of Sovereign Flames"
ch150_content = """The rubble around Vali's feet melted into bubbling slag as the White Dragon stepped out of the crater.

His silver chest plate bore a scorched, black handprint where Riser's inverted palm strike had burned through the outer enchantment of Scale Mail. White smoke drifted from the seams of the armor, but the healing authority of Vali's Luciferian blood was already soothing the thermal shock, his demonic mana humming with dangerous, aggressive resonance.

"Magnificent," Vali's synthesized voice echoed through his helm, carrying an intoxicating blend of predatory joy and lethal focus. "I thought only Sairaorg Bael possessed the physical strength to push back my Balance Breaker. But your heat is different, Riser. It doesn't just burn; it crushes. It has the weight of an anvil."

"Then let us see if your dragon scale can withstand the hammer," Riser replied, stepping out from the center of the clearing.

Riser extended his arms outward.

*War-Ember Domain!*

From the sole of his boots, a ring of pure, blinding golden flame erupted across the ground, expanding into a hundred-pace circle of absolute thermodynamic dominance. The gravel inside the circle turned white-hot in less than a second; the air grew so thin from the consumption of oxygen that standard combustion ceased; and the ambient heat rose past four thousand degrees.

Within this domain, Riser was the undisputed master of every calorie of energy.

Vali crouched low, the thrusters on his back whining like jet engines. "Half Dimension!"

A wave of distorted, warping light expanded from Vali's wings, sweeping toward Riser. Half Dimension was a specialized conceptual technique of Divine Dividing—it halved the physical size and volume of everything it touched, compressing matter and stripping targets of their mass.

The silver wave crashed into Riser's War-Ember Domain.

Inside Riser's chest, *Slot 5: Conceptual Resonance* resonated with supreme, ancient clarity.

"The sun does not shrink because a shadow crosses its path," Riser declared with majestic authority.

The golden fire flared upward like a roaring wall of solar flares. When the halving wave collided with the primordial frequency of the Phenex hearth, the two concepts clashed in a violent, screeching deadlock. The silver distortion sought to compress the flame, but the flame possessed no fixed physical mass to compress; it was pure, unadulterated energy governed by the thermodynamic law of conservation.

The halving field broke, dispersing into showers of harmless silver sparks.

Before the sparks hit the ground, Vali was already in his face.

The White Dragon Emperor utilized the momentary distraction of the clash to close the distance, executing an aerial dive that brought his armored fist down in a descending hammer-fist aimed straight at Riser's skull.

Riser met him head-on.

He drove his right fist upward in an unyielding rising uppercut, his knuckles cloaked in dense, white-gold solar fire.

The collision of their fists sounded like two meteorites slamming together at terminal velocity.

The shockwave tore the remaining petrified trees from the bedrock, hurling boulders the size of carriages across the mountain ridge. The stone beneath their boots dropped three feet in an expanding crater, cracking the foundation of the Lilith mountain range for hundreds of yards around.

"Divide!" Albion roared.

"Tempering!" Riser roared back.

Vali drove a savage left hook into Riser's ribs, seeking to shatter his ribcage. Riser absorbed the blow with his tensed abdominal wall, his *Ash Extraction* bone lattice taking the impact with an iron ring, and drove his left palm into Vali's shoulder joint, knocking the dragon off-balance.

They exchanged twenty blows in the span of three heartbeats—fist against fist, claw against palm, armor against tempered muscle.

Each impact unleashed rings of white and crimson shockwaves that blasted the dust into glowing plasma. Vali fought with the feral, hyper-reflexive instincts of an apex predator, his wings providing instantaneous vector changes that allowed him to strike from impossible angles. Riser fought with the absolute, immovable discipline of a veteran general—every parry economical, every counter-strike carrying the crushing density of forged steel.

"Is this your peak, White Dragon?" Riser shouted over the roar of the flames, his amber eyes blazing with imperial arrogance as he deflected an elbow strike with the edge of his hand. "You talk of surpassing the gods, yet your punch carries the weight of a petulant child who has never worked a day at the forge!"

Vali snarled behind his visor, his dragon wings flaring to maximum output. "Do not lecture me on strength, bird! I will tear your wings from your back!"

Vali broke away, soaring twenty feet into the air before diving straight down, both hands clasped into a two-handed overhead executioner's strike cloaked in the absolute, concentrated power of the Vanishing Dragon.
"""
verify_and_save(150, ch150_title, ch150_content)

# ==============================================================================
# Chapter 151: Vali's Divide Against Phoenix Density
# ==============================================================================
ch151_title = "Vali's Divide Against Phoenix Density"
ch151_content = """As Vali plummeted from the smoke-filled sky like a silver comet of destruction, the dragon gauntlets on his forearms screamed with deafening, overwhelming resonance.

"DIVIDE! DIVIDE! DIVIDE! DIVIDE!"

Albion's voice echoed in an unbroken, rhythmic chant that warped the atmosphere around his diving trajectory. This was not a standard touch-based siphon; Vali was releasing his full dragon aura in an omnidirectional dividing field, intending to strip Riser of seventy-five percent of his demonic reserves before the physical strike even made contact.

Cold, cerulean energy cascaded over Riser's shoulders like an icy waterfall from Niflheim.

The draining sensation was violent, biting into the outer mantle of his aura and seeking to rip the solar fire from his pores. In ordinary high-class devils, this level of dividing force would have collapsed their magical circuits instantly, causing their hearts to seize as their demonic reserves were forcibly halved again and again until they fell unconscious.

Riser did not flinch.

He planted his boots into the shattered granite, dropped his center of gravity, and drew his spiritual breath deep into the center of his being.

Within his chest, the five chambers of the *Nirvana Crucible* spun with terrifying, beautiful synchronization.

*Slot 1: Flame Tempering* maintained the internal caloric core at stellar density; *Slot 2: Energy & Heat Absorption* locked its intake valves, refusing to allow outgoing energy leakage; *Slot 3: Ember-Sight* mapped the fluctuating nodes of Vali's diving field; *Slot 4: Ash Extraction* compressed his spiritual meridians into dense, impenetrable crystalline channels; and *Slot 5: Conceptual Resonance* reinforced his fundamental identity as the unyielding solar sovereign.

To divide an object, there must be a divisible medium—an unstable, fluctuating energy signature with gaps between its particles.

Riser's power possessed no gaps.

By digesting the ancient Uruz runes of Asgard, the primordial heat of the Sun-Steed, and the conceptual lessons of the True Longinus, Riser had compressed his demonic mana into a single, seamless, monolithic block of reality.

Albion's dividing field bit into the surface of Riser's aura, but the teeth of the sacred gear found no purchase. The blue dragon energy slid off his shoulders like a dull blade slipping harmlessly across polished diamond.

"What?!" Vali's voice cracked with unmasked shock behind his visor. "The dividing field... it isn't taking hold?!"

"Because you cannot divide that which is whole!" Riser roared.

As Vali's two-handed overhead strike descended, Riser did not raise a block.

He stepped inside the arc of the descending blow.

The silver gauntlets grazed past Riser's left shoulder, tearing the fabric of his coat and leaving a shallow furrow across his collarbone, but Riser paid the damage no mind. His right hand shot out like an iron clamp, moving faster than the eye could follow, and locked directly around Vali's armored throat.

CHOKEHOLD!

The impact tore the air from Vali's lungs. The forward momentum of the White Dragon was halted dead in its tracks, the immense kinetic force absorbed and grounded through Riser's legs into the bedrock.

"My fire does not divide, Vali," Riser growled, his face inches from the silver visor, his amber eyes burning with terrifying solar fury. "It multiplies!"

Riser engaged *Slot 2: Heat Absorption Core* in full reverse overdrive.

A blinding, white-hot burst of pure solar thermal energy discharged directly through the palm of his hand into the throat plate of the Scale Mail. The intense heat flash-boiled the air inside the armor, turning the silver alloy cherry-red in the span of a single heartbeat.

"GAHHH!"

Vali cried out in genuine, agonizing pain as the searing heat scorched through his protective wards, blistering the skin of his neck. The dragon armor around his throat began to warp and soften under the five-thousand-degree thermal blast.

With a furious, desperate surge of will, Vali fired all four back thrusters simultaneously at maximum output, while driving both armored knees upward into Riser's chest.

The double knee-strike struck Riser's sternum with the force of a battering ram. The impact cracked Riser's outer bronze breastplate, forcing his grip on Vali's throat to loosen by an inch.

Vali utilized that millimeter of freedom to twist his torso, discharging a massive blast of silver dragon breath directly into Riser's face at point-blank range.

The resulting explosion hurled both combatants backward, blasting them apart across the smoking ruins of the clearing.
"""
verify_and_save(151, ch151_title, ch151_content)

# ==============================================================================
# Chapter 152: The Floor of the Arena Cracks
# ==============================================================================
ch152_title = "The Floor of the Arena Cracks"
ch152_content = """Riser landed on his feet fifty paces away, his boots skidding across the molten flagstones as he dug his fingers into the ground to arrest his slide.

His charcoal coat was shredded, smoking remnants of wool fluttering around his shoulders. His bronze breastplate bore a deep, jagged dent from Vali's knee-strike, and a thin trail of crimson blood trickled from the corner of his mouth where the point-blank dragon breath had scorched his cheek.

Yet his breathing was calm, rhythmic, and deep. Within three seconds, the golden embers of his immortal bloodline flared, knitting the scorched skin on his face back into flawless, smooth tissue, while his skeletal lattice stabilized without a shudder.

Across the ruined clearing, Vali crashed into the base of the eastern barrier obelisk.

The impact caused the fifty-foot stone pillar to crack along its center, showers of blue ward-sparks raining down upon his armor. Vali slumped to one knee, coughing harshly as his chest heaved for breath. The armor around his throat was blackened and warped, the enamel melted away to expose the glowing silver circuitry beneath.

"Vali!" Arthur called out, taking two steps forward with his hand tightening on Collbrande's hilt. "That is enough! Your neck seals have been breached. If he drives another thermal pulse into that joint, your carotid artery will be severed!"

"Stay back, Arthur!" Vali roared, swatting his hand through the air as he forced himself back to his feet.

His silver armor flickered, the damaged throat plate repairing itself through the expenditure of his demonic reserves. But his visor was gone, retracted into the helm to expose his pale, sweat-streaked face. His blue eyes were wild, unhinged, and burning with a terrifying, primal frenzy that transcended reason.

"Do you feel it, Riser?!" Vali yelled across the clearing, laughing with breathless exhilaration. "This is what it means to be alive! No diplomatic scripts! No noble posturing! Just two sovereigns tearing each other apart to see whose will commands reality!"

"I feel the impatience of an undisciplined child," Riser replied, standing upright and dusting the stone powder from his trousers. "You fight for the thrill of the clash, Vali. You treat combat as an intoxicating narcotic to fill the void left by your broken family. But an addiction is not a philosophy. It gives you momentary ferocity, but it cannot sustain an empire."

Vali's laughter died, replaced by a cold, murderous scowl.

"Then let my addiction drown your empire in ice!"

Vali spread his arms wide.

From the four thrusters on his back, eight massive wings of shimmering silver-white light unfurled, expanding until they spanned sixty feet across the clearing. The temperature in the valley plummeted once more—not from natural cold, but from the absolute suppression of energy. Vali was activating the *Compression Field*, an advanced divine technique that concentrated his dragon aura into an impenetrable, razor-sharp offensive barrier.

He vanished.

He did not fly; he folded the space between his wings and Riser's chest, appearing instantaneously within striking range.

His hands were open claws, wrapped in condensed silver light capable of slicing through dragon bone.

Riser did not attempt to dodge.

*Slot 3: Ember-Sight — Stellar Trajectory Mapping!*

In Riser's amber eyes, the world fragmented into thousandths of a second. He saw the exact vector of Vali's claws, the pivot of his hips, and the blind spot created beneath his left wing-thruster during the transition.

Riser stepped forward into the teeth of the attack.

He tilted his head by half an inch, allowing the right claw to slice through his golden hair, parting several strands. With his left forearm, he parried the second claw outward, the impact sending silver sparks screaming across his skin, and drove his right palm in a brutal, rising strike directly into the exposed hinge beneath Vali's left wing-thruster.

CRACK!

The sound of shattering dragon bone and warped metal echoed off the mountains.

The left wing of light flickered and extinguished. Vali let out a sharp, choked gasp as the asymmetric thrust sent his body spinning off-balance.

Riser capitalized with terrifying, military precision.

He pivoted on his front foot, hooking his right leg behind Vali's ankle, and drove an open-palm strike straight into the center of Vali's chest plate.

The combined force of the sweep and the palm strike slammed Vali violently into the ground.

The granite floor of the clearing could no longer withstand the concentrated forces. With a deafening roar that shook the entire mountain peak, the bedrock collapsed inward.

A two-hundred-foot section of the clearing gave way, plunging both warriors downward into the subterranean cavern beneath the mountain—a dark, echoing abyss filled with jagged stalactites and the glowing red rivers of an active magma reservoir.
"""
verify_and_save(152, ch152_title, ch152_content)

# ==============================================================================
# Chapter 153: Neither Bends, Neither Breaks
# ==============================================================================
ch153_title = "Neither Bends, Neither Breaks"
ch153_content = """They hit the subterranean cavern floor amidst an avalanche of falling boulders and boiling magma spray.

Riser landed with perfect equilibrium, his boots striking a flat basalt outcrop that rose above the river of molten lava. His knees bent slightly to absorb the eighty-foot fall, his coat whipping in the sulfurous drafts rising from the deep volcanic vents.

Thirty yards away, Vali crashed into the side of a massive stalagmite, the stone shattering into jagged rubble as his remaining dragon armor took the impact.

Vali rolled to his feet instantly, his breathing ragged, his silver hair matted with blood and sweat. His left wing-thruster was completely disabled, sparking with dying blue light, and his chest plate was fractured along the center seam.

Yet the descendant of Lucifer refused to yield.

"Dragon's Roar!" Vali shouted, his hands cupping together as a sphere of compressed silver-white dragon breath formed between his palms.

The cavern illuminated with blinding, divine brilliance. The sheer density of the dragon sphere began to pull the surrounding magma upward, warping the subterranean air into a swirling vortex of heat and holy light.

Riser stood on the basalt rock, his amber eyes calm and resolute amidst the roaring sulfur.

He did not summon a shield. He did not retreat toward the surface.

He raised his right arm, extending his index finger toward the glowing sphere.

*Slot 1 & Slot 5: Conceptual Solar Lance!*

The five chambers of the Nirvana Crucible rotated into a single, razor-sharp alignment. The ancestral Phenex flame, tempered by the primordial ember and bound to the conceptual weight of the sun, condensed into a needle-thin beam of pure white-gold light at the tip of his finger.

It was not a wide blast. It was an alchemical puncture tool—the exact principle Riser had derived from observing the True Longinus at the Romanian pass.

"DIE!" Vali roared, unleashing the Dragon's Roar.

A towering beam of blinding silver dragon breath, ten feet in diameter, surged across the cavern like the fury of an angry god, flash-boiling the lava river beneath it and threatening to incinerate everything in its path.

Riser released the lance.

A beam of white-gold light, no thicker than an arrow, shot from his fingertip.

The two attacks met above the center of the magma lake.

There was no deafening explosion.

Instead, Riser's needle-thin solar lance pierced cleanly through the center of the ten-foot dragon beam. Like an iron needle punching through silk, the concentrated density of the Phenex flame split Vali's attack down the middle, unraveling the holy-demonic geometry of the Vanishing Dragon's breath into two harmless streams of dispersed light that splashed against the cavern walls.

The white-gold beam continued forward unbroken.

It struck the central gem of Vali's Balance Breaker chest plate dead center.

SHATTER!

The jewel detonated into a cloud of glittering silver dust. The Scale Mail armor fractured from collar to waist, peeling away from Vali's body like brittle eggshells and dissolving into light-particles.

The concussive follow-through slammed Vali backward into the rock wall, pinning him against the granite as the breath left his lungs in a violent gasp.

The subterranean cavern fell into complete, echoing silence.

Only the bubbling of the magma river and the hiss of cooling stone remained.

Riser lowered his hand, his coat settling smoothly around his waist. Within his chest, the Nirvana Crucible decelerated its rotation, returning to its steady, rhythmic, self-sustaining idle.

He stepped across the basalt stepping stones, walking toward the rock wall where Vali stood leaning against the stone, his head bowed, his hands shaking with utter exhaustion.

Vali slowly lifted his head. His silver hair fell across his bruised forehead, but the manic frenzy in his eyes had faded, replaced by the profound, quiet clarity of a warrior who had tested his absolute limit and found the boundary.

"You split the Dragon's Roar," Vali said, his voice hoarse, coughing up a small fleck of blood. "With a single finger."

"Raw volume is an amateur's substitute for structural density," Riser replied, stopping five paces before him. "You poured ninety percent of your soul into that blast, but you left its core hollow. When an unyielding point meets a hollow wave, the wave shatters every time."

Vali let out a weak, self-deprecating chuckle, resting the back of his head against the cold granite.

"I lost," Vali said simply.

"You did not lose your life," Riser noted, his amber eyes calm. "And you did not bend your knee. For a descendant of Lucifer, that is an acceptable outcome."

From the cavern opening above, Arthur Pendragon and Bikou floated down, landing beside their fallen leader with serious, tense expressions. Arthur immediately placed a hand on Vali's shoulder, channeling a subtle healing pulse into his broken ribs.

"Lord Riser," Arthur said respectfully, bowing his head. "We concede the engagement. And we thank you for your restraint."

"Take him," Riser said, turning his back on the trio. "Tend to his wounds, and teach him that a king does not fight like a rabid dog in an alleyway. When the tournament finals arrive, I expect him to stand in the arena with a mind as sharp as his armor."

Vali looked at Riser's departing back, a faint, genuine smirk touching his lips.

"Until the finals, Phenex," Vali muttered softly.
"""
verify_and_save(153, ch153_title, ch153_content)

# ==============================================================================
# Chapter 154: Rizevim's Treachery Exposed
# ==============================================================================
ch154_title = "Rizevim's Treachery Exposed"
ch154_content = """Ten minutes after Arthur and Bikou transported the wounded White Dragon from the subterranean cavern, Riser ascended through the collapsed fissure to the surface of the mountain clearing.

The four boundary obelisks were gone, having disintegrated under the stress of the battle. The air smelled of burnt sulfur, ozone, and pine resin.

Waiting at the perimeter of the ruined clearing was the command core of House Phenex.

Yubelluna stood with her golden staff planted in the dirt, her dark violet hair whipping in the mountain wind, while Karlamine and Siris stood with their hands resting on their weapons, their eyes scanning the treeline for secondary ambushes. Beside them, Ravel was kneeling beside a portable communications slate, her youthful face pale and drawn tight with acute tactical concern.

The moment Riser emerged from the treeline, his retainers straightened into rigid attention.

"Lord Riser!" Yubelluna breathed, her dark violet eyes sweeping over him with profound relief, taking in his torn coat and the faint scorch marks across his collarbone. "You are unharmed."

"A minor sparring session with an energetic lizard," Riser replied smoothly, unbuttoning the ruined remnants of his coat and tossing the scorched fabric to the ground. "Status report, Ravel. Your emergency beacons activated three times during my descent."

Ravel stood up, holding a burning parchment scroll stamped with the crimson seal of the Lilith Ministry of Defense.

"Brother, the tournament has been placed on indefinite emergency recess," Ravel reported, her voice trembling slightly with suppressed rage. "Two hours ago, while the diplomatic retinues were assembled for the ceremonial banquets in the capital, the Old Satan faction initiated a coordinated uprising across the southern Underworld provinces."

Riser's amber eyes narrowed into cold, razor-sharp slits. "Rizevim."

"Yes," Ravel confirmed, handing the scroll to her brother. "Rizevim Livan Lucifer personally led an assault on the central archives in Lilith, attempting to seize the ancestral seals of the Great War bloodlines. While the royal guards rallied to defend the capital, three separate strike forces attacked the territorial estates of the conservative houses."

Karlamine stepped forward, her hand tightening around the wire-wrapped pommel of her Uruz-tempered *Solar Edge* rapier. "And our domain, Lady Ravel?"

Ravel's jaw tightened. "The southern Phenex stronghold at Mount Tartarus is under direct siege. A force of five hundred rogue devil irregulars, reinforced by rogue stray magicians and foreign mercenaries wielding mass-produced holy relics from the Khaos Brigade, breached the outer gate twenty minutes ago."

The clearing went completely still.

Karlamine's grey eyes flared with murderous fury, while Siris rested her meteoric greatsword on her shoulder, her grin turning vicious and predatory.

"They chose our house?" Siris laughed coldly, the sound like grinding stones. "Of all the seventy-two pillars in the Underworld, those traitorous dogs decided to attack the Phoenix nest?"

"They did not attack at random," Riser spoke, his baritone voice dropping into a register of icy, absolute calm that sent chills down the spines of the surrounding forest. "Mount Tartarus holds the secondary volcanic refineries where our alchemical division processes the basalt alloy and refined ash for our peerage armaments. Rizevim knows that if he cannot defeat us in the arena, he must cripple our logistical spine before the Tri-Faction alliance solidifies."

Riser turned to face his retainers.

He reached into his pocket, his fingers briefly brushing the cold glass vial of Ophis's infinite dragon essence resting safely against his ribs.

The pieces were on the board. The peace summit had ended; the tournament had been interrupted; and the hidden rot of the Underworld was finally crawling out into the open daylight.

"Assemble the peerage," Riser commanded, his voice carrying the immovable authority of an absolute sovereign. "Mobilize all fifteen pieces. Every Knight, every Rook, every Bishop, and every Pawn. We do not wait for the Lilith military council to debate jurisdiction, and we do not request permission from the Four Satans."

Riser raised his right hand, a brilliant, golden transport circle igniting beneath the boots of the entire vanguard.

"House Phenex marches to Tartarus. And we will leave no traitors alive to see the dawn."
"""
verify_and_save(154, ch154_title, ch154_content)

print("\nBatch 15 (Chapters 145-154) completed successfully!")
