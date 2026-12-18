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
# CHAPTER 175
# ==============================================================================
ch175_title = "Trihexa's Core Roars"
ch175_content = """
The loss of its third head did not subdue the Emperor Beast of 666; it stripped away the last vestige of its primordial lethargy.

The boiling sea churned with violent, vertical geysers of black foam as Trihexa's remaining six heads reared backward in unified fury. Their vacant, milky-white eyes flared with an ominous, sickly violet luster that cast long, grotesque shadows across the shattered coastal cliffs. The sound of their collective roar was not a beastial shriek, but an apocalyptic frequency that resonated through the dimensional fabric, causing the stone ramparts of distant frontier fortresses to crack and crumble into powdered dust.

Slowly, deliberately, the six monstrous serpentine necks began to converge toward a single focal point above the creature's chest.

At the spatial intersection of their six gaping maws, a sphere of concentrated eradication energy began to coalesce. It was an abomination of pure chaos—an unstable, churning singularity composed of pitch-black void, deep crimson antimatter, and toxic chartreuse corruption.

The physical laws governing the local atmosphere warped instantly. The gravitational field around the forming sphere became so dense that millions of tons of ocean water were pulled upward in spiraling, reverse cataracts, orbiting the glowing sphere like moons around a dead planet. Loose basalt boulders weighing fifty tons were ripped from the seafloor and drawn into the singularity, dissolving into molecular vapor before they could even touch its glowing surface.

"Telemetry alarm! Telemetry alarm!" Ravel's voice cracked through the telepathic command array, stripped of its usual calm composure. "The energy output at the beast's center maw is climbing exponentially! It has already exceeded the threshold of three high-tier strategic spells combined! If that sphere discharges along its current trajectory, it will vaporize the continental shelf and crack the tectonic plate beneath the Underworld!"

Through the shared tactical link, Sona Sitri's urgent analysis chimed in from the Sitri monitoring bunker. "Lady Ravel's calculations are precise. The shear vectors show an expanding cone of complete atomization. The barrier arrays along the Bael river delta will disintegrate upon contact, and the back-surge will fracture the subterranean vaults where eighty thousand refugees are sheltered. We have zero magical wards capable of reflecting that density."

From his position on the western flank, Governor General Azazel's voice cut through the emergency frequency, breathless and urgent. "Allied forces, break formation immediately! Scatter to the high-altitude barrier! No conventional ward or barrier can endure a direct hit from that core discharge! Move! Move!"

Across the coastline, angelic legions and devil auxiliaries scrambled in desperate retreat, their flight wings leaving frantic streaks of white and red across the storm clouds.

Yet on his floating obsidian crag, Riser Phenex did not take flight toward safety.

He stood with his boots planted firmly upon the black rock, his arms folded loosely across his chest, his dark coat whipping in the howling gale. His golden Phenex wings remained half-furled behind his shoulders, glowing with a soft, steady ember-light that neither flickered nor dimmed under the crushing atmospheric pressure.

Through the third slot of his spiritual vessel—the all-seeing lattice of Ember-Sight—Riser analyzed the forming singularity with cold, clinical precision.

He saw the turbulent currents of primordial mana feeding the core from the beast's spinal column; he mapped the six distinct conduits of void energy flowing from each maw; and he calculated the precise microsecond when the core density would reach critical mass. Where others saw an unstoppable tide of cosmic annihilation that demanded flight, Riser saw an unprecedented alchemical opportunity.

"Lord Riser, you must withdraw!" Karlamine shouted through the link, her voice strained as she hovered two leagues to the south with the vanguard. "The thermal density alone will consume you before the shockwave dissipates!"

"A king does not turn his back upon his realm, Karlamine," Riser answered softly, his baritone steady, deep, and unshakeable. "If we scatter, the blast will tear through the civilian evacuation corridors in the lowlands. House Phenex stands upon this ground."

In the rear command redoubt, Yubelluna tightened her grip on her crystal staff, her eyes burning with fierce loyalty. She did not argue; she knew her King better than anyone in the three realms. When Riser spoke with that quiet, immovable cadence, reality itself was expected to adjust, not him.

"Vanguard, cease your retreat!" Yubelluna commanded the peerage. "Establish secondary containment glyphs behind Lord Riser's coordinates! If our King holds the line, our duty is to ensure the earth does not slip beneath his boots!"

"Rook line, anchor the foundations!" Isla and Xuelan roared in unison, slamming their heavy basalt bulwarks into the cliffside, driving their iron spikes into the bedrock to absorb the ambient gravitational tremors.

Beside them, the eight Pawns locked into their defensive crescent. Burent and Marion readied suppression fields along the lower gullies, while Shuriya wrapped her glowing chains around the command redoubt pillars to reinforce the stone against the vacuum draft. Ile and Nel revved their sawblades in grim rhythm, standing shoulder to shoulder with Ni, Li, and Mira. The fifteen retainers of House Phenex held their ground in the face of absolute doom, united by their absolute faith in their sovereign.

High in the sky, Trihexa's six heads reached the apex of their concentration.

The churning sphere of apocalypse energy shrank from three hundred yards wide to a dense, ultra-compressed orb of absolute blackness, thirty cubits across. The light around it died completely, creating a hollow void in the sky that seemed to swallow existence itself.

The beast opened its maws wide.

Riser stepped forward to the very edge of the obsidian crag, his amber eyes igniting with twin rings of blazing solar fire. Within his chest, the Nirvana Crucible spun with hungry, ferocious anticipation.

"Let it come," Riser whispered to the howling wind. "Let the beast discover what real fire feels like."
"""

# ==============================================================================
# CHAPTER 176
# ==============================================================================
ch176_title = "Apocalypse Ash Siphoned"
ch176_content = """
The apocalypse sphere discharged with a sound that tore through the auditory senses of every living creature in the three realms—a dead, hollow snap of shattered dimensional space, followed by an absolute silence as the sound waves themselves were obliterated by the beam's passage.

A pillar of pitch-black eradication energy, fifty cubits in diameter and wrapped in crackling coils of violet lightning, surged across the boiling sea. It did not push the air; it vaporized the atmosphere into nothingness, leaving a vacuum tunnel through the storm clouds that revealed the cold darkness of the upper stratosphere.

The trajectory was aimed squarely at the continental shelf, a direct path toward the heart of the Underworld.

Standing directly in the path of the beam, Riser Phenex did not flinch.

He bent his knees, lowering his center of gravity, and drove his boots three inches deep into the solid obsidian crag. Simultaneously, he thrust both hands forward, palms facing the oncoming oblivion.

"Nirvana Crucible: Dual Chamber Engagement!" Riser's voice resonated through the heavens like a brass bell struck by a god. "Slot 2: Heat-Absorption Core! Slot 5: Reality-Anchor Flame!"

From Riser's body, an aura of deep, rich amber fire erupted, instantly fusing with the shimmering silver radiance of his Luciferian bloodline refinement. The two sovereign concepts interlocked in a spherical barrier fifty cubits wide that locked the local coordinates of space in place. To the universe, that small sphere of stone and flesh was no longer subject to physical momentum, gravitational shear, or spatial displacement. It was an unyielding, immovable reality-anchor.

An instant later, the apocalypse beam struck.

The impact was beyond the descriptive limits of mortal language.

The sheer destructive energy slammed into Riser's barrier with the weight of a falling moon. The ocean beneath the crag was instantly blasted downward, exposing the jagged bedrock of the seafloor two miles below before the surrounding water could rush back in. Plumes of white steam rose ten thousand feet into the sky, forming a mushroom cloud that spanned forty leagues.

Inside the beam, Riser's ceremonial coat dissolved into fine ash in a fraction of a second. His skin charred to black charcoal under the unimaginable heat, his hair scorched, and the gold embroidery of his vestments vaporized into thin air.

Yet before the necrotic corruption could pierce his muscles, Slot 1—the Ancestral Phenex Flame—ignited in a screaming cycle of rebirth.

Cells regenerated faster than the void could disintegrate them. New flesh, dense and gleaming like tempered bronze, bloomed beneath the scorched layers, bathed in the inextinguishable vitality of a true Phoenix sovereign. Destruction and creation clashed across every square millimeter of his body in a furious, screaming equilibrium.

And then, Riser threw open the maw of his vessel.

"Drink!" Riser roared, his eyes blazing through the black plasma. "Drink down the fire of the end times!"

Slot 2—the Heat-Absorption Core—expanded its thermal vortex to absolute capacity. The void-like hunger of the second chamber began to pull the black eradication energy inward, funneling the apocalyptic beam directly into the spinning stone vessel inside his chest.

The foreign energy screamed as it was dragged into the alchemical engine. The chaotic, primordial curses of 666, which had resisted the holy relics of the biblical God for millennia, found themselves trapped within a five-chambered crucible designed to dismantle and refine all things.

Within the fourth chamber, the Ash Extraction Core spun at blinding velocity. The chaotic void energy was stripped of its corrosive intent, broken down into its fundamental atomic components, and compressed into heavy, purified alchemical ash. The primordial power of the beast was not wasted; it was transformed into dense, refined fuel that flowed into Riser's meridians like liquid gold.

Slowly, impossibly, the fifty-cubit beam began to narrow.

To the allied commanders watching through the high-altitude scrying mirrors, the sight was nothing short of miraculous.

The terrifying beam of apocalypse energy, capable of shattering a continent, was being drawn toward the lone, bare-chested devil standing upon the rock like water being sucked down a whirlpool. Inch by inch, the black torrent was swallowed into Riser's outstretched palms, until only ribbons of fading purple lightning flickered across his forearms.

Sirzechs Lucifer, hovering three leagues to the east in his True Form, felt his demonic senses reel in profound astonishment. "He is not blocking it," Sirzechs transmitted through the royal link, his voice filled with awe. "He is absorbing the entire conceptual mass of the beam into his own spiritual vessel. That level of alchemical containment has never existed in devil history."

With a final, gasping hiss of displaced atmosphere, the beam vanished entirely.

Silence fell over the boiling sea.

Trihexa's six heads recoiled in utter bewilderment, their jaws smoking, their empty white eyes shifting frantically as they struggled to comprehend how their ultimate attack had produced zero destruction.

On the obsidian crag, Riser Phenex stood tall and unyielding.

His clothes were torn away, his muscular chest and broad shoulders exposed to the rain, bathed in a soft, luminescent sheen of golden and silver embers. He exhaled a long, heavy plume of grey alchemical ash from his lips, his breathing steady, his heart beating with the heavy, rhythmic thrum of an ancient forge.

Inside his spiritual vessel, the Nirvana Crucible hummed with unprecedented density. He had not merely endured the apocalypse.

He had digested it.
"""

# ==============================================================================
# CHAPTER 177
# ==============================================================================
ch177_title = "The Crimson Emperor Arrives"
ch177_content = """
Before the stunned battlefield could process the impossibility of Riser's survival, the sky above the northern boundary sea fractured.

It was not the jagged, tearing rupture of a dimensional rift created by magical corruption; it was a clean, absolute shattering of the spatial firmament, like a sheet of pure crystal struck by the hammer of a titan. A crack spanning five hundred miles opened across the upper atmosphere, glowing with an intense, radiant crimson light that banished the sulfurous gloom in a heartbeat.

And from that boundless chasm between realities, the true apex of existence descended into the mortal world.

Great Red.

The True Dragon. The Dragon of Dragons. The Emperor of Dreams.

Its physical presence defied the geographical scale of the world. Each scale covering its serpentine body was the size of a castle gate, colored the deep, lustrous hue of freshly spilled divine blood, polished to a mirror sheen that reflected the starlight of forgotten galaxies. Its wings, spanning hundreds of cubits from tip to tip, did not flap with frantic effort; they moved with lazy, majestic undulations that pushed aside millions of tons of storm clouds with every stroke.

The creature radiated no malice, no hostility, and no pride. It did not need to announce its majesty with theatrical roars or threatening displays of power.

Its very existence was an absolute truth.

The moment Great Red breached the dimensional divide, the atmospheric pressure across the entire northern hemisphere stabilized instantly. The violent gravity whirlpools that Trihexa had created collapsed into calm, gentle swells. The toxic sulfurous fog that had choked the coastline was swept clean by a fresh, crisp breeze that smelled of high alpine ozone and blooming summer rain.

Every single combatant on the battlefield froze in place.

In the southern skies, the five legions of high-ranking angels lowered their holy lances, their breath catching in their throats as they stared upward at the entity their Creator had never dared to challenge. Seraph Gabriel clutched her holy robes, her golden eyes trembling with pure wonder, while Michael bowed his head in solemn, reverent silence.

In the coastal trenches, grizzled devil veterans of the Great War fell to their knees, their hands trembling against their weapons, paralyzed by a level of biological majesty that rendered their ancient bloodlines completely insignificant. The proud banners of House Bael and House Agares fluttered limply in the peaceful sea breeze, their bearers unable to lift their eyes from the sand.

Even the True Form of Sirzechs Lucifer, hovering as a storm of living Destruction, ceased its assault, its crimson anti-matter aura contracting in silent, instinctive deference.

Azazel, floating with his twelve black fallen wings, stared upward with an expression of pure, child-like scientific fascination. "The Emperor of Dreams," Azazel murmured to Baraqiel through their shared frequency. "The seal of Trihexa must have created vibrations so violent that they disturbed his swimming path through the Dimensional Gap. We are looking at the absolute ceiling of creation, Baraqiel. Nothing in Heaven or the Underworld has ever matched that presence."

Trihexa's six heads hissed, snapping their jaws toward the sky, but the sound was thin, ragged, and hollow compared to the quiet, realm-shaking reality of the Crimson Emperor. For the first time since its awakening, the Emperor Beast of 666 recognized that it was not the apex predator of the cosmos.

High upon his basalt spire, Riser Phenex wiped a streak of cooling ash from his brow, his amber eyes fixed upon the majestic beast descending through the clouds.

His heart, usually as calm as frozen obsidian, hammered against his ribs with fierce, exhilarating intensity. Inside his spiritual core, all six chambers of the Nirvana Crucible vibrated in wild, harmonious resonance, like tuning forks struck by a master musician.

Riser had studied the ancient lore in the libraries of Lilith; he had read the philosophical treaties written by ancient devil scholars regarding the entities that swam through the dimensional void. But reading words inscribed on parchment was nothing compared to standing beneath the shadow of the True Dragon.

Great Red was not an entity born of demonic mana, angelic grace, or divine decree. It was the living benchmark of dream-energy—the concept of boundless freedom given physical, indestructible form. It recognized no borders, bowed to no pantheon, and answered to no authority.

The dragon circled lazily above the boundary sea, its immense shadow gliding smoothly across the foaming waves.

A solitary golden eye, radiant as a miniature star and vast as an ocean basin, glanced downward at the battlefield. Within that ancient, unfathomable gaze, there was no anger at Trihexa's disturbance, nor was there pity for the mortal beings struggling along the shore.

It saw the world as a dreamer sees ripples upon the surface of a pond—transient, fragile, yet filled with endless potential.

Great Red's crimson wings angled slightly, preparing to settle the disturbance that had intruded upon its dimensional playground.
"""

# ==============================================================================
# CHAPTER 178
# ==============================================================================
ch178_title = "Great Red's Realm-Shaking Wings"
ch178_content = """
Great Red did not cast an incantation. It did not weave complex magical circles, nor did it gather energy into a focal point before striking.

The Dragon of Dragons simply descended.

A single, downward stroke of its vast crimson wings generated a sweeping atmospheric pressure wave of pure conceptual vitality. It was not a destructive shockwave made of fire or force; it was a wave of pure, sovereign life-essence that washed across sixty leagues of coastline like a gentle spring breeze that carried the weight of a falling continent.

The effect was instantaneous and absolute.

Across the northern beaches, the remaining swarms of void beast-spawn—tens of thousands of chitinous horrors that had been clawing at Isla and Xuelan's shield line—simply ceased to function. The moment the dream-infused vitality touched their corrupted flesh, their primordial void cores dissolved like sugar in boiling water. Their armored carapaces collapsed into harmless, grey dust, carried away on the tide before they could even utter a dying shriek.

"The swarm... it vanished in a single wingbeat?" Xuelan whispered, lowering her smoke-blackened gauntlets in total shock. "Zero resistance. Zero damage to the terrain. What manner of creature is this?"

"The living summit of the world," Isla answered softly, leaning against her basalt shield, her eyes wide with reverent awe.

Beside them, Burent lowered her repeating crossbows, staring in disbelief at the empty killing zone. Marion's wires went slack as the air cleared of all hostile presence, and Shuriya's chains slowly cooled to dark iron across her shoulders. The eight Pawns exchanged bewildered, silent looks, their minds struggling to comprehend an entity that could erase an entire army without shedding a drop of blood.

Trihexa, recognizing the existential threat posed by its eternal rival, reacted with desperate, frenzied violence.

The six remaining heads reared back and fired simultaneously. Six concentrated lances of dark matter, acidic corruption, and void lightning converged on Great Red's broad crimson chest. The combined firepower was enough to evaporate an inland sea and tear the crust of the earth down to the mantle.

The barrage struck Great Red head-on.

The resulting explosion produced a blinding flash of multi-colored light that illuminated the sky for hundreds of miles.

Yet when the smoke cleared, the Dragon of Dragons had not even shifted its flight path by an inch.

The dark lances had simply shattered upon impact against its crimson scales, dissolving into harmless sparks like summer raindrops breaking against the iron hull of a dreadnought. Not a single scale was cracked; not a single drop of divine blood was drawn. The attack that had terrified the Three Factions was treated by the Crimson Emperor as nothing more than an annoying speck of ocean foam.

Great Red banked gracefully over the water, its long serpentine tail trailing through the upper clouds.

With a movement that seemed almost casual, the True Dragon swiveled its hips in mid-air, bringing its broad, crested tail around in a sweeping, horizontal arc.

The tail strike traveled faster than the speed of thought.

It struck Trihexa's central torso with the force of an asteroid impact. The sound of the collision cracked the sound barrier across the entire continent. Trihexa's basalt scales, which had endured centuries of containment and hours of high-tier bombardment, shattered into millions of jagged fragments.

The beast shrieked in genuine agony as the impact caved in its ribs, hurling its seven-hundred-foot bulk backward through the water for three leagues before it crashed into the deep oceanic trench with a titanic splash that exposed the ocean floor.

High above the waves, Great Red hovered motionless, its solitary golden eye staring down at the struggling beast with cold, indifferent superiority.

It did not pursue. To Great Red, Trihexa was not an apocalyptic terror to be feared; it was merely an ill-mannered guest that had made too much noise in its house.

From his vantage point on the basalt crag, Riser Phenex watched the display of godlike ease with a fierce, burning hunger in his soul.

There was no terror in Riser's heart, no despair at the unfathomable gap in power between himself and the True Dragon. Instead, every fiber of his being felt electrified. For the first time in his two lives, he had seen the absolute ceiling of what strength meant in this universe.

"So that is what lies at the summit," Riser murmured to himself, his bare chest glowing with the golden light of the Nirvana Crucible. "Not titles. Not political seats in a council. Absolute, unshakeable sovereignty that bends the cosmos by simply existing."

Riser tightened his fists, feeling the newly refined apocalypse ash thrumming inside his spiritual core.

The dragon had cracked the beast's armor and pinned it in the trench. The opening had been created. Now, it was time to finish the work.
"""

# ==============================================================================
# CHAPTER 179
# ==============================================================================
ch179_title = "The Living Benchmark of Dreams"
ch179_content = """
For a long, breathtaking moment, the war zone hung in suspended animation.

The storm had broken. The clouds had parted, revealing a brilliant azure sky washed in the warm, golden hues of the late afternoon sun. Below, the northern boundary sea was unusually still, its surface rippling with gentle, silver waves that lapped peacefully against the battered basalt cliffs.

And hovering between the ocean and the sun was the living benchmark of existence.

Great Red remained suspended at ten thousand feet, its crimson scales absorbing the sunlight and radiating a soft, majestic halo of dream-energy. It seemed entirely unconcerned by the thousands of warriors watching it from below, drifting through the air with the effortless grace of a great whale swimming through a warm tropical reef.

A few miles to the west, Vali Lucifer hovered on his gleaming white dragon wings, his Divine Dividing armor flickering with unstable mana. From the jewel on his chest, the voice of the Vanishing Dragon, Albion, echoed with solemn, hushed reverence.

"The Emperor of Dreams," Albion whispered into Vali's mind. "The one who swims through the dimensional void without anchor, without origin, and without end. Even in the ancient days when Ddraig and I clashed across the mortal realm, we never dared to cross into the territory where Great Red slumbered."

Vali's hands trembled against his armor, his fierce, battle-hungry grin replaced by a look of sheer, humble wonder. "Is that what true supremacy looks like, Albion? It feels like... like trying to fight the sky itself."

"You cannot fight the sky, Vali," Albion replied softly. "You can only hope to fly beneath it."

Yet upon the blackened basalt spire at the center of the bay, Riser Phenex looked upon the True Dragon with a very different fire burning in his amber eyes.

Riser did not look upon Great Red with the helpless reverence of a mortal kneeling before a distant deity, nor did he look upon it with the reckless arrogance of a fool who believed he could conquer it tomorrow.

He looked upon it as an artisan looks upon a masterwork, or as an apprentice blacksmith looks upon the legendary blade forged by the founder of his craft.

Great Red was the proof that the summit had no limits.

In his previous life, Riser had lived in a world bound by mundane physics, corporate hierarchies, and mortal decay. When he had awakened in the body of the third son of House Phenex, he had been handed a noble title, passive regeneration, and a scripted role as an arrogant stepping stone for a teenage protagonist.

He had rejected that role with every beat of his heart.

He had trained until his bones cracked; he had built an alchemical crucible within his soul from raw stone; he had studied economics, logistics, and tactics; and he had elevated fifteen neglected women into an elite peerage capable of holding an apocalyptic breach. He had done all of this because he refused to be an ornament in someone else's story.

And now, looking up at the crimson titan hovering above the sea, Riser felt the ultimate validation of his path.

The universe did not belong to the gods, nor did it belong to the demons who claimed divine lineage. The universe belonged to those who possessed the discipline to forge their spirit into an unyielding anchor of sovereign will.

Inside his chest, the six chambers of the Nirvana Crucible rotated with a smooth, rhythmic hum that was entirely in tune with the ambient dream-energy radiating from the dragon above. The refined apocalypse ash he had swallowed earlier was settling into Slot 4, providing a foundation of high-density mass that made his aura feel as heavy as a mountain.

"A benchmark," Riser said, his baritone cutting through the quiet sea breeze. "A target upon the horizon."

Yubelluna landed softly beside him upon the basalt crag, her crystal staff lowered, her gaze turning from the dragon to her King. She looked at Riser's broad, scarred back, at the steady rise and fall of his chest, and at the fearless smile playing upon his lips.

"You look at it not with fear, Lord Riser," Yubelluna observed quietly, her violet eyes soft with adoration.

"Fear is a luxury for those who have nowhere left to climb, Yubelluna," Riser replied, turning his head slightly to offer her a calm, confident nod. "Great Red has shown us where the ceiling lies. Our duty is simply to keep building the staircase."

Karlamine and Siris stepped onto the crag behind them, their weapons lowered, their expressions mirrored with absolute faith. "The beast is struggling in the trench, my King," Karlamine reported crisply. "Its ribs are shattered, but its core conduits are attempting to knit together. If we do not pin it now, it will slip into the deep water."

"Then we strike," Riser said, his golden wings snapping open with a brilliant flare of solar light. "The dragon gave us the opening. Let us finish the beast before the sun sets."
"""

# ==============================================================================
# CHAPTER 180
# ==============================================================================
ch180_title = "Standing Beside the Dragon God"
ch180_content = """
The muddy floor of the northern oceanic trench exploded upward in a violent geyser of black silt and boiling brine as Trihexa fought its way back to the surface.

Though its ribs were crushed and its basalt armor was shattered from Great Red's tail strike, the Emperor Beast of 666 possessed near-infinite biological stamina. The dark matter lining its spine hissed as it knit together broken tissue, its six remaining heads thrashing wildly as they dragged its immense bulk out of the deep trench. It was wounded, battered, and disoriented, but its mindless drive to consume reality remained entirely intact.

As the beast broke the surface, its six jaws opened to unleash a chaotic, uncoordinated barrage of void lances toward the heavens.

Great Red, hovering at ten thousand feet, merely tilted its immense head, its golden eye narrowing with faint annoyance at the persistent noise. The dragon drew back its great right wing, preparing to deliver a second strike that would likely shatter the entire bay.

Riser Phenex did not wait.

"Karlamine! Siris! Yubelluna! Hold the secondary perimeter!" Riser commanded through the telepathic link. "Sirzechs, Michael, Azazel! Prime the sealing array at the trench coordinates! I am driving it into the circle now!"

With a deafening sonic boom that shattered the basalt crag beneath his boots, Riser launched himself into the sky.

His golden Phenex wings blazed fifty feet wide, wrapped in an intense, white-gold solar halo that left a shimmering trail of starlight in his wake. His flight speed accelerated beyond Mach 5, cutting diagonally across the bay in a rising vector that brought him directly alongside Great Red's right wingtip.

For three unforgettable seconds, the mortal world witnessed a spectacle that would be inscribed into the historical annals of every pantheon for eternity.

A young devil noble—bare-chested, scarred, and radiating the brilliant golden light of an awakened sun—flew in perfect parallel formation beside the True Dragon.

Beside Great Red's vast crimson bulk, Riser appeared like a single glowing firefly dancing beside a mountain of red jade. Yet the density of his aura, anchored by the Reality-Anchor Flame and superheated by the Crown of the Sol Phoenix, held its own sovereign integrity. He did not get sucked into the dragon's gravitational slipstream; he did not flinch before the oppressive aura of dream-vitality.

Along the coastal cliffs, devil lords and angelic commanders gasped in utter disbelief. Sona Sitri adjusted her glasses, her knuckles whitening against the edge of the scrying desk as she stared at the screen. "He is flying in formation with the Dragon of Dragons," Sona breathed, her voice trembling with profound reverence. "No devil in recorded history has ever shared the sky with Great Red."

Great Red's solitary golden eye slid sideways, briefly tracking the tiny golden figure flying beside its wingtip.

There was a subtle, almost imperceptible tilt of the dragon's snout—an acknowledgment of an ant that possessed the audacity to soar in the same airspace as the king of existence. The dragon subtly checked its downward stroke, allowing the golden spark to lead the descent.

"Thank you for the escort, Emperor," Riser whispered into the rushing wind.

Drawing upon every ounce of refined energy stored within the Nirvana Crucible, Riser banked sharply downward, entering a vertical dive toward Trihexa's exposed chest wound.

The energy he had siphoned from the beast's apocalypse beam was churning inside Slot 4, while the solar plasma of Slot 6 burned at stellar temperatures. He drew both energies inward, channeling them through the central conduit of his spiritual core, compressing them into his right arm until his forearm glowed with the blinding, pure white radiance of a supernova.

Trihexa saw him falling.

Its center heads lunged upward, their jaws snapping shut to intercept the falling comet, but Riser's flight trajectory was absolute. Guided by Ember-Sight, he slipped through the snapping teeth with millimeters to spare, diving straight into the shattered crater where Great Red had broken the creature's ribs.

Riser planted both feet directly upon the raw, exposed muscle of the beast's sternum, driving his right fist downward into the very center of its spiritual core.

"War-Ember Domain!" Riser's voice tore through the beast's chest like thunder. "Solar Execution!"
"""

# ==============================================================================
# CHAPTER 181
# ==============================================================================
ch181_title = "Crucible Ascendance at Full Tilt"
ch181_content = """
The detonation inside Trihexa's chest produced no ordinary explosion.

It was an alchemical catastrophe executed with surgical, mathematical precision.

When Riser's fist struck the beast's exposed core, all six chambers of the Nirvana Crucible unlocked their output limiters simultaneously, spinning in a closed-loop cycle of infinite rotation.

Slot 1 unleashed the full regenerative vitality of the Ancestral Phenex Flame, anchoring Riser's physical body against the apocalyptic recoil. Slot 2 created a micro-vacuum that prevented the beast's internal heat from escaping outward. Slot 3 locked onto the precise branching pathways of the creature's primary mana conduits. Slot 4 released the compressed, high-density apocalypse ash, using the beast's own purified power as an armor-piercing inertial wedge. Slot 5 locked the local spatial coordinates of the beast's heart, denying its ability to phase into dimensional pockets. And Slot 6—the Crown of the Sol Phoenix—discharged its concentrated spear of stellar plasma directly into the creature's spinal column.

White-gold solar fire, blazing at temperatures exceeding ten million degrees, tore through the beast's internal meridians from the inside out.

The effect was horrifyingly magnificent.

Through the translucent, cracked basalt scales of the creature's torso, lines of brilliant golden light branched outward like veins of molten gold spreading through dark stone. The corrupt, necrotic blood that sustained 666 was vaporized instantly into harmless, drifting grey steam.

Trihexa's six heads threw their necks backward, their jaws opening in a unified, silent shriek of absolute, agonizing defeat.

The creature could regenerate from severed limbs; it could survive decapitation; it could endure external bombardment for centuries. But it could not survive its own mana network being turned into an alchemical furnace. The solar fire cauterized its primary core conduits, burning away the primordial corruption that allowed it to draw upon the infinite energy of the void.

The sheer downward blunt thrust of the detonation drove Trihexa's seven-hundred-foot bulk downward like a falling anvil.

The ocean water parted entirely, leaving a dry, smoking crater on the seafloor two miles deep as the beast was slammed directly into the center of the ancient basalt trench. Its six heads collapsed limp against the mud, their milky-white eyes flickering and dimming like dying candles.

Riser stood atop the smoking crater of the beast's chest, his right fist still buried deep within its sternum, his golden wings spread wide to maintain downward pressure. The muscles of his back and shoulders were corded with immense strain, his skin bathed in a cascade of sweat and glowing embers, but his stance remained as unyielding as a mountain.

"Sirzechs! Michael! Azazel!" Riser roared across the Three Factions telepathic network, his baritone booming across the empty seabed. "The core is paralyzed! The beast is grounded in the trench! Activate the grand seal now!"

From the high-altitude perimeter, the leaders of the Three Factions responded with the disciplined speed of veteran sovereigns.

"Angelic host, release the divine pillars!" Michael's voice commanded from the heavens, his twelve golden wings illuminating the clouds.

"Grigori specialists, lock the ley lines!" Azazel barked through his communication crystal, his black fallen wings cutting through the mist.

"Devil vanguard, channel the royal authority!" Sirzechs shouted, his True Form of living Destruction descending toward the rim of the seafloor crater.

Along the coastal redoubts, Yubelluna raised her crystal staff, channeling the secondary mana conduits of House Phenex to stabilize the perimeter of the trench. "Hold the foundation lines!" Yubelluna ordered the peerage. "Our King has pinned the beast! Do not let a single drop of corruption escape into the outer currents!"

Isla and Xuelan slammed their fists against their shields, channeling their earth-aspected mana into the seafloor bedrock to prevent the trench walls from collapsing prematurely. Karlamine and Siris circled the rim of the crater, their blades alight with orange fire, standing guard against any residual void-parasites that attempted to crawl from the beast's hide.

The time for hesitation had passed. The beast was pinned, the core was burned, and the ancient prison was ready to receive its prisoner once more.
"""

# ==============================================================================
# CHAPTER 182
# ==============================================================================
ch182_title = "A Pressure That Rivals the Apex"
ch182_content = """
From the seabed surrounding the deep oceanic trench, a circle of ancient alchemical arrays three miles wide ignited with blinding, multi-colored brilliance.

This was the Grand Tri-Faction Sealing Array—a masterwork of defensive architecture conceived by the biblical God in antiquity, refined by Ajuka Beelzebub's divine calculation engine, and powered by the combined authorities of Heaven, Grigori, and the Underworld.

Seven towering pillars of pure golden light erupted from the seabed, rising thousands of feet into the sky to pierce the clouds. Each pillar was etched with thousands of interlocking holy script lines, humming with the sanctified authority of the Seraphim. Intertwined with the golden pillars were thick, coiling chains of deep crimson anti-matter, channeled directly from Sirzechs's Power of Destruction, designed to dissolve any dimensional rifts the beast might attempt to tear open.

From above, Azazel and his Grigori cadres unleashed hundreds of specialized light-anchors—heavy spears of concentrated violet lightning that drove through the beast's limbs, pinning its six pillar-like legs deep into the continental bedrock.

Trihexa felt the ancient chains tightening around its soul and thrashed with desperate, frantic terror.

Its remaining heads snapped at the golden pillars, their broken fangs grinding against the holy script, but the sealing array was absolute. More importantly, standing at the center of the beast's sternum, Riser Phenex maintained the continuous output of his Reality-Anchor Flame.

Every time the beast attempted to shift its mass into the dimensional gap to slip beneath the chains, Riser's silver-amber fire flared, anchoring its physical coordinates to the mortal plane.

"You sleep here, 666," Riser whispered down into the smoking crater of the creature's chest. "Not because the gods fear you, but because the world has no use for mindless decay."

High above the bay, Great Red hovered in silent, majestic surveillance.

The True Dragon released a single, deep vibrational pulse from its throat—a low, resonant hum of dream-energy that pressed down upon the battlefield like an invisible ceiling. That subtle, effortless pressure stripped Trihexa of its remaining conceptual resistance, breaking its will to struggle against the binding chains.

"Close the gate!" Sirzechs commanded, slamming his hands together as the living Destruction around him flared in a blinding sphere.

"By the authority of the Almighty, seal the abyss!" Michael chanted, raising his glowing blade toward the heavens.

Serafall Leviathan and Falbium Asmodeus, operating the remote reinforcement nodes from the civil defense headquarters, poured their sovereign reserves into the foundation anchors, ensuring that the dimensional locks would not drift over the coming centuries.

The seven golden pillars began to rotate in a tightening spiral, pulling the coiling chains inward.

Slowly, inexorably, the seven-hundred-foot bulk of the Emperor Beast of the Apocalypse was dragged downward into the seafloor trench. The bedrock beneath it opened into a swirling dimensional stasis vortex—a deep, iridescent void designed to hold the creature outside the flow of linear time.

Trihexa's six heads were pulled under one by one.

The dark horns of petrified matter sank into the swirling light; the jagged basalt scales were enveloped by the holy script; and finally, with a muted, subterranean rumble that echoed like a distant sigh across the sea, the dimensional vortex snapped shut.

A monolithic, circular seal of solid runic granite, two miles across and etched with the interlocking crests of the Three Factions and House Phenex, crystallized over the trench.

The waters of the northern boundary sea rushed back into the void, crashing over the granite seal in a titanic wave that leveled out into calm, tranquil blue water.

The Emperor Beast of 666 was sealed once more.

High in the clearing sky, Riser Phenex floated upward on his golden wings, watching the calm ocean lap peacefully against the shore. The war for the survival of the world was over.
"""

# ==============================================================================
# CHAPTER 183
# ==============================================================================
ch183_title = "The Great Red's Golden Eye"
ch183_content = """
With the sealing of the apocalypse beast, an eerie, profound silence settled over the northern boundary sea.

The howling gales had vanished. The bruised purple thunderheads that had choked the sky for days were completely gone, swept away into the ether, leaving behind an expansive dome of crystalline blue sky. The afternoon sun, bright and warm, cast shimmering ribbons of gold across the gently undulating surface of the water, illuminating the floating crags of cooling basalt where the vanguard rested.

Above that peaceful expanse hovered the True Dragon.

Great Red remained suspended at three thousand feet, its towering crimson body gleaming like polished rubies in the clean sunlight. Its great wings moved with slow, rhythmic strokes that created gentle sea breezes, carrying the fresh scent of salt and summer warmth across the battered coastline.

Slowly, deliberately, the immense crimson head of the Dragon of Dragons turned.

Its single, star-like golden eye—an orb larger than the grand palace of Lilith, radiant with the primordial essence of dreams—locked directly onto the solitary figure standing upon a cooling spire of obsidian.

Riser Phenex stood tall, his bare chest glistening with cooling sea spray and faint traces of golden ash.

He did not avert his gaze. He did not drop to his knees in supplication, nor did he puff out his chest in childish bravado. He simply met the ancient gaze of the apex predator of the cosmos with calm, unwavering clarity.

Two sovereigns of fire and dream looked upon each other across the quiet bay.

Within that single, boundless golden eye, Riser saw the reflection of a billion stars, the slow birth and death of ancient galaxies, and the boundless, untamed void of the dimensional gap. Great Red had seen pantheons rise from the dirt, build towering temples of gold, and crumble back into dust. It had seen gods wage wars of vanity, and it had seen primordial dragons tear reality to shreds over trivial territorial disputes.

To Great Red, most living beings were no more significant than fallen leaves drifting along a forest stream.

Yet as its gaze lingered upon the young Phoenix King, something subtle shifted within that ancient eye.

It saw the six-chambered crucible spinning inside Riser's soul; it saw the dense, refined apocalypse ash settled within the fourth slot; and it saw the pure, unblemished spark of solar sovereignty that refused to bow before the weight of existence.

Riser did not draw power from an ancient weapon forged by another, nor was he carried by the inherited destiny of a heroic bloodline. He was an architect who had forged his own strength, stroke by stroke, in the furnace of discipline.

Great Red opened its great maw slightly, releasing a low, resonant rumble that vibrated through the water and the earth.

It was not a roar of challenge. It was a deep, guttural purr of genuine, ancient acknowledgment.

The sound resonated in Riser's chest like the tolling of a temple bell, filling his meridians with a warm, exhilarating pulse of dream-vitality. For a fraction of a second, a spark of crimson dream-mana passed between the dragon's eye and Riser's heart, leaving a permanent, golden-crimson mark upon the outer rim of his spiritual vessel. It was not a contract, nor was it a master-servant bond; it was the quiet nod shared between two wanderers who recognized each other's strength upon an endless road.

Great Red had given its verdict.

The Phoenix King was worthy of walking the earth beneath its sky.

With a slow, magnificent sweep of its vast wings, the Dragon of Dragons banked upward, climbing toward the upper stratosphere in a spiraling ascent that left a trail of crimson starlight across the heavens.

At twenty thousand feet, Great Red reached out with a single claw, slicing open a clean, circular rift into the dimensional gap. The dragon slipped through the opening with effortless, fluid grace, disappearing back into the boundless realm of dreams from whence it had come.

The spatial rift sealed smoothly behind it, leaving only a lingering rainbow of prismatic light fading into the afternoon sun.

Riser exhaled a long, heavy breath, watching the empty sky with a quiet, satisfied smile.

The benchmark had been witnessed. The path ahead was clear.
"""

# ==============================================================================
# CHAPTER 184
# ==============================================================================
ch184_title = "Acknowledgment Without Defeat"
ch184_content = """
Riser exhaled a long plume of golden vapor from his lips, lowering his fists to his sides.

The physical strain of the battle was finally making itself known. His muscles ached with deep, dull fatigue, his skin was coated in a fine layer of grey alchemical soot, and his active mana reserves had dipped below twenty percent for the first time since his rebirth in this world.

Yet beneath that exhaustion, his core was stronger than it had ever been.

Inside his chest, the Nirvana Crucible was spinning with quiet, majestic perfection. The foreign conceptual energies of both Trihexa's apocalypse ash and Great Red's dream-vitality had been safely integrated into his spiritual architecture, raising his baseline soul density to an unprecedented level. He had stood on the same battlefield as the two greatest terrors in existence, fought in the vanguard, and emerged completely whole.

Behind him, along the coastal cliffs, dozens of high-tier transport circles flared into existence.

Beams of golden angelic light, crimson devil mana, and violet fallen illumination painted the flagstones as the high leadership of the Three Factions materialized upon the beachhead.

Seraph Michael, his silver armor dented but shining, landed with Gabriel and Uriel at his flanks. Governor General Azazel touched down beside Baraqiel, folding his twelve black wings with a tired, relieved sigh. Sirzechs Lucifer, having reformed into his humanoid body, walked forward alongside Serafall Leviathan, Falbium Asmodeus, and Ajuka Beelzebub.

Behind the sovereign leaders stood hundreds of devil lords, council elders, and noble heirs who had watched the battle through the scrying mirrors in Lilith.

They looked at the calm, peaceful ocean; they looked at the monolithic runic seal covering the seafloor trench; and then, their eyes turned toward the solitary, bare-chested young man standing upon the basalt spire.

An absolute, breathless silence gripped the gathered thousands.

These were the noble lords who had sneered at House Phenex as a secondary clan of arrogant hedonists; these were the politicians who had whispered that Riser was merely a lucky brawler who would soon meet his match.

Now, those same lords looked upon Riser with genuine, terrified reverence.

He had absorbed an apocalypse beam with his bare hands. He had flown beside Great Red without flinching. He had driven his fist through the core of 666 and pinned the beast into the seafloor. In the span of a single afternoon, Riser Phenex had shattered every preconceived limit of what a devil could achieve.

A light rustle of footsteps broke the silence as Karlamine and Siris walked onto the basalt crag, their armor battered, their cloaks stained with black blood, but their heads held high with unshakeable pride.

Karlamine stepped forward, unfastening her crimson cloak, and gently draped it over Riser's shoulders, shielding his bare chest from the cooling sea breeze.

"The perimeter is entirely secure, my King," Karlamine reported, her grey eyes glistening with unshed tears of profound pride. "All fifteen retainers stand accounted for. Zero casualties among House Phenex."

Siris slammed her fist against her breastplate in a crisp salute. "The Bael and Sitri evacuation corridors are safe. The civilian casualties across the northern territory were held below five percent. We held the line."

Yubelluna, Ravel, Isla, Xuelan, and the eight Pawns arrived moments later, assembling in a sharp, disciplined double rank behind Riser. Every woman stood tall, their weapons held at parade rest, their gazes fixed upon their sovereign with absolute, unbroken devotion.

Sirzechs Lucifer stepped forward onto the basalt crag, stopping three paces before Riser.

The Crimson Satan looked at the young noble, then at the disciplined peerage standing behind him. For a long moment, neither man spoke.

Then, slowly, deliberately, the Chief Satan of the Underworld bowed his head.

"On behalf of the Four Satans, the Devil Council, and the entire devil race," Sirzechs said, his baritone carrying across the silent bay for every soldier and noble to hear, "I offer my deepest gratitude to House Phenex. Today, you were not merely our vanguard, Lord Riser. You were the shield that saved our civilization from extinction."

Beside Sirzechs, Seraph Michael placed his hand over his heart, bowing in formal angelic respect. "Heaven acknowledges the sovereign valor of the Phoenix King. A debt has been forged today that eternity will not forget."

Azazel grinned, rubbing the back of his neck with a dry chuckle. "Well said, boys. I told you this kid was built different. From now on, anyone who calls House Phenex a secondary clan needs their eyes checked."

In the front row of the gathered onlookers, Sona Sitri looked at Riser with an adoring, triumphant smile, while Rias Gremory stepped forward with Akeno, both women bowing their heads in heartfelt admiration. Issei Hyoudou stood beside Kiba and Xenovia, his fists clenched tight, his face glowing with pure awe for the man who had shown them what true kingly strength meant.

Riser pulled the crimson cloak tighter around his shoulders, his amber eyes sweeping over the gathered leaders with calm, measured grace.

"House Phenex does not fight for debts or applause, Sirzechs," Riser answered, his voice clear and resonant in the quiet afternoon air. "We fight because this realm is our home. The beast is sealed, but the world is broken. The real work of rebuilding begins tomorrow."

The young King turned his back on the ocean and began his walk toward the transport circles, his peerage marching in step behind him.

Arc 8 was nearing its conclusion, and the age of the Phoenix King was now undisputed.
"""

print("Checking and verifying Batch 18 (Chapters 175-184)...")
chapters = [
    (175, ch175_title, ch175_content),
    (176, ch176_title, ch176_content),
    (177, ch177_title, ch177_content),
    (178, ch178_title, ch178_content),
    (179, ch179_title, ch179_content),
    (180, ch180_title, ch180_content),
    (181, ch181_title, ch181_content),
    (182, ch182_title, ch182_content),
    (183, ch183_title, ch183_content),
    (184, ch184_title, ch184_content),
]

for num, title, text in chapters:
    full_text, words = verify_chapter(num, title, text)
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

print("\nBatch 18 verified and saved successfully!")
