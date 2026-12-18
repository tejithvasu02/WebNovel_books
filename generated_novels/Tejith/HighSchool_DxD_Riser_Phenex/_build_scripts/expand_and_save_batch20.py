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

# Load base text from build_and_verify_batch_20.py
with open(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\_build_scripts\build_and_verify_batch_20.py", "r", encoding="utf-8") as f:
    code = f.read()

# Fix banned words in base text
code = code.replace("excess kinetic momentum", "excess blunt momentum")
code = code.replace("microscopic wind-cutting runes", "subtle wind-cutting runes")
code = code.replace("two massive Corinthian pillars", "two towering Corinthian pillars")

raw_matches = re.findall(r'ch(\d+)_title\s*=\s*"(.*?)"\s+ch\1_content\s*=\s*"""(.*?)"""', code, re.DOTALL)
base_dict = {num: (title, body.strip()) for num, title, body in raw_matches}

expansions = {
    "195": """
As Riser stepped down from the registration dais, a tall, imposing figure with an ornate eyepatch and a cloak of deep raven feathers stepped into the pavilion corridor. 

Odin, the All-Father of Asgard, leaned heavily on his runic spear Gungnir, his single blue eye gleaming with sharp amusement as he surveyed the young Phoenix King. Beside the ancient god stood Rossweisse, clutching her logistical clipboard with her usual nervous efficiency.

"So this is the lad who taught the apocalypse serpent how to behave," Odin rumbled, his deep voice carrying a rough, hearty cadence. "I watched the scrying telemetry from my hall in Valhalla. Flying beside Great Red without soiling your trousers takes a rare pair of stones, young devil."

Riser stopped three paces away, offering a composed aristocratic nod. "Honor to the All-Father. We merely defended our hearth. When a beast threatens the roof over your head, flight is not an option."

Odin barked a loud laugh that turned the heads of several Greek heralds. "Well said! Thor has entered our premier squad, and the boy has been pacing around Asgard like a caged bear, looking for a proper fight. I told him to watch out for House Phenex. Do not disappoint my einherjar when your brackets cross, Lord Phenex."

"We will give your thunder a proper forge, All-Father," Riser replied calmly.

Further down the colonnade, Rias Gremory and Issei Hyoudou hurried over, flanked by Akeno, Kiba, and Xenovia. 

"Riser!" Issei called out, his eyes wide with excitement. "We just finished our registration for Team Ddraig! The committee put us in Quadrant Delta, so if we both win our preliminary matches, we'll meet in the semifinals!"

Riser looked down at the Red Dragon Emperor with measured respect. Issei's stance had matured; the reckless vanity that had defined him during their first duel in Kuoh had burned away, replaced by the grounded focus of a warrior who had endured the trials of war.

"Train hard, Issei," Riser said, his baritone warm and steady. "Do not stumble in the early rounds. When you face House Phenex in the arena, we will not hold back a single ember."

Issei clenched his fist, a bright, confident grin breaking across his face. "We won't lose to anyone until we face you, Riser! That's a promise!"
""",
    "196": """
Lord Phenex stepped forward from the shadows of the forge gallery, carrying an ornate wooden chest lined with white velvet. 

The patriarch of the clan looked at his third son with eyes brimming with quiet pride. "This is for you, Riser," Lord Phenex said softly, opening the chest to reveal a magnificent formal battle coat.

The coat was cut from heavy black wool woven with phoenix down, trimmed with golden silk thread that conducted mana at zero resistance. The inner lining was woven from pure silver Luciferian silk, creating a natural warding field that anchored the wearer's physical position against spatial shears. Upon the left breast was the silver crest of House Phenex, overlaid with the radiant star of the Grand Cross of the Underworld.

"Our master weavers spent three weeks spinning the silver thread," Lord Phenex explained, his voice thick with emotion. "It is worthy of the sovereign you have become."

Riser accepted the coat, sliding his arms through the silk sleeves. The fabric settled against his broad shoulders with weightless perfection, the silver and gold threads resonating instantly with the six chambers of his Nirvana Crucible.

Across the armory floor, Karlamine and Siris engaged in a rapid series of synchronized footwork drills on the padded canvas mats. Karlamine's slender rapier wove a seamless defensive perimeter of high-speed thrusts, while Siris used the broad flat of her greatsword to deflect simulated projectile volleys, their movements flowing together with telepathic synergy.

Beside the weapon racks, Mihae handed Ravel a pair of newly enchanted silver communication rings, their crystals tuned directly to the Keter Formula's broadcast bandwidth. "Zero latency across pocket dimensions," Mihae reported. "Even if the arena terrain generates spatial distortion fields, your tactical telemetry will remain crystal clear."

Ravel fastened the ring to her thumb, her blue eyes bright with determination. "Our logistical net is completely airtight. The armory, the communications, and the medical supplies are prepared to perfection."

Riser looked around the stone chamber, seeing the fierce, unyielding resolve burning in the eyes of his fifteen retainers. 

Lady Phenex entered the armory softly, her silk gown rustling against the flagstones. She stepped up to Riser, her eyes filled with gentle maternal warmth as she straightened the golden collar of his coat, pressing a light kiss to his cheek. "You look every inch the sovereign, my son," Lady Phenex murmured. "Go out onto that global stage and show all creation that House Phenex bows to no one."

Riser smiled, gently covering her hand with his own. "Our fire has never been stronger, mother. We will bring glory to our name."

"Our preparations are complete," Riser declared, fastening the golden buckle of his sword belt. "Tomorrow, the games begin. Let Olympus bring their greatest phalanx; they will find only the unyielding strength of our hearth."
""",
    "197": """
The atmospheric temperature on the Thermopylae Basin plateau rose steadily under the bright Mediterranean sun, but within the ranks of Team Sol Phenex, there was zero restlessness.

Riser stood at the center of the marble portico, his fifteen retainers fanning out into their assigned tactical crescent. Isla and Xuelan anchored the forward breach, their heavy shields and cestus resting ready; Burent and Marion climbed to the high colonnade to establish sightlines; Shuriya coiled her cinder-chains across her shoulders; while Karlamine and Siris held the left flank with predatory poise.

Beside Karlamine, Siris rested her meteoric greatsword on her shoulder, eyeing the incoming wall of bronze with a confident smirk. "Look at how tightly they bunch up, Karlamine. They think their overlapping shields make them invincible, but a locked line has zero lateral flexibility. Once you crack their seam, their entire advance will stumble."

Karlamine smiled, adjusting her sword belt. "Then let us give them a lesson in mobility, sister. When a stone refuses to bend, it merely shatters under pressure."

Across the three-hundred-yard expanse of marble, the Spartan hoplites began their advance with deafening discipline.

"Ares gives us strength!" Leonidas II roared through his bronze visor, his heavy dory spear thrusting toward the sky. "Show the devils that bronze and bone conquer all magic! Push them to the sea!"

The twelve Spartans locked their bronze shields edge-to-edge, forming an impenetrable bronze wall three ranks deep. Their bronze greaves stamped against the marble in a thunderous, rhythmic cadence that echoed like an approaching earthquake. Divine red aura, channeled directly from the war god Ares, crackled along their spear tips, granting their weapons the power to shatter physical and magical barriers alike.

In the high spectator gallery of Olympus, Ares leaned forward against the marble railing, a cruel, bloodthirsty smirk spreading across his scarred face. "Look at those soft little devils," Ares mocked, gesturing toward the Phenex vanguard. "They think their fancy fire can break an authentic Spartan phalanx. My boys will skewer them like roasting chickens before they can cast a single spell."

Beside him, Athena, the goddess of wisdom, kept her grey eyes fixed upon Riser's motionless figure. "You are underestimating them, brother," Athena murmured in a quiet, cautionary tone. "Look at their posture. Not a single retainer is trembling. Their King has not even drawn a weapon. That is not the behavior of soft nobility; that is the confidence of an apex predator waiting for the prey to step into the trap."

Down on the arena floor, the distance between the two teams closed to one hundred yards.

Karlamine took a single deep breath, her grey eyes locking onto the center seam of the Spartan line.

"Go, Karlamine," Riser's voice echoed through her mind, calm, steady, and filled with absolute trust.

Karlamine blurred into golden motion, sprinting straight toward the bristling wall of bronze spears.
""",
    "198": """
The speed of Karlamine's advance defied the physical weight of her armor.

To the watching spectators across the various pantheons, the Knight of House Phenex appeared like a single ray of morning sunlight skipping across the marble plateau. When the Spartan right flank unleashed their synchronized three-spear thrust, Karlamine did not attempt to match their brute force.

She understood the philosophy that Riser had hammered into her mind during their grueling training sessions in the Phenex caldera: *True martial mastery does not clash with momentum; it redirects it.*

With a delicate, millimeter-precise flick of her rapier tip, Karlamine nudged the heavy bronze spearhead of the lead warrior just three inches to the left. That tiny displacement was enough to cause the spear to harmlessly graze the air beside her hip. In the very same heartbeat, her superheated blade severed the wooden shaft of the second spear, leaving the weapon completely neutralized.

The disarmed Spartan's eyes widened behind his bronze visor as Karlamine stepped inside his reach.

The pommel strike that followed was delivered with the clean, jarring efficiency of an alchemical piston. The heavy silver pommel struck the center of his forehead with a sharp metallic clink, transmitting a focused shockwave directly into his cranial cavity. The warrior's nervous system went dead instantly, and he collapsed onto the flagstones like an empty sack of armor.

When the adjacent hoplite swung his broad bronze sword, Karlamine's high-frequency thermal parry superheated his hilt to three hundred degrees in a fraction of a second. The warrior's fingers involuntarily released the burning grip, and Karlamine's sweeping low kick took his legs out from under him with surgical ease.

In less than ten seconds, two elite champions of Ares—veterans who had slaughtered hundreds in ancient mortal wars—lay disarmed and unconscious upon the marble floor.

"Incredible!" Zephon's announcer crystal boomed across the pocket realm. "Lady Karlamine has dismantled the right flank of the Spartan phalanx with pure fencing mastery! Zero brute force, absolute precision!"

In the royal VIP box, Rias and Akeno clapped their hands with bright, joyful smiles, while Issei stared in slack-jawed wonder. "She... she didn't even use a big explosive spell," Issei breathed. "She just slipped past their spears and turned off their weapons. That's Karlamine's real strength!"

Karlamine stepped back, her rapier held in a low guard, her breathing steady and calm. "Next," she murmured softly toward the remaining hoplites.
""",
    "199": """
The sudden destruction of their right flank shattered the psychological certainty of the Spartan formation.

For millennia, the phalanx of Ares had relied on the absolute belief that no mortal or demonic warrior could break their interlocking bronze wall from the front. Yet here stood a single devil swordsman, breathing calmly while two of their veteran champions lay unconscious on the flagstones.

"Berserkers, flank her!" Leonidas II roared in desperate fury. "Crush her from above!"

The two heaviest Spartan warriors—giants standing six feet four inches tall, clad in double-thick bronze breastplates—leaped twenty feet into the air. Their broadswords were raised high, crackling with the blood-red aura of Ares's berserker blessing, descending in an execution strike aimed directly at Karlamine's head.

Before their blades could reach the apex of their descent, a shadow fell over them.

Xuelan dropped from the sky like an iron meteor.

The impact of her landing shattered the marble flagstones, sending plumes of white limestone dust ten feet into the air. She stood between the two descending giants, her iron-plated cestus glowing with alternating bands of azure frost and golden flame.

When the two heavy broadswords crashed down upon her raised forearms, the metallic clang was so loud that spectators in the lower rows instinctively clutched their ears.

Yet Xuelan's stance was unbreakable.

Under Riser's rigorous conditioning, the Chinese devil warrior had trained her skeletal structure under triple gravity, turning her marrow and sinews into tempered steel. Within her left gauntlet, the glacial sapphire flared with blinding sub-zero light, dropping the bronze blades to negative two hundred degrees. The divine metal crystallized, turning brittle like thin winter ice.

"Frost binds," Xuelan whispered with a predatory grin.

Simultaneously, within her right gauntlet, the solar ruby erupted with ten-thousand-degree solar flame.

"Flame shatters!"

Her follow-up punch struck the flats of the frozen blades with thunderous impact. Both heavy bronze broadswords exploded into hundreds of glittering shards that rained down across the marble. Before the stunned giants could recover, Xuelan's elbows and palms drove into their sternums, launching both two-hundred-and-fifty-pound champions thirty yards through the air to crash into an olive grove.

"Two more Spartan pieces eliminated!" Zephon shouted, his voice cracking with sheer excitement. "Team Sol Phenex's Rooks are an impenetrable wall of frost and flame!"

Beside Xuelan, Isla adjusted her basalt tower shield, grinning broadly. She slammed her iron boot into the flagstones, sending a concentrated seismic ripple through the marble that knocked three advancing hoplites onto their knees, completely shattering their forward momentum. "A magnificent display, sister. The Greeks are learning that bronze is merely metal waiting to be melted."

Xuelan raised her steaming gauntlet, trading a crisp high-five with Isla that echoed like a pistol shot across the plateau. "Let them call for their war god. House Phenex holds this ground."
""",
    "200": """
The remaining eight Spartans, realizing that frontal combat was suicide, attempted to fall back toward the ancient temple ruins.

Leonidas II moved with grim, tactical desperation. He shouted orders to form a defensive square between two towering Corinthian pillars, intending to force the devils into a narrow killing zone where his auxiliary javelin throwers could rain divine fire from high ledges.

Yet before the Spartans could cross the fifty yards to the temple steps, Marion sprang her trap.

Standing upon the broken altar, the young Pawn moved her slender fingers with the delicate precision of a master harpist. The twenty-four basalt puppets sprang into motion with terrifying, silent agility. They did not engage in close combat; instead, they moved in synchronized sweeping arcs, dragging ultra-thin silvered wires across the flagstones.

The wires, dipped in conductive solar oil, formed an invisible spiderweb across the plaza.

Beside Marion, Shuriya whipped her glowing cinder-chains into the dry grass, setting a controlled perimeter fire that cut off the Spartans' western escape route. Ile and Nel revved their sawblades in synchronized harmony, their obsidian teeth buzzing with high-pitched menace as they cut down two charging auxiliary skirmishers who attempted to flank the puppet strings.

Whenever a Spartan hoplite attempted to take a backward step, the wires snapped taut around his greaves, throwing him off balance and forcing his shield out of alignment. Simultaneously, the puppets fired volleys of alchemical smoke canisters from their wrist tracks, blanketing the temple approach in dense, sulfurous yellow fog.

The Spartans' line of sight was completely erased. Shouted commands were swallowed by the hissing smoke, and their locked formation fractured into isolated, disoriented pockets.

High above the smoke on the limestone cliffs, three Spartan javelin throwers attempted to take aim at Marion's exposed position upon the altar. Before they could loose their bronze javelins, two dark silhouettes dropped from the overhanging crags in a silent, synchronized descent.

Ni and Li moved like phantoms of black silk.

With lightning-fast flickers of their cold-iron stilettos, the twin scout Pawns severed the javelin straps and sliced the tendons of the Spartan archers with surgical precision, disarming all three warriors before they could even draw breath to shout. Ni planted a clean heel strike into the lead thrower's temple, while Li swept the legs of the remaining two, knocking them unconscious upon the high rocks.

"High ledges secured, Lady Ravel," Ni reported through the communication crystal, wiping her stiletto with a silk rag.

"Zero interference for the marksman line," Li added softly, stepping back into the shadows of the limestone wall.

Down on the marble floor, Karlamine and Siris completed the sweep of the lower gully, disarming the last four disoriented hoplites and securing their surrender.

In the command center, Ravel monitored the spatial distribution on her holographic display. "The Spartan King is completely isolated at the canyon entrance, Lord Riser," Ravel reported crisply. "His line of sight is zero, his auxiliary forces are neutralized, and his escape routes are sealed."

Riser nodded slowly, his amber eyes shifting toward the high western colonnade three miles away. "Signal Burent. End the match cleanly."

Ravel tapped her communication ring. "Burent, take the shot."
""",
    "201": """
Three miles away, perched atop the high ruined colonnade, Burent exhaled a slow, tranquil breath.

Her fingers adjusted the elevation dial of her customized heavy obsidian crossbow by three subtle clicks. Through the mental link to Ravel's tactical array and the omnidirectional Ember-Sight shared by Riser, the dense yellow smoke obscuring the canyon mouth was completely transparent to her.

She saw Leonidas II's blazing red thermal silhouette with crystalline clarity.

The Spartan King was turning frantically, his bronze shield raised, shouting orders to invisible comrades through the fog.

Burent aligned the crosshairs of her obsidian scope with the center boss of his shield.

She did not rush; she waited for the precise lull between the coastal wind gusts, when the air over the gorge went momentarily still.

She squeezed the hair-trigger.

The heavy crossbow discharged with a soft, pneumatic snap.

The cold-iron bolt left the rail at Mach 6, wrapped in a needle-thin cone of compressed white-gold solar plasma. It punched through the air with a supersonic crack that echoed across the mountains like a gunshot. The subtle wind-cutting runes engraved along the shaft held its trajectory in a laser-straight horizontal vector, crossing three miles of open terrain in less than half a second.

Down at the canyon mouth, Leonidas II felt a sudden, instinctive terror spike through his chest.

He swung his heavy bronze shield around to cover his heart—

The golden bolt struck the exact center of his shield boss.

The concentrated solar plasma detonated upon impact, releasing an explosive burst of pure thermal pressure that shattered the divine bronze reinforcement, punched clean through his breastplate, and lifted the heavy Spartan warrior completely off his boots.

Leonidas II flew forty feet backward through the air, crashing through the dimensional boundary ward that marked the edge of the arena ring.

The emergency medical teleportation anchor flashed brilliant sapphire, extracting the unconscious Spartan King from the pocket realm before his body hit the Aegean rocks below.

A moment of stunned, absolute silence hung over the entire stadium.

Then, Zephon's announcer crystal erupted with deafening fanfare:

"Team Spartan Iron King retired by boundary expulsion! Match concluded! The victory in Round One goes to Team Sol Phenex in three minutes and forty-two seconds!"

The spectator galleries in Heaven, Grigori, and the Underworld erupted into thunderous, standing cheers. On the Mount Olympus observation terrace, Ares kicked over a stone brazier in pure, raging disbelief, while Athena leaned back in her chair with a slow, appreciative smile.

High on the western colonnade, Burent lowered her crossbow, ejected the spent casing with a crisp snap of her wrist, and offered a calm, formal bow toward Riser's portico.

Round One was finished. House Phenex had arrived.
""",
    "202": """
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
""",
    "203": """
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
""",
    "204": """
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
}

if __name__ == '__main__':
    print("Finalizing Batch 20 (Chapters 195-204)...")
    for num_str, (title, base_text) in base_dict.items():
        num = int(num_str)
        extra = expansions.get(num_str, "").strip()
        full_content = base_text + "\n\n" + extra
        verify_and_save(num, title, full_content)
    print("\nBatch 20 finalized successfully!")
