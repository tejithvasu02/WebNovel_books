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

Down in the outer courtyard, torchlight flickered against rows of stacked weapon crates. Karlamine and Siris walked along the perimeter parapets, inspecting the ballista emplacements with sharp, experienced eyes. Neither knight displayed the slightest hint of hesitation. They had endured Riser's punishing drills in the volcanic badlands; they had traded blows with high-ranking devil lords in the Rating Game; and they had seen their King dismantle legendary bloodline magics with calculated poise. To them, the impending arrival of the ancient beast was not a reason to despair, but the final forge upon which their honor would be tempered.

Riser looked back out toward the dark horizon, where the distant sky pulsed with an unnatural, sickly violet hue. 

"The Rating Game tournament, the political games in Lilith, the arrogant challenges of young nobles—all of it was merely the prologue," Riser mused aloud, his voice carrying the deep weight of an absolute sovereign. "The underworld has grown soft on peace and complacency. They believed their titles and ancestral names would shield them forever. But when an extinction event arrives, names mean nothing. Only fire, discipline, and unity will decide who walks into the new dawn."

He raised his right palm, allowing a small, concentrated spark of golden solar flame to dance between his knuckles. The heat of the ember was quiet, dense, and pure, radiating an aura that gently dispelled the unnatural chill carried by the night wind.

Riser tightened his fingers, extinguishing the golden spark with a soft hiss of displaced air.

"Alert the commanders," Riser commanded calmly. "Have the peerage assemble in the armory before sunrise. When the dimensional seal shatters, House Phenex will not be waiting behind stone walls like frightened sheep. We will greet the apocalypse in the open field."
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

The stone walls of the sanctum trembled softly as the ambient air pressure dropped. The magma flowing through the floor channels reversed its direction, drawn toward the dais by the gravitational pull of his condensed soul. The air in the deep vault grew dense and heavy, yet remained entirely breathable, bathed in the comforting warmth of a sovereign sun.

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

Even at this distance, the wind carried the stench of primordial rot—a heavy, oppressive scent of ozone, boiling sulfur, and ancient decay that had slumbered beneath the fabric of space since the dawn of creation.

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

Trihexa was larger than any geographical feature in the Underworld. Its central torso rose from the ocean depths like a jagged mountain range of petrified black basalt, shedding cascades of smoking, primordial sludge that dissolved sea water into noxious white mist upon contact. The creature possessed no single body plan recognizable to biological science; it was an agglomeration of draconic, serpentine, and beastial features, anchored by six pillar-like limbs that ground the seabed into powdered silt with every step.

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

He crossed his arms before his face, summoning the full defensive output of his Heat-Absorption Core. As the apocalyptic breath slammed into him, the sky turned a blinding, corrosive green. The crushing shockwave alone flattened the ocean waves for three miles in every direction, throwing up a towering wall of white steam that rose thousands of feet into the sky.

For three agonizing seconds, it appeared as though the Phoenix King had been erased from existence.

Then, from the center of the green plasma, a dazzling vortex of golden fire erupted outward with the roar of an awakening star.

Riser stood suspended in mid-air, his clothes smoking but his skin completely unmarked. The green corruption was being drawn directly into the palms of his hands, spiraling into the second chamber of his Nirvana Crucible where it was stripped of its hostile curse and converted into raw, pressurized thermal energy.

"He... he absorbed an apocalyptic breath attack?" Isla whispered in stunned awe from her position among the vanguard, her heavy shield glowing with reflected gold light. "He stood directly in the maw of 666 and drank down its fire!"

Beside Isla, Xuelan tightened her iron gauntlets, her breath catching in her throat. "That is our King. He does not evade; he commands reality to bend."

Above them, Yubelluna raised her crystal staff, casting three interlocking triangulation glyphs that traced the trajectory of the thermal dissipation. "The ambient heat from the blast is stabilizing," she reported crisply. "Lord Riser's thermal vacuum has prevented the shockwave from reaching the civilian coastline. The evacuation corridor is completely intact."

Siris adjusted the heavy leather strap of her greatsword across her shoulder, her grin fierce and eager despite the howling storm. "Look at the beast. It thought we were bugs to be scorched by its breath. Now it knows our King can swallow its sun."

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

Burent knelt behind a reinforced breastplate, her twin repeating crossbows resting on the stone parapet. Her fingers moved in a blurred rhythm of mechanical perfection, feeding fresh magazines of cold-iron bolts into the tracks every four seconds. Each bolt was enchanted with alchemical fire that detonated upon impact, punching through the hardened skulls of the larger beast-spawn and turning their internal organs into ash. Whenever a cluster of ten or more brutes attempted to rush the breach, Burent switched to alchemical suppression canisters, firing explosive payloads that bathed the rocky approach in white-hot Phenex napalm.

Beside her, Marion's slender fingers twitched like a master puppeteer's. Hundreds of ultra-thin silvered wires, woven from cold-iron and dipped in holy oil, crisscrossed the airspace above the funnel in an invisible spiderweb. The wires were securely anchored to the basalt pillars by heavy steel pitons. Whenever a winged beast-spawn attempted to glide over the shield wall toward the civilian evacuation roads, the wires snapped taut with a quiet hum, slicing wings and necks into neat, bloodless segments before the creatures even realized they had been caught.

Down on the flagstones behind the Rooks, Shuriya whipped her heavy cinder-chains in wide, sweeping arcs. The red-hot basalt links wrapped around the torsos of the heaviest void-brutes, superheating their flesh until their armor cracked open, leaving them vulnerable to Burent's precision marksmanship.

In the shadows beneath the catwalks, Ni and Li moved like phantoms, their cold-iron stilettos ending the lives of any beast that managed to crawl through the crevices of the shield line, while Mira maintained the integrity of the atmospheric cleansing wards with rhythmic strikes of her glint-ash staff. Every trace of toxic vapor was purified before it could reach the lungs of the defenders.

Mihae coordinated the supply lines from the rear trench, ensuring fresh crates of alchemical bolts, repair plates, and cooling draughts reached the front lines without a second's delay. When a wounded squire was brought back from the forward perimeter, Mihae applied concentrated Phoenix tears with practiced care, sealing flesh and returning soldiers to the line within minutes.

The fifteen retainers of House Phenex fought not as isolated warriors, but as a single, living organism of absolute destruction. For every step the void swarm attempted to take toward the mainland, they were met by cold iron, disciplined fire, and unbreakable stone.

High above the slaughter on the beach, Riser watched his peerage hold the line with quiet pride.

The flank was secure. The civilians were safe. Now, it was time to tear the head from the beast.
"""

# ==============================================================================
# CHAPTER 170
# ==============================================================================
ch170_title = "The Fall of the Outer Citadels"
ch170_content = """
To the north and west, along the rocky perimeter of the boundary coast, the situation was far more perilous. Unlike the fortified Phenex sector, which had undergone months of rigorous engineering upgrades and logistical preparation, the ancient frontier keeps of the Agares and Bael territories were built for traditional devil warfare. Their stone walls were thick, their parapets were tall, but they were never designed to withstand the unbridled fury of a primordial god-beast.

Trihexa's secondary heads swiveled toward the northern horizon, where the great coastal citadel of Fort Morax stood upon the sea cliffs.

A sound like tearing thunder cracked across the sky as the beast's leftmost head—a hulking, horned leviathan with obsidian plating—unleashed a concentrated beam of dark matter. The beam struck Fort Morax directly at its foundation. In less than two seconds, centuries of enchanted granite, spell-forged iron gates, and high-tier defensive arrays were dissolved into glowing slag. The entire cliffside sheared away, sliding into the boiling ocean with an apocalyptic roar that sent plumes of white ash five thousand feet into the air.

Screams echoed across the telepathic emergency frequencies as thousands of devil soldiers and fleeing border residents scrambled through collapsing evacuation tunnels.

"Fort Morax has fallen!" a panicked communications officer from the Devil Council relayed over the open channel. "The third defensive line is broken! Trihexa is advancing toward the inland valley of Lucifuge!"

In the central council chambers in Lilith, high-ranking nobles were already shouting over one another, demanding that the royal guard abandon the outer territories to fortify the capital. The complacency that had rot the nobility for centuries was exposed in an instant; when faced with true annihilation, their bloodlines and pedigree offered zero protection.

High in the sky above the burning sea, a sphere of blinding crimson light exploded into being.

Sirzechs Lucifer descended into the war zone, his twelve bat-like devil wings unfurling across the sky like banners of wrath. Beside him flew Seraph Michael, his golden angelic armor radiating the pure, unblemished light of Heaven, followed closely by Governor General Azazel, whose twelve jet-black fallen wings cut through the gale with mechanical precision.

"Allied units, do not break formation!" Sirzechs's voice boomed across the sky, amplified by his sovereign demonic mana until it drowned out the roar of the surf. "The Four Satans and the Three Factions hold this ground! Fall back to the secondary trench lines and regroup behind the vanguard!"

Sirzechs turned his gaze toward the left flank, where the Phenex banners fluttered proudly above the coastal redoubts. Through the telepathic relay, the Crimson Satan connected directly to Riser.

"Riser, the Bael auxiliary legions are being overrun at the river delta," Sirzechs said, his tone urgent and grim. "If Trihexa's fourth head continues to sweep the valley with energy lances, the civilian transport convoys from the outer towns will be incinerated before they can reach the Lilith barrier."

"I see them, Sirzechs," Riser replied, his baritone completely unruffled despite the chaos unfolding across the horizon.

Riser stood atop a floating obsidian crag high above the ocean, his golden wings holding him steady against the turbulent updrafts. His Ember-Sight scanned the river delta five leagues away, mapping the trajectories of the falling energy beams with cold, mathematical precision.

"The Bael commanders are attempting to counter the dark matter with conventional demonic fire," Riser observed with sharp disdain. "It is like trying to put out an oil fire with paper. Their fire lacks density; it gets consumed before it travels fifty yards."

"Can your peerage cover their retreat?" Michael's voice joined the telepathic link, calm and melodic, carrying the solemn weight of the leader of Heaven. "My angels are currently anchoring the high-altitude barrier to prevent the beast's miasma from drifting into the human realm. We cannot divert our holy legions without risking the breach spreading across the dimensional borders."

"House Phenex will handle the river delta," Riser answered without a moment's hesitation. "Sirzechs, you and Azazel take the primary torso and draw the beast's center maw. Michael, maintain the atmospheric ceiling. Leave the third and fourth heads to me."

Azazel let out a dry, appreciative chuckle over the link. "Bold words, young Phenex. Those heads carry enough destructive power to vaporize a mountain range. Don't go getting yourself erased before the war really begins."

"Worry about your own wings, Fallen," Riser retorted calmly.

Through the tactical network, Sona Sitri's voice entered the communication frequency, crisp and focused. "Lord Riser, the Sitri logistics corps has established reception stations at the entrance to your southern caldera. As your forces extract the Bael refugees from the river delta, my medical squads will process and shield them in the underground bunkers. Our strategic maps are fully synchronized with Lady Ravel's command array."

"Superb coordination, Sona," Riser commended. "Begin the transfer immediately."

Down at the river delta, the veteran Bael centurions stared in absolute astonishment as Isla and Shuriya arrived at the head of a relief detachment. For decades, the proud warriors of House Bael had scoffed at the Phenex clan, mocking their reliance on passive regeneration. But now, as Isla planted her runic shield to deflect a shower of falling void shards and Shuriya's chains crushed three mutated beast-spawn attempting to raid the medical carts, the Bael soldiers swallowed their ancestral arrogance and saluted with grateful reverence.

Riser turned to his rear command line. "Ravel, shift Burent and Marion's firing arcs to cover the river delta. Have Shuriya and Isla lead the secondary guard to escort the Bael refugees into our subterranean tunnels. Any beast-spawn that crosses the river is to be exterminated immediately."

"Orders received and transmitted, brother," Ravel responded instantly. "The rescue corridor is open."

With his rear secured and the alliance lines holding firm, Riser turned his full attention toward the towering beast in the sea. The fourth head was already lowering its snout toward the river valley, its maw gathering a blazing sphere of dark violet destruction.

Riser bent his knees, the basalt beneath his boots cracking under the sudden surge of power, and launched himself into the sky like a falling star ascending in reverse.
"""

# ==============================================================================
# CHAPTER 171
# ==============================================================================
ch171_title = "Sirzechs Unleashes True Form"
ch171_content = """
Above the boiling waters of the northern boundary sea, the conflict escalated beyond the comprehension of ordinary mortals and devils alike.

As Trihexa felt the coordinated resistance of the Three Factions, its seven heads roared in unison—a chorus of apocalyptic dissonance that shattered the sound barrier and created localized gravity whirlpools across the ocean surface. The sky turned from bruised violet to an unnatural, lightless pitch black, illuminated only by the violent flashes of lightning that arced between the beast's horns.

Sirzechs Lucifer hovered at the epicenter of the storm.

The Crimson Satan looked down at the monstrous creature below him, his crimson hair whipping in the gale. For centuries, Sirzechs had lived as a diplomat, a politician, and an older brother, carefully restraining his terrifying innate power to preserve the fragile peace of the underworld. He had worn tailored suits, smiled at council meetings, and played the benevolent ruler.

Now, with the extinction of all three realms hanging in the balance, the mask came off.

"Michael, Azazel, clear the airspace," Sirzechs commanded, his voice dropping into a register that made the ambient magical particles in the air vibrate with terror. "I am releasing the limiter."

Michael and Azazel did not hesitate. The Seraph and the Governor General banked sharply, withdrawing their wings three miles outward to escape the perimeter of effect.

Sirzechs closed his eyes.

A pulse of dark crimson mana erupted from his chest, expanding outward in a silent, expanding sphere of absolute negation. The crimson light did not burn; it did not explode. It erased. Raindrops caught within the sphere ceased to exist. Stray wind currents were annihilated. Even the howling noise of the storm fell dead within the expanding boundary.

When the crimson light contracted back toward the center, Sirzechs's humanoid body was gone.

In his place stood a towering, humanoid entity composed entirely of living Destruction—a silhouette of deep, churning crimson anti-matter that seemed to swallow reality itself. The Power of Destruction that the Bael clan took pride in was merely a pale, diluted spark compared to what Sirzechs had become. This was Destruction in its purest conceptual form: the absolute cessation of existence. It was a monument to the terrifying heights that demonic blood could achieve when stripped of all mortal hesitation.

"The True Form of Lucifer," Yubelluna murmured from her vantage point on the coastal redoubt, her crystal staff trembling faintly in her grasp. "I have read about it in the ancient archives of Lilith, but to see it with my own eyes... it is not magic. It is an erasure zone given form."

Yubelluna channeled her mana into her crystal staff, weaving five concentric stabilization circles across the edge of the redoubt. The gravitational wake of Sirzechs's anti-matter body was pulling loose boulders into the sky, threatening to destabilize the allied firing line. With sharp, analytical precision, the Queen of House Phenex locked the local gravity vectors in place, preventing her retainers from being dragged toward the vortex.

Beside her, Karlamine kept her hand on the hilt of her rapier, her eyes fixed on the sky. "A terrifying power. But our King does not rely on erasure. He relies on creation, refinement, and unshakeable will."

With a silent, terrifying acceleration that shattered the local fabric of space, the True Form of Sirzechs hurled itself downward at Trihexa's central torso.

The collision produced no sound, only an instantaneous shockwave of crimson light that vaporized an entire ocean swell. Sirzechs drove his hands into Trihexa's basalt scales. Wherever the Crimson Satan touched, the beast's impenetrable armor dissolved into nothingness, disintegrating down to the raw bone and muscle beneath.

Trihexa shrieked—a sound of genuine, startled agony that shook the clouds.

Three of its heads swiveled backward, snapping viciously at the crimson figure that was carving deep, smoking chasms through its chest. Jaws lined with obsidian teeth slammed shut, biting through the crimson aura, but the anti-matter merely dissolved the creature's gums and fangs upon contact, spraying black, corrosive blood across the boiling waves.

"Sirzechs has pinned the center!" Azazel shouted through the telepathic relay, his dragon-slaying light spears crackling with golden electricity as he circled the beast's flanks. "Hit the perimeter! Do not let the secondary heads reinforce the torso!"

High above the fray, Riser Phenex adjusted his dive angle.

The sight of Sirzechs's True Form was magnificent, an undeniable proof of what a devil could achieve when born with supreme destructive talent. But Riser knew that raw destruction had limits. Trihexa possessed near-infinite mass and regeneration; it could endure erasure for days, while Sirzechs's True Form placed an immense, draining strain upon his soul. The Crimson Satan was burning his own lifespan to keep the center grounded. In his heart, Sirzechs bore the lonely burden of an absolute sovereign whose strength frightened the very people he sought to protect.

To defeat an apocalypse, one did not merely erase its flesh. One had to pierce its core and burn away its very concept.

Within Riser's chest, the six chambers of the Nirvana Crucible began to spin at maximum velocity.

"Ancestral Flame, temper my bones," Riser whispered, feeling the golden fire surge through his veins. "Heat Core, open the maw. Ember-Sight, lock the throat. Runes of Uruz and Sowilo, grant me the sun. Reality-Anchor, deny the void."

Amber fire enveloped his body, coalescing into a streamlined cone of blinding solar plasma. The heat radiating from his chest was so dense that rain clouds evaporated before they could touch his wings, creating a clear sphere of golden daylight in the middle of the pitch-black sky.

Through the private royal frequency, Grayfia Lucifuge's crisp voice connected to Riser's ear. "Lord Riser, the central palace shields in Lilith are holding. Lord Sirzechs has placed his full faith in your vanguard. Show the world that the underworld's future does not rely on relics of the past."

"Have tea waiting in the council chamber when we return, Grayfia," Riser replied calmly, his eyes narrowing on his target. "We will not keep the capital waiting."

"Karlamine! Siris!" Riser commanded through the link. "Follow my wake! We strike the third head now!"
"""

# ==============================================================================
# CHAPTER 172
# ==============================================================================
ch172_title = "Riser Commands the Vanguard"
ch172_content = """
Riser plunged from the clouds like a falling star, his golden Phenex wings angled sharply against the shrieking gale. The friction of his descent superheated the air around him, creating a sonic cone of white-gold fire that illuminated the dark sea below.

Directly ahead, Trihexa's third head—the venomous, serpentine monstrosity with triple rows of black fangs—was writhing in fury. Enraged by the wound Sirzechs was carving into its central chest, the third head was rearing back, preparing to unleash an omnidirectional wave of dark miasma to wipe out the coastal batteries.

"Intercepting flyers at two o'clock!" Siris shouted through the communication circle, banking her armored wings to match Riser's descent.

Sensing the approach of the Phoenix King, Trihexa's biological defense mechanisms activated. Hundreds of winged beast-spawn—grotesque, gargoyle-like horrors with leathery wings and tails ending in venomous stingers—detached from the creature's neck ridges, swarming upward to form a living wall of flesh between Riser and the serpentine head. They were dense, armored, and possessed acidic glands capable of melting dragon scales on contact.

"Maintain trajectory, Lord Riser!" Karlamine called out, her voice calm, sharp, and resolute. "We will clear the lane!"

The two Knights of House Phenex accelerated ahead of their King, their wings trailing ribbons of orange flame.

Karlamine drew her slender, rune-inlaid rapier with a lightning-fast motion. Her grey eyes sharpened as she activated her Phenex flame enhancement, channeling the fire along the ultra-fine edge of her blade until it glowed with bright orange heat. Under Riser's personal instruction, she had mastered the art of high-frequency thermal vibration, allowing her blade to cut through dense bone as easily as warm tallow.

With blinding speed, Karlamine executed her signature high-velocity thrusting technique—the *Starlight Needle*.

A barrage of three hundred fire-tipped thrusts erupted from her blade in the span of a single second. Each thrust struck with pinpoint accuracy, punching through the armored skulls and eye clusters of the flying beast-spawn, detonating their brainstems with alchemical heat. The swarm shrieked as dozens of pierced monsters tumbled out of the air, their lifeless bodies plunging into the boiling waves.

When a particularly swift flyer attempted to flank Karlamine from her blind spot, Siris reacted with predatory instinct. Bringing her flight path in close, Siris swung the broad flat of her greatsword, deflecting an incoming cluster of venomous quills before pivoting smoothly to cleave the attacking beast in half.

"Eyes sharp, Karlamine!" Siris barked with a fierce grin.

"Always, sister!" Karlamine replied, using the rebound from Siris's blade to propel herself into an upward thrust that pierced three flyers in a single skewering line.

Siris took a wider arc, swinging her heavy meteoric greatsword with both hands.

Siris was not a fencer; she was an executioner of armored lines. She had spent months lifting basalt boulders under triple gravity in the Phenex training caldera, conditioning her sinews until her physical strikes rivaled the heavy impact of a Rook piece. As she swung the broad basalt blade, a crescent wave of compressed flame tore through the air, bisecting seven armored flyers in a single clean sweep. She spun with the momentum of the strike, bringing the heavy pommel down onto the snout of an incoming beast, crushing its jaw before slicing its wing from its socket with an upward diagonal cut.

"Clear left!" Siris roared, her breath coming in steady, controlled bursts as black blood boiled away from her blade.

"Clear right!" Karlamine echoed, flicking residual cinders from her rapier with an elegant turn of her wrist. "The corridor is open, my King!"

Between the two Knights, the living wall of monsters was torn wide open, leaving a clear, unobstructed corridor straight to Trihexa's third head.

From the high coastal ridges, Ni and Li transmitted real-time wind shear calculations through the network, their twin scout telemetry marking the optimal trajectory. "Trajectory clear, Lord Riser," Ni reported. "Spatial density at ninety-two percent. Zero interference from secondary swarm."

Beside them, Marion adjusted the tension on her perimeter wires, ensuring that no falling debris could disrupt the assault corridor. "Airspace locked down, my King. The path is yours."

"Flawless execution, all of you," Riser acknowledged through the link.

Riser did not slow down; he accelerated.

Drawing upon the fourth slot of his Nirvana Crucible, the Runic Solar Matrix flared to life. The Norse rune Uruz flooded his muscles and skeletal frame with primordial physical power, while the rune Sowilo saturated his golden aura with the searing, unfiltered spectrum of true sunlight. His flight speed broke Mach 4, creating an atmospheric pressure wave that scattered the lingering fragments of beast-spawn like chaff in a hurricane.

In the back of his mind, Riser felt the quiet satisfaction of seeing his peerage operate at such a transcendent level. When he had first taken over the body of Riser Phenex, these retainers had been treated as secondary ornaments, valued only for their noble appearance. Now, through months of shared hardship and iron discipline, Karlamine and Siris fought with the lethal grace of true champions.

The third head noticed him.

The vacant, milky-white eyes of the serpentine maw swiveled upward, locking onto the incoming golden streak. It recognized the flame that had absorbed its breath attack earlier. With a guttural hiss that shook the surrounding ocean cliffs, the jaws of the third head opened wide—a cavernous maw eighty feet across, lined with jagged obsidian fangs dripping with corrosive black bile.

It did not attempt to fire another breath weapon; at this close range, it intended to bite the Phoenix King out of the air and crush his bones to dust. The closing jaws were fast enough to catch lightning bolts in mid-flight.

"My King, it is snapping!" Yubelluna's voice called out in warning from the scrying array.

"Let it bite," Riser answered softly.

Instead of veering aside to target the neck or eyes, Riser angled his dive straight toward the open maw. He drew back his right arm, clenching his fist until the leather of his glove strained against the knuckles. Within his spiritual core, Slot 5 and Slot 6 locked into alignment, their energies spiraling together with absolute conceptual finality.

The beast snapped its jaws shut with the force of an avalanche.
"""

# ==============================================================================
# CHAPTER 173
# ==============================================================================
ch173_title = "Crown of the Sol Phoenix"
ch173_content = """
The jaws of the third head snapped together with a thunderous crash that sent shockwaves rippling across the surface of the sea. Had an ordinary devil warrior been caught within that bite, their armor, flesh, and soul would have been pulverized instantly into black paste.

Yet the jaws did not close entirely.

Standing balanced upon the creature's lower jaw, Riser Phenex planted his boots firmly between two rows of obsidian fangs.

He did not tremble. He did not yield.

Slot 5 of his Nirvana Crucible—the Reality-Anchor Flame—was fully active. The absorbed essence of Luciferian silver fire anchored his physical position to the absolute coordinates of space. To the universe, Riser was not merely a physical body resting on bone; he had become an immovable conceptual anchor. The immense bite force of the apocalypse beast, capable of crushing tectonic plates, pressed down upon him and simply washed aside like water striking a diamond pillar. His boots remained glued to the slick, acidic flesh of the jaw, absorbing the crushing pressure and grounding it directly into the void.

The beast felt the obstruction and thrashed in confusion, its throat muscles contracting violently as it attempted to swallow the foreign object. Black bile, hot enough to melt enchanted steel, cascaded over Riser's shoulders, but the second slot of his crucible—the Heat-Absorption Core—drank in the corrosive thermal energy without a flicker of strain, turning the beast's own bile into fresh fuel for his core.

Down in the coastal observation bunker, Ravel leaned forward against the scrying console, her heart pounding against her ribs as she watched the telemetry graph. Beside her, Sona Sitri held her breath, her hand unconsciously tightening around her stylus. Every strategic calculation in the underworld stated that a direct bite from Trihexa was an absolute death sentence. Yet Riser stood inside the monster's maw as if he were resting in his own study.

"You have terrorized three realms since antiquity," Riser said, his voice quiet, calm, and filled with sovereign disdain. "You have slept in the void while civilizations rose and fell. But you are not a god. You are merely an overgrown serpent with mindless hunger."

Riser raised his right hand, pointing his index and middle fingers directly upward toward the creature's palate.

At the pinnacle of his spiritual vessel, Slot 6 ignited: **Crown of the Sol Phoenix**.

A radiant diadem of blinding, white-gold solar flame manifested above Riser's brow. It was not a decorative crown, but an ultra-dense coronal halo spinning at relativistic speeds, radiating temperatures found only within the cores of dying stars.

The moment the Crown activated, the corrosive black bile coating the creature's mouth vaporized into clean, white steam. The petrified dark matter encrusting its teeth began to melt like cheap wax placed beside a foundry furnace. The entire interior of the cavernous maw was illuminated in pure, blinding solar radiance.

"Slot 6, Release," Riser commanded.

The coronal halo contracted into a single, needle-thin point of pure white plasma upon the tips of Riser's fingers.

Then, Riser drove his hand upward, punching his fist straight into the soft flesh of the beast's upper palate.

The concept of divine solar piercing detonated.

It was not an explosion that expanded outward; it was a focused, hyper-condensed lance of stellar plasma that drove upward through the roof of the mouth, boring clean through several yards of petrified bone, connective tissue, and dark matter armor before bursting out through the crown of the beast's skull.

A beam of pure, brilliant sunlight tore through the stormy sky, punching a hole through the bruised purple thunderheads and illuminating the dark sea with golden daylight. The light reached across thousands of miles, reflecting off the spires of Heaven and casting golden glimmers across the shadowed towers of Lilith.

As the solar lance erupted through the crown of the beast, Riser felt the faint, ancient resonance of the primordial seals woven by the Biblical God eons ago. The Creator had used holy locks to contain the beast because holy light sought to pacify and bind. But containment was an incomplete solution; it merely postponed the reckoning. What the universe required was not another cage, but an absolute sovereign who could purge the corruption with unyielding stellar fire.

At the center of the battlefield, the True Form of Sirzechs paused its assault for a fraction of a second, the glowing crimson silhouette turning toward the pillar of golden radiance. Even in his state of pure Destruction, Sirzechs could feel the majestic conceptual perfection of Riser's strike. It was a power that did not seek to destroy, but to illuminate and command existence.

The third head shrieked—a piercing, agonizing howl that drowned out the entire war zone.

Inside the beast's skull, the solar flame did not simply burn; it dissolved the creature's primordial corruption, turning ancient necrotic flesh into clean, drifting grey ash. The intense heat cauterized the wound instantly, preventing the beast from drawing upon its legendary cellular regeneration. Above the burning ocean, an aurora borealis of golden and violet light rippled through the upper atmosphere, a breathtaking halo celebrating the first wound struck against the end of the world.

Trihexa's milky-white eyes rolled backward into its sockets, turning dull and lifeless as the internal nervous cluster of the third head was incinerated down to the bone. The towering serpentine neck, fifty yards thick and armored in basalt ridges, went completely slack, swaying drunkenly against the storm winds.

Riser withdrew his arm with a fluid, deliberate motion. His glove was completely unblemished, bathed in the soft, protective glow of his golden corona.

He stepped off the lower jaw, unfurling his wings, and took flight as the towering, lifeless serpentine head began to tilt limply toward the water.

"Head three is neutralized," Riser reported through the Three Factions telepathic link, his tone as casual as if he had just finished an afternoon tea. "The core mana conduit in the neck has been severed and cauterized by stellar plasma. It will not knit flesh while my fire burns. Michael, Azazel, it is falling. Sever the neck before it can regenerate."
"""

# ==============================================================================
# CHAPTER 174
# ==============================================================================
ch174_title = "True-Light and Darkness Triad"
ch174_content = """
The limp, smoking bulk of Trihexa's third head swayed precariously in the upper atmosphere, its skull hollowed out by Riser's solar lance. Yet such was the terrifying vitality of the Emperor Beast of 666 that even with its brainstem incinerated, dark tendrils of primordial matter were already beginning to knit together along the base of the neck, attempting to restart the cellular reconstruction process.

"It is trying to regenerate from the spinal column!" Ravel called out from the Phenex command bunker, her voice tense as she monitored the biological scrying array. "The core mana flow from the main torso is pumping reserve corruption into the severed arteries! If those conduits link up, the head will revive in less than two minutes!"

"Not while Heaven stands watch!" a voice of pure, melodic authority rang out from the heavens.

Seraph Michael descended from the upper cloud layer, his twelve brilliant golden wings radiating the unfiltered holiness of the Almighty. In his right hand, Michael held the legendary Holy Sword of Heaven—a blade forged from the pure light of divine justice, glowing with a brightness that banished every shadow from the northern coast.

Michael dove at the limp serpentine neck, bringing his blade down in a clean, vertical cleave.

"Holy Severance!" Michael cried.

The holy blade bit deep into the left side of the neck, cleaving through the petrified scales with the precision of a master surgeon. Pure holy light surged into the wound, acting like acid against the primordial corruption and paralyzing the dark tendrils that sought to reconnect the severed flesh.

Simultaneously, from the opposite flank, Governor General Azazel arrived on twelve jet-black fallen angel wings, a wicked smirk playing across his rugged face.

"Don't leave all the fun to the angels and devils, Michael!" Azazel shouted over the howling wind.

In Azazel's hands rested a pair of twin dragon-slaying light spears, their shafts crackling with concentrated violet lightning—a customized invention created through decades of research into sacred gears and dragon anatomy.

Azazel hurled the spears with devastating precision, driving them straight into the right side of the beast's throat where Michael's holy sword had exposed the primary mana conduit.

"Dragon-Buster Detonation!" Azazel barked, snapping his fingers.

The twin spears exploded inside the beast's throat, sending shockwaves of golden and violet light ripping through the cartilage, completely shattering the vertebrae.

Above them both, Riser Phenex hovered in the center of the crossfire.

His Crown of the Sol Phoenix flared once more, condensing a wide, horizontal crescent of white-gold solar fire between his palms.

"Complete the severance," Riser commanded.

Riser swung his arms forward, releasing the solar crescent directly into the center of the wound where Michael's holy light and Azazel's fallen spears had weakened the structure.

Holy Light, Fallen Lightning, and Primordial Solar Fire.

The three distinct, supreme energies met within the neck of the beast, fusing into a devastating triad of harmonious destruction. The holy light purified the corruption; the fallen lightning shattered the physical framework; and the solar fire consumed the remaining tissue into drifting grey ash.

With a final, sickening tear of petrified muscle and bone, the entire third head was severed from the beast's body.

The mountainous serpentine head plunged downward through the smoke, crashing into the boiling waters of the northern boundary sea with a tremendous splash that sent waves of foam fifty cubits high crashing against the coastal cliffs.

The entire battlefield fell silent for a heartbeat.

Along the coastal redoubts, the surviving devil soldiers and angelic scouts stared in stunned disbelief. One of the seven heads of the legendary Apocalypse Beast—the creature that had defied gods and dragons since the dawn of time—had been cleanly decapitated in the opening hour of combat.

In the royal palace of Lilith, where the grand scrying mirrors broadcast the battle to the gathered Devil Council, an absolute hush fell over the assembly. Noble lords who had whispered about Riser's supposed arrogance sat frozen in their seats. Sona Sitri adjusted her glasses with a slow, proud smile, while Rias Gremory clutched her hands tightly against her chest, her eyes wide with reverence. In the civil defense bunker, Serafall Leviathan and Falbium Asmodeus exchanged wide-eyed looks of profound relief. "The kid didn't just survive," Falbium muttered, rubbing his bearded chin in disbelief. "He took charge of the Three Factions vanguard and made Michael and Azazel his flankers."

In the Gremory mountains where the young devils were garrisoned, Issei Hyoudou stared at the magical broadcast, his jaw slack. "He... he actually cut off an apocalypse head..." Issei breathed, feeling a profound surge of humility and awe for the man who had defeated him in the rating game. Alongside him, Kiba and Xenovia gripped their sword hilts, their previous doubts completely shattered by the sight of true kingly majesty.

Michael landed lightly upon a floating obsidian crag fifty yards from Riser, lowering his glowing blade with a slow, respectful nod.

"Exquisite precision, Lord Riser," Michael said, his silver armor reflecting the golden light of Riser's wings. "Heaven has long recognized the valor of House Phenex, but today, you have proven that devils possess a light that can rival the dawn."

Azazel floated down beside them, folding his black wings with a low whistle of admiration. "I have to admit, kid, when you said you would pin the third head, I thought you were just putting on a noble show. But that solar crown... that's a whole new tier of power. Even the Old Satan Faction never dreamed of crafting fire with that kind of conceptual density."

Riser landed upon the crag, folding his golden wings against his back with quiet, deliberate composure. He looked past the two leaders toward the central sea, where Trihexa's remaining six heads were rearing back, their milky-white eyes turning toward the decapitated neck in blind, primordial fury.

"Save your compliments, gentlemen," Riser said, his baritone steady and sharp. "We took one head. There are still six left, and now the beast knows it can bleed."

Trihexa's remaining heads unleashed a unified roar that shattered the storm clouds, signaling the true, desperate phase of the war.
"""

print("Checking and verifying Batch 17 (Chapters 165-174)...")
chapters = [
    (165, ch165_title, ch165_content),
    (166, ch166_title, ch166_content),
    (167, ch167_title, ch167_content),
    (168, ch168_title, ch168_content),
    (169, ch169_title, ch169_content),
    (170, ch170_title, ch170_content),
    (171, ch171_title, ch171_content),
    (172, ch172_title, ch172_content),
    (173, ch173_title, ch173_content),
    (174, ch174_title, ch174_content),
]

for num, title, text in chapters:
    full_text, words = verify_chapter(num, title, text)
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

print("\nBatch 17 verified and saved successfully!")
