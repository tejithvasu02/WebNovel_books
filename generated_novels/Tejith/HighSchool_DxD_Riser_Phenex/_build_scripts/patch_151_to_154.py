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
# Chapter 151: Vali's Divide Against Phoenix Density
# ==============================================================================
ch151_title = "Vali's Divide Against Phoenix Density"
ch151_content = """As Vali plummeted from the smoke-filled sky like a silver comet of destruction, the dragon gauntlets on his forearms screamed with deafening, overwhelming resonance.

"DIVIDE! DIVIDE! DIVIDE! DIVIDE!"

Albion's voice echoed in an unbroken, rhythmic chant that warped the atmosphere around his diving trajectory. This was not a standard touch-based siphon; Vali was releasing his full dragon aura in an omnidirectional dividing field, intending to strip Riser of seventy-five percent of his demonic reserves before the physical strike even made contact. The silver light pulsed outward in concentric rings, chilling the air to absolute frostbite and causing the ground beneath them to crack under the sudden suppression of thermal energy.

Cold, cerulean energy cascaded over Riser's shoulders like an icy waterfall from Niflheim.

The draining sensation was violent, biting into the outer mantle of his aura and seeking to rip the solar fire from his pores. In ordinary high-class devils, this level of dividing force would have collapsed their magical circuits instantly, causing their hearts to seize as their demonic reserves were forcibly halved again and again until they fell unconscious upon the stones. Even an ultimate-class warrior would feel their limbs grow heavy, their vision blurring as their vital energy drained into the White Dragon's core to replenish his stamina.

Within the spiritual depths of the divine gear, the ancient dragon Albion roared in frustration. *It will not yield!* the dragon cried within Vali's consciousness. *His soul is not an open pool of mana; it is an impenetrable, compressed block of solid law! The dividing field cannot find a seam!*

Riser did not flinch. He did not yield a single inch of ground.

He planted his boots into the shattered granite, dropped his center of gravity, and drew his spiritual breath deep into the center of his being.

Within his chest, the five chambers of the *Nirvana Crucible* spun with terrifying, beautiful synchronization.

*Slot 1: Flame Tempering* maintained the internal caloric core at stellar density; *Slot 2: Energy & Heat Absorption* locked its intake valves, refusing to allow outgoing energy leakage; *Slot 3: Ember-Sight* mapped the fluctuating nodes of Vali's diving field; *Slot 4: Ash Extraction* compressed his spiritual meridians into dense, impenetrable crystalline channels; and *Slot 5: Conceptual Resonance* reinforced his fundamental identity as the unyielding solar sovereign.

To divide an object, there must be a divisible medium—an unstable, fluctuating energy signature with gaps between its particles.

Riser's power possessed no gaps.

By digesting the ancient Uruz runes of Asgard, the primordial heat of the Sun-Steed, and the conceptual lessons of the True Longinus, Riser had compressed his demonic mana into a single, seamless, monolithic block of reality. His soul was not an open pool of magical liquid; it was an alchemically sealed vault of solid volcanic iron. The Uruz frequency anchored his presence into the bedrock, declaring that what was forged in the sun could not be diminished by mortal mathematics.

Albion's dividing field bit into the surface of Riser's aura, but the teeth of the sacred gear found no purchase. The blue dragon energy slid off his shoulders like a dull blade slipping harmlessly across polished diamond.

"What?!" Vali's voice cracked with unmasked shock behind his visor, his wings trembling as the drain failed. "The dividing field... it isn't taking hold?! That is impossible! Albion's authority has no limits! No devil can resist the siphoning field!"

"Because you cannot divide that which is whole!" Riser roared, his voice drowning out the howling gale. "Your dragon steals from those who leak their strength through vanity and hesitation. My power is sealed by iron law! You rely on a divine parasite to elevate your standing, but a stolen strength is a fragile illusion before an artisan who has tempered his own soul!"

As Vali's two-handed overhead strike descended, Riser did not raise a block.

He stepped inside the arc of the descending blow.

The silver gauntlets grazed past Riser's left shoulder, tearing the fabric of his coat and leaving a shallow furrow across his collarbone, but Riser paid the damage no mind. His right hand shot out like an iron clamp, moving faster than the eye could follow, and locked directly around Vali's armored throat.

CHOKEHOLD!

The impact tore the air from Vali's lungs. The forward momentum of the White Dragon was halted dead in its tracks, the immense force absorbed and grounded through Riser's legs into the bedrock. The granite beneath their boots cracked in spiderweb fractures, but Riser's posture did not shift by a millimeter.

"My fire does not divide, Vali," Riser growled, his face inches from the silver visor, his amber eyes burning with terrifying solar fury. "It multiplies!"

Riser engaged *Slot 2: Heat Absorption Core* in full reverse overdrive.

A blinding, white-hot burst of pure solar thermal energy discharged directly through the palm of his hand into the throat plate of the Scale Mail. The intense heat flash-boiled the air inside the armor, turning the silver alloy cherry-red in the span of a single heartbeat.

"GAHHH!"

Vali cried out in genuine, agonizing pain as the searing heat scorched through his protective wards, blistering the skin of his neck. The dragon armor around his throat began to warp and soften under the five-thousand-degree thermal blast, the runic seals on the collar dissolving into white steam. The pain was searing, unendurable, burning away the arrogant smirk from Vali's mind.

With a furious, desperate surge of will, Vali fired all four back thrusters simultaneously at maximum output, while driving both armored knees upward into Riser's chest.

The double knee-strike struck Riser's sternum with the force of a battering ram. The impact cracked Riser's outer bronze breastplate, forcing his grip on Vali's throat to loosen by an inch.

Vali utilized that millimeter of freedom to twist his torso, discharging a concentrated blast of silver dragon breath directly into Riser's face at point-blank range.

The resulting explosion hurled both combatants backward, blasting them apart across the smoking ruins of the clearing. Riser carved deep trenches through the flagstones as he slid back, his chest smoking, while Vali crashed into the distant barrier obelisk with a deafening ring of cracked stone. The air between them was choked with boiling ozone and glowing sparks of silver dragon mana, neither warrior willing to concede the field.
"""
verify_and_save(151, ch151_title, ch151_content)

# ==============================================================================
# Chapter 152: The Floor of the Arena Cracks
# ==============================================================================
ch152_title = "The Floor of the Arena Cracks"
ch152_content = """Riser landed on his feet fifty paces away, his boots skidding across the molten flagstones as he dug his fingers into the ground to arrest his slide.

His charcoal coat was shredded, smoking remnants of wool fluttering around his shoulders. His bronze breastplate bore a deep, jagged dent from Vali's knee-strike, and a thin trail of crimson blood trickled from the corner of his mouth where the point-blank dragon breath had scorched his cheek.

Yet his breathing was calm, rhythmic, and deep. Within three seconds, the golden embers of his immortal bloodline flared, knitting the scorched skin on his face back into flawless, smooth tissue, while his skeletal lattice stabilized without a shudder. The Nirvana Crucible hummed in his chest, feeding on the residual heat of the explosion to replenish his minor expenditures. Through the smoke, his amber eyes remained sharp, calculating, and untamed.

Across the ruined clearing, Vali crashed into the base of the eastern barrier obelisk.

The impact caused the fifty-foot stone pillar to crack along its center, showers of blue ward-sparks raining down upon his armor. Vali slumped to one knee, coughing harshly as his chest heaved for breath. The armor around his throat was blackened and warped, the enamel melted away to expose the glowing silver circuitry beneath. A steady stream of blood leaked from beneath his collar, staining the white plate.

"Vali!" Arthur called out from the boundary line, taking two rapid steps forward with his hand tightening on Collbrande's hilt. "That is enough! Your neck seals have been breached. If he drives another thermal pulse into that joint, your carotid artery will be severed!"

"Stay back, Arthur!" Vali roared, swatting his hand through the air as he forced himself back to his feet. "Do not interfere! This is my duel! If I cannot defeat a devil who fights with his bare hands, how can I ever face the Red Dragon Emperor at his zenith?!"

Arthur paused, his expression dark with concern. Beside him, Bikou leaned forward on his staff, his playful smile completely replaced by grim admiration. "The Phenex isn't just surviving, Arthur," Bikou noted in a low whisper. "He's reading Vali like an open ledger. Look at his footing. He hasn't wasted a single movement since the opening bell."

Vali's silver armor flickered, the damaged throat plate repairing itself through the heavy expenditure of his demonic reserves. But his visor was gone, retracted into the helm to expose his pale, sweat-streaked face. His blue eyes were wild, unhinged, and burning with a terrifying, primal frenzy that transcended reason. He wiped the blood from his chin with the back of his gauntlet, his breath hissing through clenched teeth.

"Do you feel it, Riser?!" Vali yelled across the clearing, laughing with breathless exhilaration. "This is what it means to be alive! No diplomatic scripts! No noble posturing! Just two sovereigns tearing each other apart to see whose will commands reality!"

"I feel the impatience of an undisciplined child," Riser replied, standing upright and dusting the stone powder from his trousers. "You fight for the thrill of the clash, Vali. You treat combat as an intoxicating narcotic to fill the void left by your broken family. But an addiction is not a philosophy. It gives you momentary ferocity, but it cannot sustain an empire. When the high fades, you are left with nothing but broken bones and empty hands. If that is all your dragon represents, then your legacy will be forgotten the moment a colder predator arrives."

Vali's laughter died, replaced by a cold, murderous scowl.

"Then let my addiction drown your empire in ice!"

Vali spread his arms wide, his knuckles white with fury.

From the four thrusters on his back, eight wings of shimmering silver-white light unfurled, expanding until they spanned sixty feet across the clearing. The temperature in the valley plummeted once more—not from natural cold, but from the absolute suppression of energy. Vali was activating the *Compression Field*, an advanced divine technique that concentrated his dragon aura into an impenetrable, razor-sharp offensive barrier.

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

The left wing of light flickered and extinguished. Vali let out a sharp, choked gasp as the asymmetric thrust sent his body spinning off-balance. The balance of his flight vector was instantly destroyed, the remaining thrusters coughing dying blue embers.

Riser capitalized with terrifying, military precision.

He pivoted on his front foot, hooking his right leg behind Vali's ankle, and drove an open-palm strike straight into the center of Vali's chest plate. His palm burned with concentrated solar authority, transferring the full momentum of his advance directly into the dragon's ribcage.

The combined force of the sweep and the palm strike slammed Vali violently into the ground.

The granite floor of the clearing could no longer withstand the concentrated forces. With a deafening roar that shook the entire mountain peak, the bedrock collapsed inward under the sheer tectonic strain. Fissures of blinding red heat ripped across the flagstones, splitting the ancient foundation of the plateau into jagged slabs.

A two-hundred-foot section of the clearing gave way, plunging both warriors downward into the subterranean cavern beneath the mountain—a dark, echoing abyss filled with jagged stalactites and the glowing red rivers of an active magma reservoir. They fell through the smoke and darkness like falling stars, the fury of their duel dragging them into the molten depths of the world.
"""
verify_and_save(152, ch152_title, ch152_content)

# ==============================================================================
# Chapter 153: Neither Bends, Neither Breaks
# ==============================================================================
ch153_title = "Neither Bends, Neither Breaks"
ch153_content = """They hit the subterranean cavern floor amidst an avalanche of falling boulders and boiling magma spray.

Riser landed with perfect equilibrium, his boots striking a flat basalt outcrop that rose above the river of molten lava. His knees bent slightly to absorb the eighty-foot fall, his coat whipping in the sulfurous drafts rising from the deep volcanic vents. The heat in this subterranean chamber was fierce enough to boil water in seconds, but to Riser, the ambient magma was merely a natural extension of his element, recharging his reserves through the passive intake of the Crucible. The air was rich with sulfur and mineral ash, elements that sang in harmony with the third and fourth chambers in his chest.

Thirty yards away, Vali crashed into the side of a towering stalagmite, the stone shattering into jagged rubble as his remaining dragon armor took the impact.

Vali rolled to his feet instantly, his breathing ragged, his silver hair matted with blood and sweat. His left wing-thruster was completely disabled, sparking with dying blue light, and his chest plate was fractured along the center seam.

Yet the descendant of Lucifer refused to yield. His warrior pride, forged in the blood of the Great Satan, burned brighter than ever in the face of impending defeat.

"Dragon's Roar!" Vali shouted, his hands cupping together as a sphere of compressed silver-white dragon breath formed between his palms.

The cavern illuminated with blinding, divine brilliance. The sheer density of the dragon sphere began to pull the surrounding magma upward, warping the subterranean air into a swirling vortex of heat and holy light. The ceiling trembled, stalactites snapping free and plunging into the boiling lava below with loud hisses of steam.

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

The follow-through slammed Vali backward into the rock wall, pinning him against the granite as the breath left his lungs in a violent gasp.

The subterranean cavern fell into complete, echoing silence.

Only the bubbling of the magma river and the hiss of cooling stone remained.

Riser lowered his hand, his coat settling smoothly around his waist. Within his chest, the Nirvana Crucible decelerated its rotation, returning to its steady, rhythmic, self-sustaining idle. The battle was concluded not through attrition, but through the triumph of structural mastery over unshaped volume.

He stepped across the basalt stepping stones, walking toward the rock wall where Vali stood leaning against the stone, his head bowed, his hands shaking with utter exhaustion.

Vali slowly lifted his head. His silver hair fell across his bruised forehead, but the manic frenzy in his eyes had faded, replaced by the profound, quiet clarity of a warrior who had tested his absolute limit and found the boundary.

"You split the Dragon's Roar," Vali said, his voice hoarse, coughing up a small fleck of blood. "With a single finger."

"Raw volume is an amateur's substitute for structural density," Riser replied, stopping five paces before him. "You poured ninety percent of your soul into that blast, but you left its core hollow. When an unyielding point meets a hollow wave, the wave shatters every time. If you wish to reach the summit, Vali, learn to temper your energy before you unleash it. A dragon without an anvil is merely a flying torch."

Vali let out a weak, self-deprecating chuckle, resting the back of his head against the cold granite.

"I lost," Vali said simply.

"You did not lose your life," Riser noted, his amber eyes calm. "And you did not bend your knee. For a descendant of Lucifer, that is an acceptable outcome."

From the cavern opening above, Arthur Pendragon and Bikou floated down, landing beside their fallen leader with serious, tense expressions. Arthur immediately placed a hand on Vali's shoulder, channeling a subtle healing pulse into his broken ribs, while Bikou whistled softly at the pulverized stalagmites.

"Lord Riser," Arthur said respectfully, bowing his head. "We concede the engagement. And we thank you for your restraint."

"Take him," Riser said, turning his back on the trio. "Tend to his wounds, and teach him that a king does not fight like a rabid dog in an alleyway. When the tournament finals arrive, I expect him to stand in the arena with a mind as sharp as his armor."

Vali looked at Riser's departing back, a faint, genuine smirk touching his lips.

"Until the finals, Phenex," Vali muttered softly, closing his eyes as Arthur activated their retrieval circle.
"""
verify_and_save(153, ch153_title, ch153_content)

# ==============================================================================
# Chapter 154: Rizevim's Treachery Exposed
# ==============================================================================
ch154_title = "Rizevim's Treachery Exposed"
ch154_content = """Ten minutes after Arthur and Bikou transported the wounded White Dragon from the subterranean cavern, Riser ascended through the collapsed fissure to the surface of the mountain clearing.

The four boundary obelisks were gone, having disintegrated under the stress of the battle. The air smelled of burnt sulfur, ozone, and pine resin. The plateau was completely unrecognizable, scarred with deep craters and rivers of cooling slag.

Waiting at the perimeter of the ruined clearing was the command core of House Phenex.

Yubelluna stood with her golden staff planted in the dirt, her dark violet hair whipping in the mountain wind, while Karlamine and Siris stood with their hands resting on their weapons, their eyes scanning the treeline for secondary ambushes. Beside them, Ravel was kneeling beside a portable communications slate, her youthful face pale and drawn tight with acute tactical concern. Nearby, Xuelan and Isla held defensive positions, their basalt bucklers ready for immediate engagement. Further back along the tree line, the marksmen Burent and Marion guarded the perimeter with their repeating crossbows and wire-traps, while Mihae, Shuriya, Mira, and the twin scouts Ni and Li stood in unified formation.

The moment Riser emerged from the treeline, his retainers straightened into rigid attention.

"Lord Riser!" Yubelluna breathed, her dark violet eyes sweeping over him with profound relief, taking in his torn coat and the faint scorch marks across his collarbone. "You are unharmed."

"A minor sparring session with an energetic lizard," Riser replied smoothly, unbuttoning the ruined remnants of his coat and tossing the scorched fabric to the ground. "Status report, Ravel. Your emergency beacons activated three times during my descent."

Ravel stood up, holding a burning parchment scroll stamped with the crimson seal of the Lilith Ministry of Defense.

"Brother, the tournament has been placed on indefinite emergency recess," Ravel reported, her voice trembling slightly with suppressed rage. "Two hours ago, while the diplomatic retinues were assembled for the ceremonial banquets in the capital, the Old Satan faction initiated a coordinated uprising across the southern Underworld provinces."

Riser's amber eyes narrowed into cold, razor-sharp slits. "Rizevim."

"Yes," Ravel confirmed, handing the scroll to her brother. "Rizevim Livan Lucifer personally led an assault on the central archives in Lilith, attempting to seize the ancestral seals of the Great War bloodlines. While the royal guards rallied to defend the capital, three separate strike forces attacked the territorial estates of the conservative houses."

Karlamine stepped forward, her hand tightening around the wire-wrapped pommel of her Uruz-tempered *Solar Edge* rapier. "And our domain, Lady Ravel?"

Ravel's jaw tightened, her blue eyes flashing with cold fury. "The southern Phenex stronghold at Mount Tartarus is under direct siege. A force of five hundred rogue devil irregulars, reinforced by rogue stray magicians and foreign mercenaries wielding mass-produced holy relics from the Khaos Brigade, breached the outer gate twenty minutes ago."

The clearing went completely still.

Karlamine's grey eyes flared with murderous fury, while Siris rested her meteoric greatsword on her shoulder, her grin turning vicious and predatory.

"They chose our house?" Siris laughed coldly, the sound like grinding stones. "Of all the seventy-two pillars in the Underworld, those traitorous dogs decided to attack the Phoenix nest?"

"They did not attack at random," Riser spoke, his baritone voice dropping into a register of icy, absolute calm that sent chills down the spines of the surrounding forest. "Mount Tartarus holds the secondary volcanic refineries where our alchemical division processes the basalt alloy and refined ash for our peerage armaments. Rizevim knows that if he cannot defeat us in the arena, he must cripple our logistical spine before the Tri-Faction alliance solidifies."

Riser paused, glancing toward the southern horizon where faint plumes of black magical smoke were rising against the crimson Underworld sky.

"He believes we are pinned in Lilith awaiting bureaucratic clearance from the Four Satans. He expects Sirzechs and Serafall to spend hours debating military deployment protocols in the council chambers."

Riser turned to face his retainers.

He reached into his pocket, his fingers briefly brushing the cold glass vial of Ophis's infinite dragon essence resting safely against his ribs.

The pieces were on the board. The peace summit had ended; the tournament had been interrupted; and the hidden rot of the Underworld was finally crawling out into the open daylight.

"Assemble the peerage," Riser commanded, his voice carrying the immovable authority of an absolute sovereign. "Mobilize all fifteen pieces. Every Knight, every Rook, every Bishop, and every Pawn. We do not wait for the Lilith military council to debate jurisdiction, and we do not request permission from the Four Satans."

Yubelluna raised her golden staff, her violet eyes blazing with dark magic. "The teleportation gate is linked directly to the Tartarus command bunker, my Lord. The garrison is holding the second redoubt, but casualties are mounting. The alchemical crucibles have been sealed behind emergency blast doors, but the outer foundry is burning."

"Then we will ensure the traitors pay for every drop of Phenex blood with their lives," Riser declared, stepping into the center of the clearing. His amber eyes swept over each member of his peerage, seeing the fierce, unshakeable resolve in their eyes. "Karlamine, Siris, take point on the gate. Xuelan, Isla, secure the redoubt doors. Marksmen, load your fire-crystal magazines and establish interlocking kill zones from the high catwalks. Mihae, prepare the triage wards in the inner sanctuary. We show the Underworld what happens to dogs who attempt to pillage the Phoenix hearth."

Riser raised his right hand, a brilliant, golden transport circle igniting beneath the boots of the entire vanguard. The ancient Phenex crest burned brightly in the center of the magic circle, surrounded by the sharp geometric runes of Uruz and Sowilo. The demonic mana humming through the glyphs was vast, ancient, and terrifying in its absolute purity.

"House Phenex marches to Tartarus. And we will leave no traitors alive to see the dawn."

With a roar of golden light, the transport circle flashed, carrying the Phoenix King and his vanguard into the fires of the southern war.
"""
verify_and_save(154, ch154_title, ch154_content)

print("\nBatch 15 (Chapters 151-154) expansion completed successfully!")
