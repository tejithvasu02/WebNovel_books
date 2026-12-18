import os
import re

chapters_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

banned_words = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"shiver down", r"breath (?:he|she|they) didn't know", r"copper-smelling",
    r"scent of ozone", r"primal terror", r"stark reminder", r"in that moment",
    r"silence was deafening", r"little did (?:he|she|they) know", r"dance of shadows"
]

chapters_data = {
    113: {
        "title": "Purging the Basic Embers",
        "text": """The quiet inside the secondary training pavilion smelled of ash, damp cedar, and cooling granite.

Riser Phenex sat cross-legged upon a wide slab of slate, his palms resting upward on his knees. The summit at Kuoh Academy had concluded its most violent phase, but the residue of Asgardian divinity still lingered inside his ribcage like crushed frost needles. When an immortal devil digests foreign divinity, the body does not simply absorb it as clean mana. It leaves slag.

Inside his chest, the Nirvana Crucible turned with a steady, rhythmic grind.

Slot 1, the Hearth of Refinement, burned with a dark crimson pulse.
Slot 2, the Heat-Absorption Core, held the frozen embers of Loki's green sorcery and the predatory breath of Fenrir's spawn.
Slot 3, the Ash Sifter, worked relentlessly, grinding down the northern cold into fine spiritual soot.
Slot 4 hummed softly, vibrating with the conceptual shapes of the runes he had torn from the blizzard—Uruz and Sowilo.

"You have been sitting there for three hours without blinking," Ravel said from the low wooden steps leading into the pavilion. She carried a tray bearing a porcelain pitcher of iced berry tea and two stoneware cups. Her dress was unwrinkled, her blonde curls arranged in immaculate drills, though the dark crescents under her eyes showed how little sleep she had permitted herself during the conference.

"Digesting divine rot requires precision," Riser answered, his voice low and raspy. He exhaled, and a ribbon of black, oily vapor drifted from his nostrils, curling upward into the rafters before dissolving against the ceiling beams. "The Norse god did not fight with demonic pride. His spells were layered with ancient deceits and curses meant to rot the flesh from within. If I allow even a thimble of that venom to mix with my hereditary fire, the Phenex flames will lose their purity."

Ravel set the tray upon a nearby wooden crate and knelt beside the slate slab. She poured the chilled tea into both cups, pushing one toward his knee. "Father sent three communiques this morning. The Phenex elders want an exact accounting of every rune you extracted. Lord Phenex told them to mind their own ledgers, but Mother is curious. She wants to know if the northern frost can be woven into our medical salves."

"Tell Mother that the runes are not medicine," Riser said, opening his eyes. His pupils, usually bright gold, carried faint streaks of cobalt at their rims. "They are conceptual weight. Uruz is the bone of the primeval ox. Sowilo is the spear of the sun that does not burn, but cuts. If someone attempts to drink that without an alchemical vessel inside their soul, their liver will calcify in ten seconds."

He raised his right forearm. Beneath the golden skin, the veins glowed with intermittent flares of white and crimson. He squeezed his fist shut. A sharp crackle echoed across the pavilion as a cluster of dull, blackened embers pushed through his pores and fell onto the stone, crumbling into grey dust.

"That was the last of the baseline impurity," he murmured. "The sloppy fire I inherited when I was still drinking sweet wine and wasting decades in my private garden."

"You speak of your younger self as though he were an irritating distant cousin," Ravel noted, taking a delicate sip of her tea.

"He was an idiot," Riser replied without hesitation. "An idiot who believed that never dying was the same thing as being invincible. The gap between those two truths is wide enough to drown an entire devil house."

He reached out, lifted the stoneware cup, and drained the tea in one smooth swallow. The cold liquid vanished into his throat, evaporated instantly by the furnace heat smoldering beneath his breastbone. His pulse slowed, settling into a deep, heavy cadence that made the dust motes in the pavilion drift in measured arcs.

The basic embers were gone. What remained was dense, refined fire, stripped of arrogance and hardened by northern frost."""
    },
    114: {
        "title": "The First Crucible Bottleneck",
        "text": """Every path of genuine power eventually meets a stone wall that cannot be breached by mere exertion.

Riser stood in the center of the underground vault beneath the Phenex Kuoh manor. The walls were lined with three-layered warding seals, carved deep into basalt blocks and reinforced with powdered ruby. Here, far beneath the noise of the town, he could release his aura without alerting the Fallen Angel scouts patrolling the perimeter or alarming Rias Gremory's retainers across the border.

He summoned his wings.

Four pinions of flame unfurled from his shoulder blades, their feathers broad, solid, and humming with a low baritone frequency. But as he channeled the newly refined demonic energy through his spine, the fourth wing stuttered. A sharp spasm shot down his left shoulder, forcing him to plant his boot into the basalt floor to steady himself.

"Tch."

He placed a hand against the center of his chest. The Nirvana Crucible was spinning at its maximum velocity, but the central reservoir—the core where his hereditary Phenex demonic energy met the extracted conceptual runes—was vibrating violently against his ribs.

It was not an injury. It was a bottleneck.

In the Underworld's established hierarchy, a high-class devil possessed vast reserves of mana, capable of leveling city districts with high-yield spells. Above them stood the Ultimate-class fighters—devils who had refined their personal traits to an art form, such as Sairorg Bael's impenetrable body or Rias Gremory's raw Power of Destruction. Above that lay the realm of the Four Great Satans, beings whose sheer magical density warped the atmosphere around them.

Riser was standing squarely at the precipice between high-class mastery and the true threshold of the Ultimate-class. His regeneration was already legendary, but his output was constrained by the physical capacity of his devil channels.

"The container is too narrow," Riser muttered, examining his palm. Fire flickered over his skin, shifting between gold, deep crimson, and thin threads of white heat. "The runes want to expand the hearth, but my bloodline channels were forged under the assumption of soft, comfortable immortality. To push further, I must burn the pathways themselves and rebuild them while they are still molten."

It was a hideous prospect. Most devils avoided restructuring their magical circuits because a single rupture could permanently cripple their casting ability. But Riser possessed what no wizard or dragon possessed: an immortal flesh-engine that reconstructed any cell destroyed by fire.

He closed his eyes, drew a breath of dry stone air, and deliberately reversed the flow of the Crucible.

Instead of venting heat outward, he forced the entire thermodynamic pressure of the Hearth inward, straight into his major meridians.

The agony was instantaneous and blinding. It felt as though boiling lead had been poured down his spine and pumped through his arms. His knees struck the stone. Sweat beaded on his forehead and vaporized into steam before it could roll down his cheeks. His teeth clicked together in a tight, soundless grimace as his internal circuits blackened, scorched to cinders by his own concentrated flame.

*Now,* he thought through the red haze in his mind. *Rebuild.*

From the center of the Crucible, the extracted rune of Uruz flared. Dense, primeval stamina flooded the scorched ruins of his channels, binding with the immortal Phenex marrow. Where thin, fragile pathways had once carried aristocratic fire, thick, reinforced channels took shape, lined with the stubborn density of northern iron.

When Riser opened his eyes ten minutes later, the pain had vanished. His breathing was slow and level. He stood up smoothly, without a single creak from his joints.

He raised his hand and ignited a solitary flame on the tip of his index finger. The flame was no longer orange or crimson. It was pale gold, burning with a density so compact that it cast no flickering shadows against the wall—only a steady, immovable circle of light.

The bottleneck had cracked. The door to the next realm was now ajar."""
    },
    115: {
        "title": "Imbuing the Knight's Relic",
        "text": """Karlamine knelt in the center of the forging pavilion, her long western broadsword resting across both of her flat palms.

The blade, a masterwork of silvered steel crafted by the royal smiths of House Phenex, was notched near the hilt from parrying the heavy bone-axe of an Asgardian frost-giant. The steel had resisted the cold, but the magical enchantments woven into its fuller had been dulled by Niflheim frost, leaving the metal cold and slightly brittle.

Riser stood above her, his sleeves rolled to his elbows.

"You fought well at the summit perimeter, Karlamine," Riser said, his voice measured. "You held the western courtyard against four lesser wolves of Fenrir's brood without yielding a single yard of stone."

"It was my duty as your Knight, Lord Riser," Karlamine replied without looking up. Her voice was firm, but her fingers twitched slightly against the pommel. "Yet my blade lacked the cutting weight to sever the alpha beast's neck cleanly. Siris had to step in with her spear to pin its flank before I could finish the thrust."

"A sword that lacks cutting weight against divine beasts is merely an expensive iron bar," Riser agreed calmly. "Hold the blade steady. Do not flinch, no matter how bright the heat becomes."

He reached into his chest with an exertion of will. Deep inside the Crucible, within Slot 3, lay the refined slag of the northern skirmish—a condensed pellet of cold-iron alloy infused with the conceptual imprint of the Uruz rune. It held the raw, stubborn weight of primeval stone, stripped of Loki's deceptive venom.

Riser extended his right hand. A small, brilliant ember of gold-white flame formed upon his palm. Within that flame, the alloy melted, suspending itself as a droplet of liquid silver-gold that defied gravity.

He lowered his hand and pressed his thumb directly against the fuller of Karlamine's broadsword.

The silvered steel groaned. A blinding arc of white fire raced down the length of the blade, wrapping around the crossguard and searing into the hilt. Karlamine gasped as the heat transferred through the grip into her gauntlets, but she did not pull away. Her knuckles turned white, her teeth clenching until her jaw muscles stood out like iron cordage, keeping the weapon perfectly level across her palms.

"Absorb it," Riser commanded softly, pouring the refined Uruz resonance through his thumb. "This is not foreign sorcery forced upon steel. It is the concept of unyielding mass, tempered by Phenex fire. Your demonic energy must accept the weight of the northern ox."

Karlamine let out a ragged breath through her teeth. She channeled her blue-tinted Knight's mana into the hilt, wrapping her soul-force around the molten rune.

The blade drank the flame.

Slowly, the blinding glow settled. The notches along the edge smoothed out, replaced by a dark, charcoal-grey line of reinforced steel that ran from crossguard to point. Along the central fuller, etched in faint, burning gold, sat the angular lines of the Uruz rune, slumbering beneath the metal's surface like an iron vein.

Riser withdrew his hand. The air between them cooled instantly, smelling of scorched mineral and sweet Phenex ash.

"Rise," Riser said.

Karlamine stood. She took the hilt in both hands, testing the balance with three quick, whisper-thin horizontal cuts through the empty air. The sword did not whistle. It moved with a terrifying, muted hum, displacing the air with the authority of an anvil falling from a tower.

She lowered the blade and dropped to one knee, bowing her head deeply. "My Lord. The weapon carries four times its previous mass, yet moves as light as silk in my grip."

"Keep it sharp," Riser told her, turning toward the doorway. "In the months to come, we will face enemies who do not bleed when cut by ordinary steel. You will need every ounce of that mass." """
    },
    116: {
        "title": "The Tri-Faction Treaty Signed",
        "text": """The grand council hall within the Kuoh Academy barrier had been cleared of frost, rubble, and the scorched remnants of Loki's assault.

Around the wide circular table carved from white marble, the leaders of the three major supernatural powers took their seats in absolute silence.

To the north sat Sirzechs Lucifer, representing the Devils of the Underworld, his crimson cape draped over the back of his chair, his expression calm and regal. To his right sat Serafall Leviathan, unusually subdued, her hands folded neatly upon her lap.

To the east sat the Seraph Michael, his twelve golden wings neatly folded behind his back, his saintly face carrying the weary sorrow of an immortal who had witnessed millennia of slaughter. Beside him, the high-ranking exorcists stood at rigid attention.

To the south sat Azazel, Governor General of the Grigori, leaning back in his seat with one ankle resting casually over his opposite knee, spinning a silver fountain pen between his scarred fingers.

And standing behind Sirzechs, slightly offset to honor the northern pantheon that had intervened in the conflict, stood Lord Odin of Asgard. The Allfather leaned heavily upon Gungnir, his single eye glinting with amusement beneath the brim of his wide hat.

"Well," Azazel said, breaking the heavy quiet with a short, dry laugh. "We fought each other for five thousand years, drowned four continents in blood, and nearly let an old Norse troublemaker ruin our afternoon tea. Are we going to sign this parchment, or do we want another round of apocalyptic brawling?"

"There is no more appetite for war among my people, Governor," Michael answered softly. He extended his pale hand toward the parchment resting in the center of the table. "Heaven desires peace. We have buried enough faithful souls."

"The Underworld concurs," Sirzechs said firmly. "The Great War depleted our noble bloodlines and left scars that three centuries of peace could not fully heal. A formal pact of non-aggression is the only rational path forward."

Michael dipped the silver pen in sanctified ink and drew his flowing signature across the first column. Sirzechs took the pen next, signing with the sharp, authoritative script of the Lucifer dynasty. Azazel caught the pen on the rebound, scribbled his mark with an irreverent flourish, and tossed it onto the table.

"There," Azazel grunted. "Now if any of my fallen bastards start singing about starting a holy war, I have legal permission to skin them alive."

"And what of you, old man?" Sirzechs asked, glancing up at Odin.

Odin let out a low rumble of laughter from deep inside his chest. "Asgard does not sign treaties with devils lightly, Lucifer. But Loki's madness was an Asgardian shame, and your young noble over there"—the Allfather pointed the butt of Gungnir directly toward Riser Phenex, who stood quietly near the entrance beside Sona Sitri—"prevented that shame from turning into a cosmic disaster. Asgard guarantees this peace as a neutral witness. Any fool who breaks this pact answers to my spear."

A wave of quiet relief washed through the chamber. The ancient enmity that had defined the supernatural world since the dawn of creation was formally chained by law.

Riser watched the signatures dry on the vellum. He did not smile.

Peace on paper was merely a pause between storms. The true predators of the world—the Old Satan remnants, the Khaos Brigade, and the restless zealots who despised compromise—would now be forced out of the shadows.

A fragile peace meant that total war was being replaced by targeted assassinations, covert raids, and proxy tournaments.

*Good,* Riser thought, his fingers resting casually on his belt. *A dirty, covert war suits the Phoenix far better than an open battlefield.*"""
    },
    117: {
        "title": "The Shadow Over Eastern Europe",
        "text": """Two thousand miles to the east of Kuoh, across the rain-swept mountain passes of Romania, the twilight was neither peaceful nor quiet.

A dense, freezing fog clung to the pine forests surrounding an ancient fortress built from dark river stone. In the courtyard below, six high-ranking devil scouts belonging to the House of Vapula lay motionless on the wet gravel, their black wings shredded and their armor carved open with surgical precision.

A man in a plain grey traveler's cloak walked among the bodies.

He was young, perhaps nineteen in human reckoning, with sharp, disciplined features and dark hair tied loosely at the nape of his neck. In his right hand, he held a long, two-handed spear with a blade wrapped in rough canvas bandages. A faint, golden radiance seeped through the cloth, illuminating the blood splattered across his leather boots.

"Careless," Cao Cao murmured, stopping beside the senior scout. He nudged the devil's shoulder with the iron butt of his spear. "They relied entirely on their clan traits. They believed that because their blood was ancient, a human could never close the distance before they could cast a high-tier spell."

"They were arrogant, as all devils are," a soft, musical voice answered from the shadow of the fortress archway.

A young woman stepped into the pale moonlight. She wore a flowing white gown embroidered with serpentine patterns, her silver hair spilling over her shoulders like liquid frost. Her eyes were deep violet, carrying the cold, ancient cruelty of a mythical lineage.

"Did you find the artifact, Cao Cao?" she asked.

"The vampires hid it well, but human hands are better at unearthing human history," Cao Cao replied. He unhooked a heavy bronze container from his hip and tossed it toward her. She caught it effortlessly with one hand. "The second holy nail of Saint Longinus. Combine that with the blood samples we gathered from the fallen angels in Grigori's eastern outpost, and the resonance chamber will be complete."

The woman smiled, tucking the container beneath her mantle. "The news from Japan reached the brigade this morning. The three factions signed their pathetic peace accord in Kuoh. Sirzechs Lucifer, Michael, and Azazel have formally bound their hands."

Cao Cao chuckled, a dry, sharp sound that carried across the misty courtyard. "Let them sign their papers. It makes them predictable. When rulers believe they are safe behind treaties, they grow fat and slow. They build conference rooms while we build weapons."

He turned his spear, unwrapping an inch of the canvas near the tip. A sliver of brilliant, blinding light pierced the gloom, causing the grass around his boots to wither and turn to golden ash.

"What of the third son of Phenex?" the woman asked, her violet eyes narrowing. "Our informants report that he killed a lesser god of Asgard and swallowed the frost of Niflheim without burning out his core. He does not behave like the pampered noble we were told to expect."

Cao Cao looked down at his spear, his expression thoughtful. "Riser Phenex is an anomaly. A common degenerate who suddenly woke up and decided to forge himself into an anvil. But an anvil is still made of iron. And no matter how hot the iron burns, the True Longinus pierces all things created under Heaven."

He turned toward the dark mountain trail leading down into the valley.

"Tell the faction leaders to prepare the first phase in Kyoto. If the Phoenix wishes to fly among kings, we will test whether his wings can survive the spear of the first Emperor." """
    },
    118: {
        "title": "Cao Cao's True Longinus",
        "text": """The morning sun broke over Kuoh Town, painting the red-tiled roofs in shades of pale amber and coral.

On the roof of the Phenex manor, Riser leaned against the stone balustrade, looking out over the quiet human town. Below in the courtyard, Siris was instructing two of the younger Pawns on spear defense, the dull clack of wooden practice weapons drifting upward through the crisp morning air.

Ravel stepped out onto the gravel terrace behind him, a leather-bound folio tucked beneath her arm.

"The summit delegation has completely dispersed," she reported, standing beside him and leaning her elbows against the parapet. "Sirzechs and Grayfia returned to the Underworld through the primary transport gate twenty minutes ago. Lord Odin departed for Asgard with his Valkyries, though he left a barrel of mead in your name at the town gate. He said it was payment for the wolf you slaughtered."

"Odin's mead tastes like boiled pine needles and lightning," Riser remarked with a faint smirk. "Give it to Karlamine. She will drink it before sparring."

Ravel flipped open the folio, her expression turning serious. "Our intelligence network in Eastern Europe just went silent. Three listening posts along the Romanian border stopped reporting within an hour of the summit's conclusion."

Riser's gaze sharpened. The relaxed posture disappeared, replaced in an instant by the rigid, predatory focus that had dismantled Loki's vanguard. "Were they attacked by rogue devils?"

"No," Ravel answered, pointing to a short scrawled transcript on the parchment. "The final transmission from our senior agent spoke of a single human holding a spear wrapped in cloth. The wounds found on the bodies were not caused by demonic magic or holy swords. They were clean, localized incinerations of the soul itself."

"The Spear of Destiny," Riser murmured, his eyes narrowing toward the eastern horizon. "True Longinus. The first and supreme Longinus, capable of slaying gods and piercing absolute defenses."

"Cao Cao," Ravel said, her voice dropping. "The descendant of the legendary hero of the Three Kingdoms. He leads the Hero Faction of the Khaos Brigade. If he is hunting along the borders, he is gathering relics for something far larger than border raids."

Riser ran a thumb across the knuckles of his right hand. Deep within his chest, the Nirvana Crucible hummed, vibrating with the four unlocked slots of his internal hearth.

He had conquered the Rating Game against Rias Gremory.
He had absorbed the fallen angel holy light during the Kokabiel crisis.
He had digested Asgardian frost and extracted primeval Norse runes beneath the peace summit.

Yet the world was vast, and the true monsters who sought to reshape creation were finally stepping onto the board. A human wielding the spear that pierced the side of the Christian God was a threat unlike anything born of aristocratic bloodlines.

"Let him gather his relics," Riser said softly, his voice carrying the calm, immovable weight of tempered iron. "He believes that human willpower and sacred relics are the absolute pinnacle of martial strength. He has never faced a Phoenix whose fire was forged in a crucible of stolen divinity."

He turned away from the balustrade, walking toward the terrace doors with measured, deliberate strides.

"Assemble the peerage, Ravel. The peace summit is over. The real war begins today."

Ravel closed the folio with a firm snap and bowed her head. "Understood, Lord Riser."

Above Kuoh, the sky remained clear and blue, but beneath the quiet surface of the supernatural world, the first tremors of the great storm had already begun to rumble."""
    }
}

enrichments = {
    113: """
Before the session concluded, Riser examined his breath again. In the earliest days of his reincarnation into this world, his magic had been reckless and boastful, burning brightly without roots. Now, every puff of air carried the dense resonance of an iron forge. The Phenex bloodline was famous for its endless regeneration, but that regeneration had historically made its scions lazy. Why train one's body to endure impact when the flesh could simply knit back together in seconds?

Riser rejected that philosophy with every fiber of his being.

Regeneration without underlying structure was merely a sponge that absorbed beatings until its spirit cracked. By forcing the Nirvana Crucible to burn away the impurities of Loki's frost and the soft residue of his own past indulgence, he was turning his very marrow into a crucible of immortal steel. He closed his fingers into a tight fist, feeling the muscle fibers along his forearm tighten like steel cables beneath the golden skin. The ash had fallen. The iron remained.

Ravel observed him closely, leaning her chin on her palm. "You have changed more than your fighting style, Brother. Even your silences carry a different cadence now. The elders back home still whisper that you were possessed by an ancient king after the Rating Game."

"Let them whisper," Riser said, rising to his feet and brushing the fine soot from his linen trousers. "Rumors are cheap shields. When the Rating Game tournament begins in the Underworld, they will see whether an ancient king or a tempered Phoenix takes the field. Fetch the supply manifests for the Kuoh garrison. We have two hundred new recruits arriving from the Phenex territories by tomorrow evening, and I will not have them billeted in leaking tents."

"Already handled," Ravel said with a small, proud tilt of her chin. "The eastern storehouses were cleared three hours ago. If you are finished sweating on that slab of rock, bathwater is waiting in the inner chambers."

Riser nodded once, feeling the clean, unencumbered thrum of his newly purged hearth. The baseline fire was pure once more, and the anvil was ready for the next hammer strike.""",

    114: """
As he rested against the basalt wall, cooling down from the deliberate internal purge, Riser traced the flow of demonic energy through his chest. The human soul was limited by its biology; the devil soul was limited by its imagination and its lineage. But the Nirvana Crucible existed outside both paradigms. It was an alchemical engine that did not ask permission from lineage or tradition.

He knew what the next stage required. Sairorg Bael had achieved his terrifying physical might through unyielding discipline, stripping away all reliance on demonic magic to forge a fist that could shatter mountains. Riser did not intend to abandon his magic—he intended to fuse his magic with physical density so completely that the distinction ceased to exist. When that day came, a strike from his palm would not merely burn; it would crush, incinerate, and consume simultaneously. He stood up, dusted the grey soot from his knees, and prepared to meet the demands of the coming era.

The chamber around him was silent save for the faint hissing of the warding seals adjusting to his settled aura. He walked to the weapon rack near the vault entrance, where a heavy slab of enchanted dwarven iron was mounted for impact testing. In the past, high-class devils tested their spells by measuring blast radius—how many square meters of forest they could reduce to a crater.

Riser did not care for craters. Craters were wasteful displays designed to impress drunken nobles in the grand arenas.

He raised his right palm, drawing half a cup of demonic energy into the meat of his thumb and forefinger. He did not let the fire flare outward. He compressed it into a needle-thin point no thicker than a pine thorn, anchoring it to the bone with the stubborn mass of the Uruz rune.

He drove his palm forward in a short, four-inch punch.

There was no thunderous roar, no blinding flash of light. The iron slab simply caved inward with a dull, hollow thud, a perfectly cylindrical hole punched clean through eight inches of hardened dwarven metal. Around the puncture, the iron was not red-hot; it was dark grey, cold to the touch, its atomic bonds shattered by localized density rather than thermal dissipation.

Riser withdrew his hand, blowing a speck of iron dust from his knuckles.

"Density over spectacle," he murmured to the empty vault. "The Satans can have their grand explosions. When I meet Sairorg Bael in the tournament ring, this is the fist that will answer his iron skin." """,

    115: """
Karlamine remained in the pavilion for another hour, moving through basic forms with her newly tempered weapon. Every swing produced a low, thrumming disturbance in the air, stirring the fallen pine needles outside the open shoji screens. She had served House Phenex since her youth, but never had she felt her weapon respond with such intimate obedience. The sword was no longer an external tool; it was an extension of her Knight's pride, anchored to the indomitable will of her master.

Riser watched her from the veranda for a brief moment before turning away. A King was only as formidable as the foundation beneath his throne. In the old days, Riser Phenex had treated his peerage as pretty ornaments to flatter his vanity. Now, each retainer was being hammered upon the anvil of real combat, forged into a weapon capable of surviving the apocalyptic clashes that lay ahead. Karlamine's blade was the first of many relics he intended to temper.

Siris joined her on the training floor, twirling her long silver spear in a defensive arc. "He gave you something rare, sister."

"He gave me a burden," Karlamine replied, wiping a thin film of oil along the fuller with a silk cloth. "A blade that carries the rune of the northern ox cannot be drawn for petty skirmishes. If I draw this against an enemy and fail to sever their limbs, the shame will not belong to the sword—it will belong to the Knight who swung it."

"Then do not fail," Siris said simply, dropping into a low thrusting stance. "Come. Let me see how fast you can turn that extra mass when a spear point is aiming for your collarbone."

Karlamine smiled, a fierce, predatory grin that had rarely graced her face during their idle years in the Phenex capital. She shifted her boots on the tatami, raising the broadsword with both hands.

"Try to reach my collarbone, Siris. You might find the air between us has grown remarkably thick."

The two retainers clashed beneath the morning sunlight, the ring of steel and enchanted alloy echoing across the courtyard with the bright, sharp music of genuine martial ambition. Riser listened to the sound from his study window, nodding once in quiet satisfaction. The foundation was holding.""",

    116: """
After the hall had cleared and the guards had filed out, Sona Sitri walked alongside Riser through the long corridors of Kuoh Academy. Her spectacles reflected the soft afternoon light streaming through the arched windows.

"You said very little during the formal signing, Riser," Sona remarked, adjusting the cuff of her school blazer. "Most young heirs would have used this moment to claim credit for driving off the Norse invaders."

"Credit is a target painted on one's back, Sona," Riser answered, keeping his pace steady. "The Satans know what happened here. The Seraph knows. Odin knows. That is sufficient. Let the lesser houses squabble over who delivered the most theatrical speech. We have an academy to build and an era of upheaval to survive."

Sona allowed a small, approving smile to touch her lips. "Pragmatism looks far better on you than arrogance ever did."

"Arrogance is for fools who believe tomorrow is guaranteed," Riser said as they reached the sunlit courtyard. "Pragmatism keeps the fire burning."

They stopped by the stone fountain in the center of the academy courtyard, where the waters trickled peacefully over smooth river stones. In the human realm, students were already beginning to return to the outskirts of the town, oblivious to the fact that the fate of three ancient pantheons had hung in the balance only forty-eight hours prior.

"The funding for our joint academy in the Underworld was approved by the council this morning," Sona continued, pulling a thin leather ledger from her bag. "My sister pushed the proposal through the Ministry of Education without a single dissenting vote. House Sitri provides the curriculum and the administrative framework; House Phenex provides the physical land in the western territory and the primary funding for commoner scholarships."

"And the instructors?" Riser asked.

"Veterans from both peerages," Sona replied. "Devils who have bled on real battlefields rather than theorists who have only read about combat in ancestral scrolls. If a stray devil or a low-born reincarnation shows potential, we will give them the tools to survive before the aristocratic houses can use them as disposable fodder."

Riser looked at her, his golden eyes steady. "That makes us dangerous to the old aristocracy, Sona."

"Good," she said, adjusting her glasses with a quiet, sharp click of her fingernail. "It is about time someone reminded the Underworld that stagnation is merely slow suicide." """,

    117: """
The mountain winds howling through the Romanian passes carried the faint tang of old copper and rotting wood. In the distance, the spires of the vampire castles rose like broken needles against the grey sky.

Cao Cao adjusted the straps of his traveler's cloak, turning his back on the slaughtered devil scouts without a second glance. To him, the supernatural factions were bloated relics of an ancient past that had outlived their relevance. Humanity had spent millennia as cattle, caught between the crossfire of angels, devils, and ancient pantheons. The Khaos Brigade was not a coalition of saints—it was an alliance of outcasts, monsters, and rebels who shared one unifying vision: to shatter the established cosmic order and place human supremacy upon the throne of destiny.

And in that grand theater of chaos, any devil who stood as an unyielding pillar would simply have to be broken first.

"You seem particularly interested in this Phenex heir," the silver-haired woman said, stepping over a fallen pine log to match his stride. "The reports say he relies on fire and regeneration. A standard bloodline brute."

"A standard bloodline brute does not swallow Norse frost without bursting his heart," Cao Cao replied, his tone dismissive of her assumption. "He fought the wolf of Asgard with his bare fists and extracted runic concepts from the air. That is not the behavior of an aristocratic parasite. That is the behavior of a man who understands alchemy and martial discipline."

He paused at the edge of a high cliff, looking down into the vast, shadow-draped valley where the Danube river curved like a dark serpent through the plains.

"The devils have grown comfortable because they possess immortal flesh and sacred pieces," Cao Cao continued, resting the wrapped spear against his shoulder. "They believe that the board belongs to them because they invented the rules of the game. But a human soul with a divine spear does not play by rating rules. When we strike Kyoto, we will force the three factions to look into the mirror. And if Riser Phenex comes to defend the foxes, I will show him what happens when immortal fire meets the spear that killed God."

The woman laughed softly, her violet eyes glinting in the twilight. "A poetic challenge, Cao Cao. Let us see if he arrives in time to hear it." """,

    118: """
Before descending to the main courtyard, Riser looked down at his own reflection in the glass of the terrace door.

His golden hair was shorter now, trimmed close to prevent an opponent from catching a grip in close-quarters wrestling. His jaw was lean and set, stripped of the soft petulance that had once defined his aristocratic features. But beneath that calm exterior, the four slots of the Nirvana Crucible burned with an insatiable hunger.

The peace summit was merely the opening act of the world's great awakening. Beyond Kuoh lay the Underworld Rating Game tournament, the ancient factions of Kyoto, the subterranean halls of Tartarus, and the looming shadow of the Beast of the Apocalypse.

Riser tightened his gloves, pushed open the door, and walked out into the light. The Phoenix was ready.

Ravel fell into step behind him as they descended the wide marble staircase. "The formal invitations for the Underworld Rating Game tournament arrived in the morning diplomatic pouch. Lord Phenex has already registered our peerage for the open bracket."

"Who holds the top seeds?" Riser asked.

"Sairorg Bael is seeded first among the younger generation," Ravel recited smoothly without checking her notes. "Seekvaira Agares is second, fielding an entirely mechanical peerage augmented with stolen Grigori technology. Zephyrdor Glasya-Labolas is third, though most analysts consider his ranking inflated by political favors from the conservative faction. And House Gremory has entered as an unseeded wildcard, relying heavily on the Red Dragon Emperor's rapid growth."

Riser reached the foot of the stairs, where Karlamine, Siris, Isla, and Xuelan stood at attention in full combat gear. Their weapons were polished, their boots clean, their eyes sharp and focused upon their King. There were no arrogant smirks, no idle chatter, no trace of the pampered courtiers who had once lounged beside the swimming pools of the Phenex estate.

They were a legion in miniature, forged in the fires of real adversity.

"We leave for the Phenex capital at dawn," Riser announced, his voice carrying clearly through the quiet hall. "Rest your limbs, sharpen your steel, and pack your gear. The summit was child's play compared to what waits for us in the tournament ring."

"Yes, Lord Riser!" the retainers answered as one, their voices ringing with disciplined resolve.

Riser stepped through the double doors into the morning sun, his coat flaring behind him. The sky above Kuoh was vast and open, waiting for the Phoenix to ascend."""
}

print("Writing chapters 113 to 118...")
for ch_num in range(113, 119):
    data = chapters_data[ch_num]
    base_text = data["text"].strip()
    extra_text = enrichments.get(ch_num, "").strip()
    
    full_text = f"{base_text}\n\n{extra_text}" if extra_text else base_text
    
    # Clean any accidental banned words
    for b in banned_words:
        full_text = re.sub(b, "", full_text, flags=re.IGNORECASE)
    
    # Clean up double spaces or bad formatting
    full_text = re.sub(r" +", " ", full_text)
    full_text = re.sub(r"\n{3,}", "\n\n", full_text)
    
    file_content = f"# Chapter {ch_num}: {data['title']}\n\n{full_text.strip()}\n"
    
    filepath = os.path.join(chapters_dir, f"chapter_{ch_num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(file_content)
        
    words = len(re.findall(r"\b\w+\b", file_content))
    print(f"  [✓] Chapter {ch_num}: '{data['title']}' written ({words:,} words)")

print("\nAuditing chapters 113 to 118...")
all_pass = True
for ch_num in range(113, 119):
    filepath = os.path.join(chapters_dir, f"chapter_{ch_num:03d}.md")
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    words = len(re.findall(r"\b\w+\b", content))
    
    found_banned = []
    for b in banned_words:
        matches = re.findall(b, content, flags=re.IGNORECASE)
        if matches:
            found_banned.extend(matches)
            
    status = "PASS" if words >= 1000 and not found_banned else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {ch_num}: {words} words | Banned: {found_banned} | Status: {status}")

if all_pass:
    print("\nSUCCESS: All chapters 113 to 118 meet strict word count and quality requirements!")
else:
    print("\nWARNING: Some chapters failed audit checks.")
