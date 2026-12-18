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
    for b in BANNED_WORDS:
        m = re.findall(r"\b" + re.escape(b) + r"\b", full_text, re.IGNORECASE)
        if m:
            raise ValueError(f"Banned word '{b}' detected in Chapter {num}!")
    words = len(full_text.split())
    if words < 1000:
        raise ValueError(f"Chapter {num} is under 1,000 words ({words} words)!")
    return full_text, words

# ==============================================================================
# CHAPTER 165
# ==============================================================================
ch165_title = "The Seal on the Apocalypse Quivers"
ch165_content = """
Late that night, high in the upper atmosphere of the Underworld, a deep tremor rattled the foundations of reality. It was not the abrupt jolt of an earthquake or the violent shockwave of an exploding spell, but a low, subterranean resonance that made the teeth ache and set ancient protective runes flickering across the stone bastions of Lilith.

Far beyond the borders of the devil realm, deep within the dimensional crevasse that separated existence from primordial void, the seal placed upon the Apocalypse Beast—Trihexa, the Beast of 666—was beginning to shudder.

Centuries of careful containment, woven together by the biblical God during the dawn of recorded history, were bowing under the pressure of clandestine alchemical corruption. Rizevim Livan Lucifer had spent months channeling stolen holy energy, dragon cores, and forbidden soul-craft into the dimensional locks, patiently prying at the ancient seals like a thief testing the tumbler pins of a vault. The result was now vibrating through the three realms.

In the Sixth Heaven, the silver bells of the Seraphim cathedral tolled without human or angelic hands touching their ropes. In the floating city of Grigori, Governor General Azazel stared at three different monitoring arrays whose needle dials were pinned entirely into the red spectrum. In the royal palace of Lilith, the four reigning Satans received emergency telemetry reports from border fortresses that spoke of localized gravity shears and spatial distortions across the northern boundary sea.

On the highest observation terrace of the Phenex estate, Riser stood with his hands resting calmly against the cold granite balustrade. The night wind whipped his dark crimson coat around his boots, but his body remained completely motionless. His amber eyes, augmented by the third slot of his Nirvana Crucible, pierced the cloud layers with crystalline clarity.

Through the veil of mist and dimensional turbulence, Riser's Ember-Sight detected the subtle, terrible warping of space. Thousands of miles away, along the edge of the dimensional horizon, seven dark, towering silhouettes were beginning to cast their shadow across the stars.

"The seismic readings from the outer perimeter stations arrived three minutes ago, brother," Ravel said quietly, stepping onto the terrace with a leather-bound folio tucked against her ribs. Her blue eyes were shadowed by exhaustion, but her posture was straight and disciplined. "The boundary sea is experiencing sudden temperature drops of twenty degrees per hour, and wild wyverns in the northern territories are flying southward in blind panic. It is not natural weather."

"Rizevim has breached the primary warding ring," Riser replied, his baritone steady and low, cutting through the rustle of the wind. "The lock has not broken entirely, but the pins are slipping. The beast is beginning to wake."

Yubelluna emerged from the archway behind them, her dark violet hair bound in a tight operational braid, her crystal staff resting against her shoulder. "Lady Sona Sitri has opened a high-priority communications channel from the Sitri estate. She reports that their border garrisons along the western cliffs have detected minor spatial fractures. Rogue familiars are abandoning their masters in terror."

"Tell Sona to withdraw her scouts five leagues inward," Riser instructed without turning. "If the perimeter fractures widen, any soldier caught within the gravitational shear will be torn apart before they can activate a transport circle. Let the empty rocks absorb the first tremors."

"Understood, my King," Yubelluna answered, bowing her head and stepping back to transmit the command through the communication crystal at her wrist.

Ravel opened her folio, turning a page covered in dense tactical notations. "Our logistical stockpiles are fully prepared. The subterranean granaries in the southern caldera have been sealed with thermal preservation wards, enough to sustain our domestic population for eighteen months under siege conditions. Isla and Xuelan have completed the reinforcement of the lower fortress gates with runic basalt plates, and Burent has overseen the manufacture of forty thousand cold-iron bolts tipped with alchemical fire."

Riser turned his gaze toward his sister, his expression softening with subtle warmth. "You have managed the household retainers flawlessly, Ravel. When the storm hits, panic kills more devils than enemy blades. Because our people see our walls reinforced and our granaries stocked, they will stand their ground."

"They will stand because you lead them, Riser," Ravel said softly, closing her ledger. "A month ago, the High Council treated the threat of the Old Satan Faction as a nuisance to be brushed aside. Today, every Great House in the underworld is looking toward our fortress to see how House Phenex responds."

"Then we will show them what a sovereign house looks like," Riser said, turning back toward the dark horizon.

He raised his right palm, allowing a small, concentrated spark of golden solar flame to dance between his knuckles. The heat of the ember was quiet, dense, and pure, radiating an aura that gently dispelled the unnatural chill carried by the night wind.

The Rating Game tournament, the political clashes in Lilith, the arrogant challenges of young heirs—all of it had been merely an overture, a training ground designed to temper his spirit and hone his peerage into an unbreakable instrument. The true war, the conflict that would determine whether their civilization survived or burned to cinders, was finally arriving at their doorstep.

Riser tightened his fingers, extinguishing the golden spark with a soft hiss of displaced air.

"Alert Karlamine and Siris," Riser commanded calmly. "Have the peerage assemble in the armory before sunrise. When the dimensional seal shatters, House Phenex will not be waiting behind stone walls like frightened sheep. We will greet the apocalypse in the open field."
"""

# ==============================================================================
# CHAPTER 166
# ==============================================================================
ch166_title = "Six Slots Burning as One"
ch166_content = """
In the deepest subterranean chamber of the Phenex citadel, beneath three hundred feet of volcanic basalt, silence reigned absolute. There were no torches here, no banners of silk, and no voices of retainers. The only light came from the glowing obsidian hearth at the center of the sanctum, where magma flowed through carved alchemical channels to form a natural containment circle.

At the center of that circle sat Riser Phenex, cross-legged upon a raised stone dais, his eyes closed in profound spiritual stillness.

For three days following the initial tremors of the apocalyptic seal, Riser had removed himself from the daily affairs of the estate, leaving logistical commands in the capable hands of Ravel and tactical deployments to Yubelluna and Karlamine. Here in the dark heart of the earth, he had embarked upon the final, crucial refinement of his spiritual vessel.

Inside his spiritual core, suspended within the sea of his demonic consciousness, the Nirvana Crucible was spinning with radiant, majestic perfection.

It was no longer the fragile, unrefined stone bowl he had inherited when he first awoke in this world. Through months of relentless discipline, brutal combat, and calculated absorption, the vessel had evolved into a five-chambered engine of transcendent alchemical power, and now, under the immense pressure of his will, a sixth chamber had crystallized into existence.

Riser focused his awareness, guiding his demonic mana through each of the six slots in meticulous sequence, testing the harmony of their sovereign concepts.

Slot 1 burned with the Ancestral Phenex Flame—the core inheritance of his bloodline. Gone was the bloated, lazy magic of an arrogant noble who relied on passive regeneration to endure punishment. In its place was a fierce, concentrated golden fire that burned with absolute vitality, purging impurities from his marrow and constantly renewing his cellular structure at speeds that defied conventional devil biology.

Slot 2 rotated as the Heat-Absorption Core—the void-like thermal vortex forged through endless battles against higher flame wielders. This chamber allowed him to consume incoming heat, blasts, and hostile magical energies, drinking down the flames of enemies and converting destructive power into refined fuel for his own reserves. Against lesser foes, it made their fire useless; against apocalyptic beasts, it provided an impenetrable thermal shield.

Slot 3 pulsed with Ember-Sight—the omnidirectional sensory lattice that perceived the world not through fragile physical eyes, but through thermal radiation, mana currents, and dimensional stress lines. Within a three-mile radius, not a single movement, spell activation, or shadow-stepping assassin could escape his awareness.

Slot 4 thrummed with the Ash Extraction Core and Runic Solar Matrix—the chamber that processed high-density ash and channeled the primal power of the Norse runes he had integrated into his flesh. The rune Uruz granted raw, unrelenting physical resilience, while Sowilo magnified his fire into the searing spectrum of true solar radiance.

Slot 5 resonated with the Reality-Anchor Flame—the chamber forged from the absorbed silver flame of Luciferian bloodline essence. It was this slot that gave his fire physical weight and conceptual density, anchoring the fabric of local space against reality-warping attacks, spatial shears, and spatial distortion. In a world where high-tier entities shattered dimensions with a flick of their wrists, the Reality-Anchor Flame ensured that Riser stood upon unshakeable ground.

And now, shining at the absolute pinnacle of the crucible, was Slot 6: the Crown of the Sol Phoenix.

This newly birthed chamber was the ultimate synthesis of his entire martial journey. It was not merely fire; it was the concept of divine solar piercing—an ultra-condensed spear of stellar plasma capable of bypassing physical density and conceptual armor alike. Where normal demonic magic washed over an opponent like a wave, the Crown of the Sol Phoenix drove through defenses with the focused precision of a dying star's coronal lance.

Riser drew a deep, measured breath, drawing the disparate energies of the six slots inward toward the central hub of the crucible.

The six slots began to revolve in unison, their distinct colors—gold, crimson, obsidian, silver, and brilliant solar white—blending into a unified spiral of sovereign authority. There was no friction between the chambers, no erratic spikes in pressure, and no waste of ambient mana. Zero bloat. Absolute efficiency.

His spiritual aura, once measured within the upper ranks of the High-Class devils, expanded steadily, crossing the boundary that separated standard aristocracy from the legendary realm of Satan-class power.

The stone walls of the sanctum trembled softly as the ambient air pressure dropped. The magma flowing through the floor channels reversed its direction, drawn toward the dais by the gravitational pull of his condensed soul.

Riser opened his eyes.

Twin rings of brilliant amber fire ignited within his irises, shedding a soft, penetrating light that illuminated every crevice of the stone chamber. He uncrossed his legs and stood, the golden embroidery of his trousers rustling faintly in the silent room.

At the entrance of the sanctum, the heavy bronze doors slid open with a muted scrape. Karlamine and Siris stood at attention on the threshold, their right fists pressed firmly against their armor in formal salute.

"The time has come, Lord Riser," Karlamine reported, her grey eyes reflecting the golden light of his gaze. "A distress beacon has just sounded from the Three Factions command outpost. The outer seal has completely ruptured above the northern boundary sea. Lord Sirzechs and Governor Azazel have called for immediate vanguard deployment."

Siris stepped forward, presenting Riser's ceremonial coat and his gold-inlaid leather sword belt. "The peerage is assembled in the courtyard, my King. All fifteen pieces stand in full battle harness, awaiting your command."

Riser accepted his coat, sliding his arms through the silk-lined sleeves with calm, fluid grace. He fastened the silver buckles across his chest, feeling the steady, rhythmic pulse of the six slots spinning inside his heart.

"Arc 7 is finished," Riser whispered, looking toward the open doorway that led up to the daylight. "The political squabbles of the Underworld are behind us. Now, we forge our legacy in the fires of the apocalypse."

With steady, measured strides, the Phoenix King walked past his Knights and ascended toward the war that awaited him above.
"""

# ==============================================================================
# CHAPTER 167
# ==============================================================================
ch167_title = "The Awakening of 666"
ch167_content = """
The sky above the northern boundary sea did not merely darken; it tore open like rotten parchment under the claws of an ancient predator.

A sound that was neither thunder nor explosion reverberated through the marrow of every living being in the three realms—a sickening, grinding screech of shattered dimensional crystal that traveled along the ley lines of the earth, shaking the foundations of Heaven, Grigori, and the Underworld simultaneously.

The ancient seals crafted by the Biblical God in the primordial age of the world had finally collapsed.

Weakened by months of calculated alchemical corrosion, poisoned by the stolen divine relics of Rizevim Livan Lucifer, and hammered by the sacrifice of hundreds of renegade devil souls, the barrier dissolved into iridescent shards of falling light. And from the abyssal depths of the dimensional rift, the Emperor Beast of the Apocalypse surged into reality.

Trihexa. The Beast of 666.

The creature's physical arrival pushed aside hundreds of millions of tons of ocean water, creating a tidal wall of boiling brine two hundred cubits high that crashed outward in an expanding ring of destruction. The atmospheric pressure plummeted so violently that coastal clouds were sucked into a rotating vortex of bruised purple and sulfurous yellow. In Heaven, the sacred torches along the pearly ramparts sputtered and died; in Grigori, the light-gathering towers flickered under immense electromagnetic interference; and across the Underworld, the eternal violet twilight turned the color of dried blood.

Standing upon the forward battlements of the Phenex border citadel, eighty leagues from the epicenter of the breach, Riser adjusted the collar of his coat against the howling gale.

Even at this distance, the wind carried the stench of primordial rot—a heavy, suffocating scent of ozone, boiling sulfur, and ancient decay that had slumbered beneath the fabric of space since the dawn of creation.

"Telemetry confirmed, brother," Ravel reported from behind the heavy stone parapet, her hands flying across the glowing crystal interfaces of the tactical scrying array. Her hair ribbons whipped wildly in the wind, but her voice remained crisp and analytical. "The creature's core mana output is off the measurable charts. The magical sensors at the border outpost were vaporized three seconds after the breach occurred. It is not an entity governed by standard elemental affinities; it is a walking extinction event."

"Casualty reports from the outer coastal villages?" Riser asked, his amber eyes locked onto the northern horizon where the purple vortex churned against the sky.

"Minimal, thank to your advance evacuation order," Ravel answered, a brief look of relief touching her pale face. "The third and fourth territorial garrisons successfully evacuated seventy thousand civilians into the subterranean vaults twelve hours ago. However, the outer naval fortresses of the Agares and Bael territories were caught in the primary tidal surge. Lord Falbium is currently directing rescue operations along the eastern coastline."

Behind them, the courtyard of the citadel was a scene of disciplined, clockwork precision. There was no shouting, no hysterical weeping, and no disorganized scrambling. The fifteen retainers of the Phenex peerage stood in their assigned squad formations, their armor gleaming in the eerie light of the bruised sky.

Yubelluna stood at the head of the formation, her crystal staff resting upright on the flagstones, surrounded by Isla and Xuelan, whose heavy shields were already etched with interlocking defensive wards. To their left, Karlamine and Siris adjusted their blade sheaths, their faces set in grim, unyielding focus. The eight Pawns—Burent, Marion, Shuriya, Ile, Nel, Ni, Li, and Mira—stood in a tight double rank, their repeating crossbows loaded, their sawblades idling with quiet hums, and their cinder-chains coiled neatly over their shoulders.

A golden light flared in the center of the citadel terrace, coalescing into the life-sized magical projection of Sirzechs Lucifer. The Crimson Satan was clad in dark crimson battle armor, his cape shredded by the wind, his expression darker and more severe than Riser had ever seen it.

"Riser," Sirzechs said without preamble, his baritone trembling with restrained fury. "The beast is advancing toward the continental shelf. It has ignored the outer islands entirely and is tracking the dense mana concentrations of the inland cities. The Three Factions have initiated the Total Mobilization Protocol. Michael has deployed five legions of high-ranking angels to establish high-altitude containment barriers, while Azazel is leading two thousand Grigori specialists to seal the coastal rifts."

"And the devil vanguard?" Riser asked calmly.

"Serafall and Falbium are reinforcing the civil defensive bastions around Lilith," Sirzechs replied, his eyes meeting Riser's through the magical link. "Ajuka is operating the divine calculation array in the underworld capital to monitor dimensional stability. That leaves the primary assault force to you and me. We must intercept the beast before it crosses the coastal mountain ridge. If it reaches the central plains, our civilization will be burned to ash."

"House Phenex does not hide behind mountain ridges, Sirzechs," Riser said, his voice ringing with absolute certainty. "My vanguard is assembled. We will take the left flank and pin the beast's secondary movements."

Sirzechs offered a slow, solemn nod. "May the ancient fires protect you, young king. I will see you in the kill-zone."

The magical projection dissolved into scattering red sparks.

Riser turned to face his retainers. Every eye was fixed upon him, steady, trusting, and resolute. Not a single hand trembled; not a single heart wavered.

"You have trained under my command for months," Riser addressed them, his baritone rolling across the stone courtyard like distant thunder. "You have purged weakness, laziness, and arrogance from your blood. Today, the world does not ask whether House Phenex can survive a duel in an arena. Today, the world asks whether devils still possess the strength to defend their existence. We will give them our answer in fire."

"For the Phoenix King!" the peerage answered in a single, deafening roar, striking their weapons against their shields.

Riser unfurled his golden wings, a blaze of solar fire erupting fifty feet across the parapet, and leaped into the storm.
"""

# ==============================================================================
# CHAPTER 168
# ==============================================================================
ch168_title = "Seven Heads Above the Clouds"
ch168_content = """
The velocity of flight through the storm was breathtaking. Guided by Riser's blazing silhouette, the Phenex vanguard cut through the turbulent cloud layer like a golden arrow piercing a shroud of dark smoke. Below them, the surface of the northern boundary sea was a boiling cauldron of black foam, littered with the shattered wreckage of ancient sea walls and uprooted coral reefs.

And then, breaking through the dense wall of sulfurous vapor five miles ahead, the true nightmare of antiquity emerged into full view.

Trihexa was larger than any geographical feature in the Underworld. Its central torso rose from the ocean depths like a jagged mountain range of petrified black basalt, shedding cascades of smoking, primordial sludge that dissolved sea water into noxious white mist upon contact. The creature possessed no single body plan recognizable to biological science; it was an agglomeration of draconic, serpentine, and beastial features, anchored by six massive pillar-like limbs that ground the seabed into powdered silt with every step.

And rising high above the rolling thunderheads, reaching into the lower stratosphere, were its seven monstrous heads.

Each head was crowned with jagged horns of petrified dark matter that seemed to drink in the ambient light, surrounded by a nimbus of crackling violet electricity. Their eyes were not the expressive, intelligent orbs of dragons like Ddraig or Albion; they were vacant, glowing pits of milky-white void, devoid of curiosity, cruelty, or thought.

The Emperor Beast of 666 possessed no philosophy, no hatred, and no tactical agenda. It was a mindless cosmic engine of absolute undoing—an entity whose sole purpose was to consume matter, energy, and concept until reality itself returned to silence.

As the Phenex vanguard approached the outer perimeter of the creature's aura, the atmospheric temperature spiked violently, alternating between bone-chilling cold and blistering volcanic heat.

"Look at the horns!" Siris yelled over the deafening howl of the wind, her flight wings straining against the turbulent updrafts. "The dark matter surrounding its crests is bending the light! My spatial targeting runes are spinning out of alignment!"

"Do not rely on magical telemetry, Siris!" Karlamine called back, her rapier held close to her chest as she matched Riser's banking angle. "Trust your physical eyes and the King's path! Follow the solar wake!"

High above them, Trihexa's third head—a serpentine horror with a jaw lined with triple rows of black obsidian fangs—swiveled toward the southern coastline. A low, guttural vibration gathered in its throat, glowing with sickly chartreuse light.

"Incoming breath attack!" Ravel's voice cracked through the peerage's mental communication network from her rear command station. "Energy density reaching catastrophic levels! Trajectory is aimed at the evacuation corridor in the Bael lowlands!"

"It will not reach them," Riser stated coldly.

Riser did not hesitate. Accelerating his flight, he drove himself directly into the beast's line of fire. Within his chest, Slot 1 and Slot 2 ignited in flawless tandem. The Ancestral Flame accelerated his momentum to supersonic velocity, while the Heat-Absorption Core created a localized thermal vacuum around his body, pulling stray atmospheric heat inward like water rushing down a drain.

The third head unleashed its breath.

It was not a beam of fire, but a concentrated torrent of primordial corruption—a mile-wide lance of green-black plasma that disintegrated raindrops, ozone, and dust into pure nothingness as it tore through the air.

Riser met the torrent head-on.

He crossed his arms before his face, summoning the full defensive output of his Heat-Absorption Core. As the apocalyptic breath slammed into him, the sky turned a blinding, corrosive green. The kinetic shockwave alone flattened the ocean waves for three miles in every direction, throwing up a wall of white steam that rose thousands of feet into the sky.

For three agonizing seconds, it appeared as though the Phoenix King had been erased from existence.

Then, from the center of the green plasma, a dazzling vortex of golden fire erupted outward with the roar of an awakening star.

Riser stood suspended in mid-air, his clothes smoking but his skin completely unmarked. The green corruption was being drawn directly into the palms of his hands, spiraling into the second chamber of his Nirvana Crucible where it was stripped of its hostile curse and converted into raw, pressurized thermal energy.

"He... he absorbed an apocalyptic breath attack?" Isla whispered in stunned awe from her position among the vanguard, her heavy shield glowing with reflected gold light. "He stood directly in the maw of 666 and drank down its fire!"

Trihexa's milky-white eyes shifted downward, registering for the first time the presence of an ant that refused to be crushed. The third head hissed, a sound that split stone and made the eardrums of the retainers bleed, while two adjacent heads turned their serpentine gazes toward the lone figure in the sky.

Riser lowered his arms, exhaling a plume of purified white embers from his lips. His amber eyes burned with absolute, unflinching resolve.

"A beast of seven heads simply means seven targets," Riser's voice echoed across the telepathic link, calm, steady, and filled with sovereign command. "Karlamine, Siris, lead the secondary skirmishers along the creature's lower flanks! Yubelluna, establish containment grids on the secondary beast-spawn falling from its hide! Leave the serpentine head to me!"

"By your will, King!" the peerage roared in unison, breaking formation with lethal, practiced precision.

The battle for the fate of the Underworld had officially begun.
"""

# ==============================================================================
# CHAPTER 169
# ==============================================================================
ch169_title = "Dimensional Rifts Across the Sky"
ch169_content = """
As Trihexa thrashed against the churning waters of the northern boundary sea, the sheer magnitude of its movement tore the surrounding fabric of space to ribbons.

Hundreds of jagged, purple-edged dimensional fissures ripped open along the creature's flanks and in the air above the shoreline, vomiting forth legions of corrupted beast-spawn. These abominations were the parasitic remnants of the primordial void—chitinous quadrupeds with multi-jointed limbs, serpentine tails tipped with razor-sharp bone spurs, and dripping maws that snapped hungrily at the ambient mana of the world.

Thousands of them rained down from the sky like a plague of locusts, swarming toward the coastal redoubts and seeking to envelop the allied vanguard before the high-tier leaders could coordinate their assault.

"Defensive crescent formation!" Yubelluna's voice rang out with crisp, absolute authority across the forward redoubt.

The Queen of House Phenex took to the air, her dark violet hair billowing in the gale as she raised her crystal staff with both hands. A series of six interlocking magical circles, each glowing with deep amethyst light, expanded horizontally above the beachhead. These were not simple barrier walls, but gravitational displacement fields designed to catch the falling beast-spawn and funnel them into a narrow, three-hundred-foot killing zone between two basalt sea cliffs.

"Funnel established!" Yubelluna called out through the link. "Vanguard, hold the breach!"

Isla and Xuelan dropped out of the sky like meteors, their heavy iron boots shattering the basalt flagstones as they planted themselves at the narrow mouth of the funnel.

"Rook line, lock!" Isla commanded, slamming her towering basalt tower shield into the earth. The shield sprouted heavy iron anchor-spikes that drove three feet deep into the rock, interlocking seamlessly with Xuelan's basalt bulwark to form an impenetrable wall of runic stone.

A wave of three hundred howling beast-spawn crashed against the shield wall like a tidal wave of flesh and bone. Claws screeched against runic metal, acidic bile hissed as it dissolved the surface polish of the stone, but the two Rooks did not give an inch.

Xuelan drew back her right arm, her heavy cestus glowing with bright orange fire, and drove her fist through the firing slit of the shield wall. The resulting shockwave detonated like an artillery shell inside the front ranks of the swarm, pulverizing forty creatures into black paste and sending broken limbs cartwheeling through the air.

"Clear the flanks!" Xuelan shouted, her breath steady and controlled. "Do not let them scale the cliffs!"

"On it!" a cheerful voice replied from above.

Ile and Nel dropped from the cliff edge, their heavy mechanical sawblades revving with a vicious, rhythmic roar. The two twin Pawns landed on the backs of two lumbering, six-legged brutes that were attempting to claw their way around Isla's shield, their obsidian-toothed blades biting deep into the armored carapaces.

Black blood sprayed in geysers as the twins moved in perfect, synchronized harmony. Ile executed a low sweeping slash that severed the legs of three charging monsters, while Nel vaulted over her sister's shoulders to bisect a flying abomination in mid-air with a clean, vertical cleave.

"Twenty-four for me!" Nel laughed, her eyes bright with battle excitement as she kicked a severed torso into the boiling surf.

"Keep counting, sister! I am already at thirty!" Ile shouted back, spinning her blade to deflect a barrage of acidic quills before driving the tip through another beast's skull.

Above them, on the high basalt catwalks that overlooked the killing zone, Burent and Marion operated with the cold, lethal efficiency of master huntswomen.

Burent knelt behind a reinforced breastplate, her twin repeating crossbows resting on the stone parapet. Her fingers moved in a blurred rhythm of mechanical perfection, feeding fresh magazines of cold-iron bolts into the tracks every four seconds. Each bolt was enchanted with alchemical fire that detonated upon impact, punching through the hardened skulls of the larger beast-spawn and turning their internal organs into ash.

Beside her, Marion's slender fingers twitched like a master puppeteer's. Hundreds of ultra-thin silvered wires, woven from cold-iron and dipped in holy oil, crisscrossed the airspace above the funnel in an invisible spiderweb. Whenever a winged beast-spawn attempted to glide over the shield wall toward the civilian evacuation roads, the wires snapped taut with a quiet hum, slicing wings and necks into neat, bloodless segments before the creatures even realized they had been caught.

Down on the flagstones behind the Rooks, Shuriya whipped her heavy cinder-chains in wide, sweeping arcs. The red-hot basalt links wrapped around the torsos of the heaviest void-brutes, superheating their flesh until their armor cracked open, leaving them vulnerable to Burent's precision marksmanship.

In the shadows beneath the catwalks, Ni and Li moved like phantoms, their cold-iron stilettos ending the lives of any beast that managed to crawl through the crevices of the shield line, while Mira maintained the integrity of the atmospheric cleansing wards with rhythmic strikes of her glint-ash staff.

The fifteen retainers of House Phenex fought not as isolated warriors, but as a single, living organism of absolute destruction. For every step the void swarm attempted to take toward the mainland, they were met by cold iron, disciplined fire, and unbreakable stone.

High above the slaughter on the beach, Riser watched his peerage hold the line with quiet pride.

The flank was secure. The civilians were safe. Now, it was time to tear the head from the beast.
"""

print("Checking Chapters 165-169 word counts and banned words...")
chapters = [
    (165, ch165_title, ch165_content),
    (166, ch166_title, ch166_content),
    (167, ch167_title, ch167_content),
    (168, ch168_title, ch168_content),
    (169, ch169_title, ch169_content),
]

for num, title, text in chapters:
    full_text, words = verify_chapter(num, title, text)
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

print("\nChapters 165-169 written successfully!")
