# enrich_part2_arc5.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import full_build_part2_arc5

enrichments = {
    171: """
The thunder of forty-three allied pirate crews cheering rolled across the southern waters like a rising tide.

Aboard the Moby Dick, Vista's twin sabers moved with blurring elegance, carving falling boulders and explosive shells into harmless rose petals before they could strike the wooden decks. Beside him, Diamond Jozu threw his sparkling, diamond-coated body into the path of an incoming Seastone shell, detonating it against his shoulder with a sharp clang that left him completely unhurt.

"Keep your eyes on the cliff rim, men!" Marco shouted from the air, his cyan phoenix wings circling above the barrage. "The World Government has three automated mortar batteries embedded in the western rock! Aim for the gun embrasures!"

Further along the shoreline, Sabo and Karasu led the Revolutionary vanguard toward the base of the primary cargo elevators. Karasu's flock of soot-crows swarmed the elevator winches, jamming the steel gears with hardened feathers, while Sabo drove his steel pipe coated in advanced Ryuo into the main winch cables, severing the five-ton cables in a shower of sparks.

"The summit is completely cut off from ground resupply!" Sabo announced into his transponder snail. "The Holy Knights are trapped on the plateau!"

Aboard the Moby Dick, Ace stood beside his father, his bare shoulders glistening with sweat and orange embers. "Pops, the western battery is trying to calibrate their crossfire! Let me burn down their observation posts!"

Whitebeard glanced down at his son, his eyes soft with fatherly fondness. "Go with Sabo, my boy. Show those cowards what the fire of freedom looks like."

Ace grinned wild and free, leaping from the railing into a column of swirling flames that propelled him straight toward the red rocks.

Down in the lower trenches, the revolutionary forces led by Inazuma cleaved the reinforced bunker doors like sheets of paper, allowing hundreds of escaped prisoners and volunteers to storm the supply depots. The entire southern base of the Red Line was falling into allied hands.

Behind them, the revolutionary commanders moved with disciplined efficiency. Belo Betty raised her crimson flag of liberty, her cheer-cheer fruit powers pumping renewed stamina and courage into hundreds of volunteer militia units. Morley surged through the bedrock, shifting tons of red stone to bury the naval supply warehouses, while Lindbergh deployed electric-jet freeze guns that rendered the coastal artillery shells inert in their firing racks.

Jinbe coordinated directly with the Fishman vanguard in the lower surf, guiding armored whale pods to form a defensive ring around the allied flagships, deflecting any stray torpedoes or depth charges into the open ocean.

Dragon hovered on currents of emerald gale, his green cloak whipping as he looked up toward the clouds hiding Mary Geoise. A grim, solemn smile touched his tattooed face. For twenty-two years, he had planned this strike. For twenty-two years, the world had suffered under the boots of the Celestial Dragons.

Down on the churning sea, Whitebeard wiped saltwater from his mustache with the back of his hand, his amber eyes fixed on the sky above. "Go, brats," the old Emperor rumbled quietly, his voice filled with ancient pride. "Finish the dream Roger started."
""",

    172: """
The roar of the high-speed vertical ascent was like being strapped to a falling star in reverse.

The Thousand Sunny rocked violently in the fierce stratospheric updrafts, its Wapol-metal reinforced timbers groaning under thousands of pounds of sheer upward momentum. Below them, the ocean was shrinking into a curving blue plate, while ahead, the crimson stone of the Red Line seemed to rush past like a blur of red streaks.

From the five-thousand-meter mark, thirty elite World Government Pacifista units stepped out onto reinforced steel scaffolding, their mechanical eyes locking onto the ascending caravel. Their mouths opened in unison, yellow laser energy gathering with high-pitched electronic whines.

"Zoro! Sanji!" Franky barked from the steering console. "Clear those laser platforms before they punch a hole in our Coup de Burst exhaust!"

Zoro didn't need to be asked twice.

He vaulted off the starboard gunwale into the howling gale, spinning his body in midair as all three blades ignited with black lightning. "Three-Sword Style: Flying Dragon Blaze!" A five-hundred-foot slash of condensed cutting air sheared clean through the steel scaffolding, cutting six Pacifistas in two before they could discharge their beams.

Sanji leaped from the port side, his black shoes bursting into brilliant blue friction flames. "Sky Walk: Diable Mutton Shot!" He kicked an incoming armor-piercing artillery shell directly back into the cliffside bunker that fired it, detonating the magazine in a violent orange fireball.

Sanji landed back on the deck with a light tap of his leather soles, flicking a stray cinder from his suit lapel. "Franky, the engine exhaust on the port side is running hot. Can this bucket handle another four thousand meters without blowing a gasket?"

Franky laughed, his oversized sunglasses gleaming in the glare of laser fire. "Blowing a gasket?! Little cook, you're talking to the master shipwright of Water 7! I built this engine using Wapol-metal alloys and ancient Underworld runes! She can fly to the moon and back if I tell her to!"

Zoro wiped blood from his cheek with the back of his hand, adjusting his three scabbards with a quiet grunt. "Less talking, more climbing. I can already smell the stench of those government elders from here."

Robin smiled serenely from the cabin doorway, shielding her sketchpad from the wind. "The atmospheric readings match the ancient Ohara records. We are approaching the boundary where the world was split eight hundred years ago."

In the sickbay, Chopper kept a steady hand on the barometer, monitoring the rapid drop in atmospheric pressure. "Everyone take a deep breath! We are entering the thin-air zone!" He passed out herbal oxygen lozenges to Usopp and Brook, who was happily humming despite having no lungs.

Usopp scrambled to the port railing, locking his goggles onto a cluster of automated missile silos. "Take this, you mechanical tin cans! Special Attack: Impact Wolf Star!" A giant green seed burst from his slingshot, detonating into a predatory wolf of sharp thorns that clogged the missile tubes, causing them to backfire against the cliff.

Rossweisse held the magical barrier steady, her hands trembling slightly from the sheer concentration of deflecting dozens of stray shells. Asia and Chopper rushed to her side, handing her a flask of stamina-restoring Underworld elixir.

"Drink this, Rossweisse-san!" Asia urged. "It will restore your mana reserves!"

Franky slammed down the emergency secondary thruster switch, laughing with wild, mechanical delight. "HOLD ON TO YOUR EYEBALLS! NEXT STOP: THE CELESTIAL DRAGONS' ROOFTOP!"
""",

    173: """
The sudden transition from the howling, freezing blizzards of the upper cliff to the quiet, pristine air of the summit was breathtaking.

The Thousand Sunny pierced the dense cloud layer, emerging into the brilliant golden sunlight of the ten-thousand-meter plateau. Behind the Sunny, fifty obsidian-hulled Underworld galleons crested the clouds in seamless formation, their barrier arrays shimmering with rainbow hues like jewels against the blue sky.

Akeno folded her six black fallen angel wings, exhaling a soft, contented breath as she touched down beside Nami on the weather bridge. Her fingers still crackled with tiny arcs of golden holy lightning.

"A delightful storm, Nami-san," Akeno purred with an affectionate, sisterly smile. "We should dance together like this more often."

Nami leaned against her Sorcery Clima-Tact, laughing breathlessly as she wiped sea spray from her cheeks. "Only if you promise to handle the lightning next time, Akeno! My heart nearly jumped out of my chest when that thunderbolt hit the missile bunker!"

Nami channeled another burst of warm air through her Sorcery Clima-Tact, creating a thermal updraft that completely neutralized the downdrafts generated by the government's weather machines. "Franky! The wind corridor is open! Punch through now!"

Akeno's six black wings folded tightly as she landed beside Issei, her breath coming in soft, steady rhythms. "The electric field along the plateau rim was quite stubborn, Issei-kun, but Nami-san's knowledge of natural weather made it child's play to shatter."

Issei smiled, offering her a towel to wipe the frost from her forehead. "You two were incredible. The sky is completely clear now."

Across the fleet, the Grigori airships were already deploying their forward landing skids, the silver-clad knights of Heaven taking formation along the gunwales with their lances glowing with divine light. The golden domes of Mary Geoise grew larger by the second, reflecting the sun like a mirage carved from white stone.

Rossweisse adjusted the glowing blue barrier runes etched into the Sunny's bulwarks, her valkyrie wings fluttering with satisfaction. "The artificial weather matrix has collapsed entirely. The summit's defense grid is blind to our radar signatures."

From this incredible height, the entire planet was laid bare. Looking back over the stern, one could see the curving expanse of the Grand Line on one side, and the calm, vast waters of the four seas stretching into the curvature of the horizon on the other.

Sirzechs's flagship pulled alongside, its obsidian hull reflecting the midday sun. The Devil King stood at the prow, nodding toward Luffy and Issei with quiet warrior approval. "The sky is ours. The gates of Pangaea Castle await."

Luffy walked to the Sunny's lion figurehead, his sandals slapping firmly against the wooden deck. His open red vest fluttered in the clean mountain breeze, his hands resting easily on his hips as his dark eyes locked onto the distant, glittering domes of Pangaea Castle.

"There it is," Luffy said, cracking his knuckles with quiet, lethal focus. "Let's go knock."
""",

    174: """
The panic that gripped the central plaza of Mary Geoise was unlike anything the World Nobles had experienced in eight centuries.

Saint Charlos, riding an automated motorized velvet palanquin, dropped his golden walking cane into the rose bushes, his round, pig-like face turning pale green with terror as his glass bubble helmet fogged up with frantic hyperventilation. "G-GUARDS! SLAVES! SHOOT THEM! EXECUTE THEM ALL!"

His father, Saint Rosward, scrambled backward into a marble fountain, his white satin robes soaking in water as he shrieked for Admiral assistance.

A regiment of two hundred Holy Knights—elite paladins of the World Nobles clad in polished gold plate armor and carrying halberds adorned with celestial crests—rushed forward to form a defensive wall across the grand courtyard.

"Halt, filthy intruders!" the Knight Commander bellowed, raising his golden broadsword. "You stand upon sacred ground! None may draw breath before the gods!"

Xenovia and Kiba stepped forward together, moving with the seamless grace of master duelists.

*FLASH-CLANG!*

Durandal swept forward in a wide arc of holy light that shattered sixty halberds in a single stroke, while Kiba's twin swords darted between the knights' defenses, disarming fifty swordsmen in a matter of seconds without taking a single mortal life.

Kiba sheathed his Holy-Demonic sword with a crisp, metallic snap, looking around the opulent courtyard with quiet disgust. "To think such beauty was built entirely on the blood and suffering of millions. The palaces of the Underworld are dark, but they do not hide behind lies like this."

Xenovia nodded firmly, resting the broad flat of Durandal against her shoulder. "A sanctuary built on cruelty is no sanctuary at all. It is merely a golden sepulcher waiting for judgment."

Luffy walked past a golden statue of an ancient king, his sandal kicking the marble pedestal and sending the gilded bust tumbling into the fountain with a loud splash. "Shishishi! Look at their shiny stuff! It's so brittle!"

Azazel drifted down on six black wings, tossing a small magical disruption sphere into the central communications tower. "There go their remote slave collar transmitters. No more cruel fireworks today, boys."

Scores of palace servants and conscripted workers, seeing the Holy Knights routed so easily, dropped their brooms and silver trays, fleeing into the open side gardens toward the safety of the allied ships.

Issei walked through the center of the shattered gates, his red dragon armor glowing with sovereign authority. "Your false paradise ends today, nobles. The era of your sacred ground is over."

The surviving Holy Knights fell back in disarray, scrambling toward the grand entrance of Pangaea Castle. Ahead lay the grand hallway leading into the heart of the stronghold, its walls hung with centuries of imperial portraits that were about to fall.
""",

    175: """
Deep beneath the castle, Hancock knelt beside a young Fishman girl who was trembling behind rusted iron bars, clutching a ragged doll to her chest.

Hancock gently reached through the bars, her touch soft, tender, and devoid of any royal pride. "Do not be afraid, little one. The monsters will never touch you again."

With a gentle flex of her fingers, Hancock channeled refined Ryuo into the rusted padlock. The steel tumblers disintegrated into grey dust, and the heavy cell door swung open. Hancock removed her own royal violet silk shawl, draping it gently around the girl's shivering shoulders.

The older slaves in the surrounding cells stared through the bars with wide, disbelieving eyes. They recognized the Pirate Empress, and more importantly, they saw that she was fighting with the same fierce, protective love that had once driven Fisher Tiger.

The subterranean labyrinth of Pangaea Castle stretched for miles beneath the foundations, a dark underbelly hidden beneath the gleaming white stone.

Sabo led the search teams deeper into the lower vaults, where ancient iron grates kept deep-sea prisoners submerged in stagnant brine. "Get the pry bars!" Sabo barked. "Jinbe, can you redirect the drainage pipes?!"

Jinbe placed both webbed palms against the stone wall, channeling Fishman Karate into the water pressure within the pipes. With a dull thud, the valve blew open, draining the fetid water away into the deep rock fissures.

Hancock watched as mothers were reunited with their stolen children, their weeping cries of relief echoing off the damp ceiling. She closed her eyes, remembering Fisher Tiger's bloodied hands and his dying words: "Do not hate humanity... love freedom."

A soft, warm tear slipped down the Pirate Empress's cheek, vanishing into the collar of her robes. "You did it, Tiger-san," she whispered to the shadows. "The sun has reached the deep."

Jinbe shattered the subterranean stone water conduits with a single palm thrust, allowing clean, sweet underground spring water to flood the parched holding cells. Slaves fell to their knees, drinking the fresh water and weeping tears of pure joy as their parched throats were soothed.

Sabo kicked open the double doors of the castle armory, motioning for the liberated men and women to step forward. "We have swords, rifles, and medical kits! Those who wish to fight, take up arms! Those who are weak or wounded, follow Jinbe toward the flying ships!"

Ivankov swept through the infirmary wing with his revolutionary doctors, administering hormone treatments to revitalize the severely starved captives, while Inazuma used his snip-snip powers to fashion sturdy stretchers from granite slabs.

An elderly Fishman veteran touched Jinbe's webbed hand with shaking fingers, tears streaming down his scarred face. "Is it true, Jinbe? Are we going home to the sun?"

Jinbe smiled with deep, boundless warmth, his broad hand gently clasping the old soldier's shoulder. "Yes, brother. We are going home."
""",

    176: """
The air inside the throne room grew thick with the choking stench of ancient corruption.

Black miasma oozed from the fissures in the marble floor like boiling tar, smelling of rotting sulfur and the decay of forgotten millennia. The Five Elders did not stand merely as political rulers; they were the living remnants of an ancient pact made during the Void Century, their mortal souls long ago replaced by the dark sorcery of the Empty Throne.

Rias Gremory stepped forward, her turquoise eyes narrowing as she analyzed the glowing demonic script beneath the Elders' feet. "These are forbidden bloodline seals from the pre-calamity era. Their physical forms are anchors for an external source of dark energy."

Saint Jaygarcia Saturn's voice resonated from the shadows, dry and hollow like dead leaves scraping against stone. "You speak of knowledge you cannot comprehend, devil child. We have guided the tides of humanity for eight hundred years. What is a single life, or a single kingdom, compared to the eternal preservation of world order?"

Saint Topman Warcury stepped into the center of the hall, his eyes dead and unblinking. "The ancient kingdom believed in equality. They believed all creatures deserved to share the light of the sun. But equality is chaos. Order requires a shepherd, and shepherds must cull the flock when the herd grows unruly."

Saint Shepherd Ju Peter's human guise twitched erratically, his jaw unhinging slightly to reveal rows of grinding needles beneath his skin. "You speak of freedom, Monkey D. Luffy. But what is freedom to a sheep? Without the World Government, humanity would devour itself in endless tribal wars. The Red Line is the iron shepherd that keeps the herd intact."

Saint Ethanbaron V. Nusjuro held his white-hilted nodachi horizontally before his face, his cold eyes reflecting the dark steel. "A world without kings is a world without order. Your so-called liberation is merely an invitation to anarchy. We were chosen by the void to rule forever."

Zoro spat onto the marble floor, his green haramaki shifting as his hand gripped Wado Ichimonji. "If you're so proud of your divine order, old man, why are you hiding behind the faces of dead men? Draw your steel and let's see which blade is truly holy."

Luffy took three slow, deliberate steps forward, his boots clicking against the marble tiles. The sheer density of his Conqueror's Haki flared outward in a golden-red dome, completely burning away the black miasma for twenty yards around him.

Beside him, Issei's Boosted Gear flared with brilliant emerald radiance, matching Luffy's spiritual pressure step for step. The twin auras of the future Pirate King and the Dragon Sovereign pushed back the darkness, illuminating the grand hall with blinding, defiant light.

"Your world order is garbage," Luffy said, his voice cold and immovable. "You kill people, you steal their homes, and you hide behind giant words. I'm going to kick your faces in."

The Five Elders let out a collective, demonic roar that shattered the remaining stained-glass windows, and the ancient beasts charged forward.
""",

    177: """
The clash of mythological beasts inside Pangaea Castle transformed the throne room into a living nightmare of stone and fire.

Saturn's horned spider form lunged across the shattered flagstones, its eight hairy legs stabbing downward like poisoned black spears. Where the tips struck the marble, concentrated corrosive acid hissed violently, melting foot-thick stone into bubbling green sludge.

Saint Shepherd Ju Peter's giant worm body tunneled directly through the reinforced granite foundations beneath the room, erupting beneath the Straw Hats' feet with a deafening roar of grinding circular teeth.

High in the vaulted dome, Saint Marcus Mars beat his charred firebird wings, raining curtains of red hellfire that threatened to incinerate the tapestries and the allied vanguard below.

Saint Ethanbaron V. Nusjuro galloped across the vertical walls on his skeletal horse legs, his cursed Shodai Kitetsu leaving trails of freezing frost that crystallized the air itself into lethal ice lances.

Saint Topman Warcury lowered his armored boar snout, his metallic tusks gleaming with impenetrable armament Haki as he charged directly through the central marble colonnade.

The physical shockwaves of the five Yokai moving at once collapsed three two-story colonnades, sending tons of decorated plaster and gilded stone raining down upon the throne room floor.

Saint Marcus Mars shrieked in an ear-splitting frequency, his firebird beak opening wide to vomit a continuous stream of dark crimson hellfire that scorched the ceiling murals to charcoal.

Sanji propelled himself through the falling debris, his Sky Walk kicking heavy blocks of falling marble directly toward Mars's eyes, forcing the avian beast to bank sharply into the rafters.

"Watch your head, ladies!" Sanji yelled toward Rias and Akeno. "The overgrown chicken is trying to drop the ceiling on us!"

Rias raised her hand, a sphere of Power of Destruction expanding above their heads to disintegrate the falling debris into crimson dust before it could touch anyone. "We are fine, Sanji-kun! Focus on the flanking attacks!"

Akeno joined Rias, summoning a curtain of golden holy lightning that formed a defensive lattice across the shattered ceiling, preventing Mars from circling back down. "You may rule the sky of the World Government, bird of sorrow," Akeno murmured softly, her eyes flashing violet, "but the heavens belong to the righteous."

Down on the flagstones, Kiba's Holy-Demonic swords clashed repeatedly with Nusjuro's cursed frost, the silver and black sparks showering across the room like falling stars. Every exchange of steel was a duel between mortal discipline and ancient corruption.

Sabo leaped into the upper rafters on plumes of orange flame, his pipe catching Mars's razor talons in midair. "You won't burn this room while we're standing, bird-brain! Fire Fist Dragon Claw!"

Inside Issei's mind, Ddraig's roar was a war drum. *[Partner! Do not engage in an endurance battle! Their flesh re-knits through dark ley lines connected to the Room of Flowers! You must strike their internal cores with pure Conqueror's Ryuo!]*

Issei flared his crimson dragon wings, his amber eyes burning with sovereign fire. "Kiba, Xenovia, Sanji, Zoro—take your targets! Don't let them swarm Luffy!"
""",

    178: """
The coordinated assault of the allied vanguard hit the demonic beasts with the precision of a master surgeon.

Zoro met Nusjuro's cursed blade in midair, his Three-Sword Style deflecting the freezing frost with black Conqueror's lightning. Beside Zoro, Kiba moved with blinding holy-demonic agility, his dual swords parrying the centaur's skeletal hooves and preventing Nusjuro from flanking the Straw Hat swordsman.

"You have fine form for an old horse!" Zoro taunted, his eyes blazing with the wolfish grin of the King of Hell. "Let's see how long your cursed edge lasts against my steel!"

Kiba darted between the centaur's flanks, leaving trails of golden holy light that singed the skeletal marrow. "He relies entirely on dark momentum, Zoro! Keep his blade tied to yours, and I'll shatter his stance!"

Zoro's breathing settled into the calm, rhythmic flow of Advanced Ryuo. He didn't just slash with his arms; he moved his entire body like an unyielding mountain, his three blades weaving an impenetrable web of black lightning that parried Nusjuro's cursed thrusts.

"You have no heart in your steel," Zoro declared coldly, his single eye piercing through Nusjuro's frozen mist. "A swordsman who cannot feel the pain of his blade is just an executioner swinging a dull axe. A sword is meant to protect life, or cut down tyranny. Your blade has only ever tasted the blood of defenseless slaves. It has grown cowardly, Nusjuro."

Zoro shifted his footing, his muscles coiling like steel springs as black Conqueror's lightning wrapped tightly around the edge of Wado Ichimonji. "And an executioner has no right to stand before the King of Hell!"

Kiba leaped off a shattered pillar, his dual swords flashing in a cross pattern that severed Nusjuro's left foreleg at the knee, causing the skeletal centaur to stumble and crash into a marble podium.

Across the courtyard, Sanji propelled himself fifty feet into the air with Sky Walk, his right leg glowing with the intense blue heat of Ifrit Jambe. "Diable Flanchet Strike!"

Sanji drove his flaming boot directly into Ju Peter's gaping worm throat, while Xenovia swung Durandal in a two-handed holy cross that severed the beast's upper jaw, sending the giant worm crashing into the rubble with an agonizing hiss.

Xenovia drove Durandal's point deep into Ju Peter's underbelly, pinning the giant worm's flesh to the bedrock while Sanji landed a flurry of hundred-pound fiery kicks across the demon's segmented throat.

Nearby, Jinbe and Koneko executed a flawless two-strike combination against Saturn's chitinous spider legs. Jinbe's Fishman Karate sent shockwaves vibrating through the monster's internal fluids, while Koneko leaped onto the creature's knee joint, driving pure Senjutsu through her iron knuckles to shatter the joint from within.

Saturn shrieked in furious agony, thrashing his broken legs as black blood pooled on the floor. "Insolent vermin! Our flesh is eternal!"

"Your flesh is rotting," Koneko retorted coldly, leaping back to Jinbe's side.
""",

    179: """
Saint Topman Warcury's boar charge tore through the last line of marble pillars, his metallic tusks pointed directly at Luffy and Issei.

"It is useless!" Warcury's demonic voice boomed from his armored snout. "My hide is impenetrable! No blade, no fist, and no dragon flame can pierce the armor of justice!"

Luffy and Issei didn't take a single step backward.

They stood side by side, their breathing synchronizing as the ambient air around their fists distorted with gravitational density.

Luffy channeled the deepest reservoir of Advanced Ryuo he had ever commanded, allowing the Haki to flow beyond his skin in a two-foot corona of black lightning. Issei activated the twelfth multiplier of the Boosted Gear, infusing Ddraig's primordial dragon flame directly into his Ryuo barrier.

Ddraig's ancient voice resonated in Issei's core: *[Conqueror's Haki is the weapon of true kings! A spirit that refuses to bend will always shatter the illusions of borrowed immortality! Flow the strike through his spirit, partner!]*

"GUM-GUM ELEPHANT IMPACT!"
"DRAGONIC SOVEREIGN OVER-CRUSH!"

The twin strikes met Warcury's tusks in midair with a deafening crack that shook the entire mountain.

The impact did not bounce off the metallic hide. Flowing Advanced Ryuo bypassed the outer defense completely, traveling directly into the internal cellular matrix of the demonic boar.

*SNAP-SHATTER!*

Warcury's legendary tusks detonated into thousands of brittle shards. The internal shockwave shattered the demon's jaw, ribs, and spinal cord in a single devastating burst, sending the five-ton beast hurtling backward through four reinforced stone walls, crashing into the outer courtyard rubble where it lay motionless, black blood pouring from its ruined snout.

Saint Topman Warcury struggled to rise from the rubble, his boar snout dripping black demonic blood onto the cracked marble. His broken tusks whistled with escaping void energy, the unholy regeneration sputtering like an engine without fuel.

"How... how can mortal strikes sever the sovereign's gift?!" Warcury wheezed, his four red eyes bulging in disbelieving horror.

Issei stepped forward, the azure dragon scales along his jaw glowing with blinding celestial heat. "Because your sovereign's gift is built on stolen life! When Conqueror's Haki strikes with the weight of true brotherhood, your borrowed darkness has nothing to cling to!"

Luffy grinned, wiping blood from his cheek with the back of his forearm. "You guys talk too much about being gods. Real gods don't hide behind giant walls and slave collars!"

The spiritual pressure radiating from Luffy and Issei doubled, their combined Conqueror's Haki sweeping across the throne room like a golden tidal wave that extinguished the remaining black summoning circles.

Saturn stared in absolute horror as the severed tusks dissolved into black smoke without regenerating. The myth of their immortality was dead.
""",

    180: """
The final collapse of the Five Elders was swift, ruthless, and complete.

In the courtyard, Zoro and Kiba executed a simultaneous crossing strike that severed Nusjuro's skeletal torso in two, leaving the elder's cursed sword clattering across the cobblestones. Sabo and Ace unleashed a roaring vortex of combined fire that brought Marcus Mars crashing into the fountain, his avian wings scorched to ash. Ju Peter lay buried under fifty tons of collapsed granite, sealed by Xenovia's holy light.

Across the shattered hall, the remaining Five Elders lay broken and dying, their demonic forms dissolving into wisps of black vapor that drifted toward the ceiling vents.

Saint Marcus Mars lay pinned under a fallen archway, his charred wings twitching weakly before his body disintegrated into grey ash. Saint Shepherd Ju Peter was sealed deep within the bedrock, his demonic aura completely extinguished by Xenovia's holy runes.

Saint Ethanbaron V. Nusjuro's severed torso crumbled into bone dust, leaving only the pristine, white-scabbarded Shodai Kitetsu lying upon the stone tiles.

Zoro walked over, picking up the legendary cursed blade by its hilt with a low, appreciative whistle. "A fine piece of craftsmanship, wasted on a corpse. I'll make sure it finds a worthy master in Wano."

On the shattered rear terrace, Saint Jaygarcia Saturn dragged his ruined spider body toward the balustrade, his yellow eyes wide with unadulterated terror.

"This is impossible..." Saturn wheezed, his venomous fangs trembling. "We are the celestial arbiters... We cannot be cast down by mortals..."

Issei Hyoudou descended from the sky like an executioner of kings.

*DRAGON SOVEREIGN GIGA-BLASTER!*

The beam of condensed azure dragon fire struck Saturn squarely in his horned chest. The sheer physical and spiritual force obliterated the demonic spider body, blasting Saturn clean over the edge of the ten-thousand-meter cliff. The elder's broken form plummeted into the deep waters of the sea far below, extinguished forever.

A heavy, solemn silence settled over the ruined throne room.

Zoro sheathed his swords with a quiet click. Sanji lit a fresh cigarette, blowing a ring of grey smoke into the clear air. Hancock, Sabo, and Jinbe emerged from the lower stairwell, leading thousands of liberated souls out into the sunlight.

Ahead of Luffy and Issei, at the end of the grand hall, the double doors leading to the secret Room of Flowers swung slowly open on ancient, rusted hinges. A chilling, otherworldly breeze drifted through the doorway, carrying the scent of white lilies and pure, absolute void.

Luffy adjusted his straw hat, looking at Issei with a calm, steady nod.

Together, they stepped across the threshold.
"""
}

if __name__ == '__main__':
    for ch in range(171, 181):
        base_text = full_build_part2_arc5.chapters[ch].strip()
        enrich_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + enrich_text
        
        # Check banned words
        for b in BANNED_WORDS:
            pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
            matches = list(re.finditer(pattern, full_text, re.I))
            if matches:
                raise ValueError(f"Ch {ch} contains banned word '{b}'!")
                
        write_chapter(ch, full_text)
    print("Arc 5 Part 2 (Chapters 171-180) written and enriched successfully!")
