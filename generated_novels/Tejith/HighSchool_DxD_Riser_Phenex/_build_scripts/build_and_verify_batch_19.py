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
# CHAPTER 185
# ==============================================================================
ch185_title = "Driving Trihexa Into the Seal"
ch185_content = """
Sirzechs Lucifer landed softly upon the cooling obsidian ledge beside Riser, his crimson aura contracting as he dissolved the living Destruction of his True Form.

The Chief Satan of the Underworld exhaled a slow, ragged breath of pure exhaustion, his knees bending slightly before he caught his balance against a jagged outcrop of rock. His dark crimson coat was torn at the elbow, scorched by residual void bile, and dark streaks of sweat ran down his pale cheeks. Yet as he looked down into the boiling depths of the oceanic trench, his tired amber eyes were filled with profound, unburdened relief.

Down in the abyss two miles below, the golden-amber runes of the sealing matrix were locking into place with subterranean finality.

The monolithic granite slab, two miles across and inscribed with the ancient warding script of three realms, had settled over the bedrock rift. The jagged cracks in the seabed were fusing together under the pressure of continuous angelic enchantments and demonic binding wards, sealing the Emperor Beast of the Apocalypse into a temporal stasis vault where linear time had zero meaning.

"You held the center, Riser," Sirzechs said quietly, his voice low and raspy from hours of channeling sovereign mana. "Without your Reality-Anchor Flame, the beast would have slipped through our warding lattice and escaped into the dimensional slipstream. If it had reached the mortal realm, we would be standing on the ashes of an empty world."

Riser stood with his boots planted upon the edge of the crag, his bare shoulders draped in Karlamine's crimson cloak. His golden wings were folded tightly against his back, cooling from their blinding solar brilliance to a soft, tranquil ember-glow.

"It was an alliance effort, Sirzechs," Riser replied, his baritone steady, deep, and measured. "House Phenex does not abandon its commitments on the battlefield. When we pledge our hearth to a front line, we stand until the embers grow cold. But you carried the center when the beast first breached. You burned your own life-force in that True Form to keep the creature from turning toward Lilith."

Sirzechs let out a low, humorless chuckle, shaking his head. "A leader does what is required to protect his people, even if it shortens his years. But seeing you fight today... seeing how you led your retainers without a single shout of panic... it reminded me of why the Great War ended. We fought for centuries over bloodlines and ancient grudges, believing that pride was everything. Today, pride did not save us. Teamwork, discipline, and absolute resolve did."

Along the coastal cliffs behind them, the surviving soldiers of the Three Factions were beginning to organize rescue patrols. Medical transport circles flared in soft pastel hues—pale gold for angelic healers, emerald green for Sitri water-priests, and warm crimson for Phenex auxiliary medics. Wounded devil centurions leaned on the shoulders of church exorcists; fallen angel scouts offered canteens of clean spring water to exhausted Gremory footmen. The rigid hatreds that had defined the supernatural world for thousands of years looked absurd and petty in the aftermath of a war that had almost swallowed creation whole.

Sirzechs turned to Riser, placing a firm, soldier's hand on the young noble's shoulder.

"The Three Factions will never forget this day, young King," Sirzechs said solemnly. "When the Council gathers to discuss the reconstruction of the realm, House Phenex will not be sitting at the outer tables. You have earned a sovereign voice in every decision that shapes our future."

Riser met the Crimson Satan's gaze with calm composure. "We will take our seat when the time comes, Sirzechs. But right now, the priority is tending to the wounded, securing the perimeter, and ensuring that no secondary beast-spawn can crawl into our valleys."

Sirzechs smiled warmly, nodding in genuine respect. "Spoken like a true king. Let us finish the field work."
"""

# ==============================================================================
# CHAPTER 186
# ==============================================================================
ch186_title = "The Sacrificial Barrier Holds"
ch186_content = """
Azazel and Michael arrived on the obsidian terrace moments later, their boots clicking against the cooled volcanic slag.

The Governor General of Grigori looked as though he had spent a week inside an active volcano. His black leather trench coat was singed at the hems, three of his twelve black wings had lost their primary flight feathers, and his rugged face was smudged with soot and dried salt. He leaned heavily upon a dented spear of golden light, letting out a long, theatrical groan that echoed across the quiet water.

"I need three uninterrupted weeks in an outdoor hot spring in Kyoto," Azazel groaned, gingerly rotating his left shoulder with a sharp wince. "My wings smell like fried calamari, my ears are ringing from that beast's final roar, and my sacred gear telemetry circuits are fried down to the copper wiring. If anyone asks me to research an ancient apocalyptic artifact in the next decade, I am formally submitting my resignation."

Beside him, Seraph Michael stood with his golden armor dented at the breastplate, his holy sword sheathed at his hip. Despite the exhaustion lining his handsome features, the leader of Heaven wore a gentle, serene smile.

"The barrier holds firm across all twelve perimeter nodes," Michael reported, offering a quiet prayer of thanksgiving toward the clear sky. "The sanctified pillars have rooted into the continental shelf, and the boundary lines are reinforced with angelic grace, Sirzechs's living destruction, and Lord Riser's reality-anchor flame. It is an interlocking triad of divine, demonic, and solar authority. It will not break in our lifetime, nor in our children's."

"Unless someone does something exceptionally stupid with another forbidden relic," Azazel muttered, squinting across the bay toward the sealed trench. "Though after watching Riser swallow an apocalypse beam and fly parallel to Great Red, I suspect even Rizevim's remaining sympathizers will think twice before causing trouble. The kid has set a rather terrifying precedent for what happens to troublemakers."

Riser turned to the two leaders, offering a respectful nod. "Your coordination during the third head's decapitation was flawless, Michael, Azazel. Without the holy light neutralizing the regenerative conduits and the fallen lightning shattering the bone structure, my solar flame would have had to burn through five times the mass."

Michael bowed with formal angelic grace, placing his hand over his heart. "It was an honor to fight beside you, Lord Riser. Heaven has often viewed the devil race through the lens of ancient conflict, remembering the pride and wrath of the ancient Satans. But your fire is different. It does not seek to consume out of malice; it purges, refines, and illuminates. If the future of the Underworld is guided by sovereigns like you, our peace will endure for eternity."

"Don't go turning him into a saint just yet, Michael," Azazel chuckled, nudging the Archangel with his elbow. "The boy is still a devil noble with an eye for territorial expansion and a ruthless head for business. I hear his little sister has already secured the quarry rights for half the northern frontier."

Riser allowed a faint smirk to cross his lips. "Ravel is simply efficient, Governor. When stone needs moving, she does not wait for committee meetings. The northern citadels must be rebuilt before the winter storms arrive."

"And rebuilt they shall be," Sirzechs agreed, looking out over the tranquil sea as the afternoon sun dipped toward the horizon. "Together, with resources from all three realms. We have held the barrier against the end of time. Now, we rebuild our world upon the bedrock of our unity."
"""

# ==============================================================================
# CHAPTER 187
# ==============================================================================
ch187_title = "The World Breathes Again"
ch187_content = """
The following morning, the sun rose over a world that felt fundamentally transformed.

Across the three realms, the news of Trihexa's defeat and permanent resealing swept through cities, citadels, and remote settlements within a matter of hours. In the human realm, weather monitoring stations were baffled by the sudden, miraculous clearing of atmospheric storms that had threatened global trade routes. In Heaven's Golden City, silver bells tolled continuously, their melodic chimes accompanied by the joyous hymns of choirs celebrating the survival of creation.

In Lilith, the capital of the Underworld, the relief was deafening.

Streets that had been deserted for days as citizens huddled in subterranean evacuation bunkers were suddenly flooded with joyous crowds. Banners of House Phenex, bearing the golden firebird upon a field of crimson, were unfurled from balconies alongside the royal crests of the Four Satans. Devil citizens who had feared their ancient civilization was on the brink of total annihilation wept openly in the plazas, raising glasses of spiced wine in toasts to the Phoenix King.

Yet along the northern boundary coast, where the war had actually been fought, the atmosphere was quiet, solemn, and focused.

A grand field hospital had been established along the grassy bluffs overlooking the ocean, spanning dozens of large canvas pavilions. Here, the true spirit of the alliance was on display. Joint medical teams worked tirelessly under the golden sunlight: angelic healers channeled gentle holy mist to soothe severe burns; Sitri water-priests stabilized internal mana flows with rhythmic purification spells; and Phenex auxiliary squires distributed vials of precious Phoenix tears to soldiers suffering from shattered bones.

Ancient prejudices that had fueled centuries of bloodshed had vanished in the crucible of shared survival.

A veteran knight from House Bael sat upon an iron chest, his broken arm wrapped in clean linen, sharing a ration loaf with an angelic legionnaire whose wings had been bandaged by a devil nurse. Neither warrior spoke of ancestral grudges or religious doctrine; they spoke of the terrifying roar of the seven-headed beast, the blinding pillar of light that had severed its neck, and the awe of watching a young devil fly beside the Dragon of Dragons.

"I spent two hundred years believing angels were arrogant zealots," the Bael knight remarked, offering his flask to the legionnaire.

The angel accepted the drink with a grateful smile, taking a sip before passing it back. "And I was taught that devils were creatures of pure deceit. Yet when the void swarms charged our flank, it was your heavy shields that saved my squad from being torn apart. It seems the truth is forged in fire, not doctrine."

High on the grassy ridge above the hospital tents, Riser Phenex walked slowly along the perimeter path, his boots treading softly upon the dew-damp earth.

He wore a fresh crimson coat, tailored and unblemished, with the silver crest of House Phenex pinned over his breast. Beside him walked Yubelluna, her dark violet hair swaying gently in the morning breeze, holding a leather folio filled with casualty and logistical reports.

"The field hospitals report that ninety-five percent of the wounded will make a full recovery within three weeks," Yubelluna reported, her voice carrying a deep, reverent tenderness. "The combination of Phoenix tears and angelic purification has prevented the void corruption from taking root in their souls. Our household supplies have sustained the entire allied division."

Riser stopped at the crest of the hill, looking down at the tranquil sea where gentle waves washed over the granite seal. "The flesh heals quickly when the spirit is unbroken, Yubelluna. Our people have survived the worst storm this world could throw at them. Now, we ensure they have something worthy to live for."
"""

# ==============================================================================
# CHAPTER 188
# ==============================================================================
ch188_title = "Mihae's Triage on the Frontline"
ch188_content = """
Inside the central Phenex medical pavilion, the air smelled of sweet alchemical herbs, boiling spring water, and the warm, comforting scent of fresh cedar wood.

At the center of the treatment ward, Mihae moved from cot to cot with tireless, graceful efficiency.

The second Bishop of House Phenex had spent the entire night on her feet, her hands glowing with the soft, golden light of her refined healing pyromancy. Under Riser's personal training, Mihae had stripped away the crude, brute-force healing methods common among minor nobility, replacing them with a delicate technique that resonated with the cellular rhythm of the patient. Her fire did not burn; it coaxed injured tissue into rapid cellular regeneration, knitting shattered bones and sealing torn tendons without leaving jagged scar tissue.

"Steady your breath, soldier," Mihae murmured gently to a young Sitri scout whose shoulder had been pierced by a void quill. Her slender fingers rested upon the wound, releasing a soft, rhythmic pulse of amber warmth. "The venom has been neutralized. The bone is aligned. You will be holding your spear again before the weekend."

The scout blinked away tears of relief, his voice trembling as he saluted with his good hand. "Thank you, Lady Bishop... thank you."

A light rustle of the tent flap announced Riser's entrance.

The young King stepped into the pavilion, accompanied by Ravel and Karlamine. Every healer, nurse, and wounded soldier in the ward immediately turned their eyes toward him, the ambient chatter falling into a respectful, reverent hush.

Mihae wiped a bead of sweat from her brow, stepping forward to bow with graceful elegance. "Lord Riser. The third medical division is fully stabilized. All eighty patients in this ward have been cleared of critical status."

Riser looked down at her with genuine, brotherly warmth, placing his hand gently upon her shoulder. "You have performed brilliantly, Mihae. But your mana reserves are dipping. Take an hour to rest and drink some iced tea. A healer who exhausts herself cannot save the next line."

Mihae's cheeks colored with a soft, pleased blush, her amber eyes shining as she nodded obediently. "I will rest shortly, my King. But knowing you are watching over us gives me all the strength I need."

Ravel stepped forward, opening her logistical ledger. Her blue eyes were bright with triumph as she tapped her stylus against the summary column. "Lord Riser, the official roll call for the Phenex battle division has just concluded. I have reviewed every squad roster from the vanguard down to the rear supply runners."

Ravel looked up, her voice ringing clearly through the pavilion. "All fifteen of your Evil Pieces retainers are accounted for, my King. Karlamine sustained a superficial blade cut on her forearm; Xuelan suffered bruised ribs from deflecting a falling boulder; and Burent has minor finger cramping from operating her crossbow magazines. Beyond that, zero casualties. Not a single retainer fell in battle."

A collective murmur of profound awe rippled through the medical tent. To fight an apocalypse beast capable of shattering continents and emerge with zero losses among their primary peerage was an operational miracle that defied all military precedent.

Riser smiled faintly, reaching out to gently ruffle Ravel's blonde twin-tails. "Flawless management, little sister. You kept the supply lines flowing and the shields reinforced. Our retainers stood because your logistics never wavered."

Ravel beamed with unrestrained happiness, leaning into his hand with a soft, contented sigh. For all the glory won on the battlefield, her greatest reward was the quiet approval of the brother she adored.
"""

# ==============================================================================
# CHAPTER 189
# ==============================================================================
ch189_title = "Peerage Blood Unbroken"
ch189_content = """
As the noon sun reached its zenith, Riser gathered his fifteen retainers upon a grassy bluff overlooking the peaceful boundary sea.

The ocean breeze was fresh and cool, carrying away the lingering smell of battle and rustling the wild white clover that blanketed the hillside. The retainers stood in an informal semicircle around their sovereign, their heavy battle armor removed, dressed in clean travel tunics and tailored Phenex uniforms. Their faces were soot-stained and their muscles were sore, but their postures were straight, proud, and filled with an unshakeable inner fire.

Yubelluna stepped forward, carrying an ornate silver tray upon which rested a crystal decanter of vintage pomegranate wine and sixteen silver goblets.

She poured the rich, dark crimson liquid into the first goblet, presenting it to Riser with a low, elegant bow. Her dark violet hair fell loosely over her shoulder, her violet eyes gazing into his with absolute, unwavering devotion.

"The news couriers from Lilith arrived twenty minutes ago, Lord Riser," Yubelluna said softly, a proud smile touching her lips. "The grand broadsheets are already printing extra editions across all seventy-two territories. They are calling you the Sun of the Underworld, the Shield of the Alliance, and the Sovereign of the Hearth. Even the conservative elders who once questioned your methods are petitioning the Devil Council to erect a marble statue in your honor at the central plaza."

Riser accepted the silver goblet, looking down at the dark wine reflecting the blue sky above. He did not smile at the grand titles, nor did his expression reveal any vanity.

"Titles are wind, Yubelluna," Riser said, his baritone calm, rich, and carrying the quiet weight of true sovereignty. "They blow in with the morning tide, praised by crowds who run at the first sound of thunder, and they vanish like smoke when the dusk falls. What a fool values is praise from strangers; what a king values is the ground beneath his feet and the loyalty of the warriors who stand at his back."

Riser turned his gaze toward each retainer in turn.

He looked at Karlamine and Siris, whose synchronized blades had cleared his flight corridor through the void swarm; he looked at Isla and Xuelan, whose basalt shields had held the beachhead without yielding an inch; he looked at Ravel and Mihae, whose minds and hands had managed logistics and saved lives; and he looked at the eight Pawns—Burent, Marion, Shuriya, Ile, Nel, Ni, Li, and Mira—who had operated with the lethal, clockwork precision of a masterwork machine.

"A year ago, this household was considered secondary," Riser addressed them, raising his goblet into the golden sunlight. "The great houses sneered at us, believing we were soft nobles who relied on passive regeneration to survive our own incompetence. But today, when the sky tore open and the end of the world arrived, those same houses fled behind stone walls. It was House Phenex that stood in the breach. It was House Phenex that bled, fought, and held the line until the beast was chained."

Every woman in the circle stood taller, their eyes burning with fierce pride, their hands resting over their hearts.

"We stand here today unbroken," Riser continued, his voice ringing across the grassy bluff. "Fifteen pieces entered the forge, and fifteen pieces emerged tempered like adamantine. This wine is not for the praise of Lilith. This wine is for the blood we did not shed, the ground we did not lose, and the future we will build together."

Riser raised his goblet high. "To House Phenex. Undefeated, unbroken, and sovereign over our own fate."

"For the Phoenix King!" the retainers answered in a single, passionate chorus, raising their goblets and drinking deep of the sweet pomegranate wine.

As the cool drink washed down their throats, a profound sense of unity sealed their spirits together—a bond forged not by Evil Pieces magic, but by shared triumph over the impossible.
"""

# ==============================================================================
# CHAPTER 190
# ==============================================================================
ch190_title = "The Four Great Satans' Salute"
ch190_content = """
At two in the afternoon, a formal military convocation was convened upon the grand coastal terrace overlooking the northern sea.

The wide stone esplanade, cleared of debris and paved with fresh basalt flagstones by Sitri earth-shapers, was lined on both sides by thousands of allied soldiers. Angelic legionnaires in gleaming silver armor stood in rigid, silent ranks alongside dark-cloaked Grigori specialists and proud devil centurions from every noble house in the Underworld. High above, the banners of the Three Factions fluttered peacefully in the sea breeze, bathed in the brilliant golden light of the afternoon sun.

At the head of the terrace stood the Four Great Satans of the Underworld: Sirzechs Lucifer, Serafall Leviathan, Ajuka Beelzebub, and Falbium Asmodeus.

Beside them stood Seraph Michael, representing the Host of Heaven, and Governor General Azazel, representing the Grigori.

A ceremonial horn sounded across the valley, its deep, resonant call echoing off the mountain slopes.

Down the long center aisle of the esplanade walked Riser Phenex, flanked by his fifteen retainers.

Riser wore his ceremonial scarlet and gold coat, tailored to perfection, with his sword belt fastened neatly across his waist and his dark boots polished to a mirror sheen. His posture was upright, dignified, and filled with the quiet, effortless grace of an absolute sovereign. Behind him marched his peerage in perfect, synchronized step—Yubelluna leading on the right, Karlamine on the left, followed by the Rooks, Bishops, and the eight Pawns, their weapons held at formal parade rest.

As Riser approached the raised dais, the gathered thousands of soldiers stood at absolute attention.

Sirzechs Lucifer stepped forward to the center of the platform, holding an open velvet case in his hands. Resting upon the dark satin was a radiant medal forged from pure underworld adamantine and burning star-ruby: the Grand Cross of the Underworld—the highest military decoration in devil civilization, an honor that had not been awarded since the conclusion of the Great War.

Sirzechs looked down at Riser, his expression grave, formal, and filled with deep, brotherly respect.

"In the darkest hour of our history, when the seals of antiquity crumbled and the Emperor Beast of 666 threatened to extinguish all creation, one house stood unyielding in the vanguard," Sirzechs's voice boomed across the terrace, amplified by royal mana until it echoed into the heavens. "With surgical discipline, transcendent mastery of flame, and unbroken courage, Lord Riser Phenex pinned the beast, shattered its core conduits, and anchored the grand seal that saved our world."

Sirzechs lifted the medal, pinning the glowing Grand Cross over Riser's heart, beside the silver crest of House Phenex.

"By the decree of the Four Satans, the Devil Council, and the allied forces of Heaven and Grigori," Sirzechs proclaimed, "we confer upon you the Grand Cross of the Underworld, and we salute the sovereign valor of House Phenex."

In that moment, the Four Great Satans of the Underworld—Sirzechs, Serafall, Ajuka, and Falbium—raised their right hands to their brows in a crisp, formal military salute.

Beside them, Seraph Michael and Governor General Azazel brought their fists to their chests, executing the highest formal bows of their respective realms.

An instant later, the entire terrace exploded into sound.

Thousands of soldiers—angels, devils, and fallen alike—slammed their fists against their breastplates, their voices joining in a thunderous, deafening roar of applause and cheers that shook the mountain peaks.

"All hail the Phoenix King!"

"Glory to House Phenex!"

Riser returned the salute with composed aristocratic grace, bowing respectfully to the gathered sovereigns before turning to face the cheering legions. Behind him, Karlamine, Yubelluna, Ravel, and the retainers stood tall, their hearts swelling with uncontainable pride as the entire supernatural world acknowledged their King.
"""

# ==============================================================================
# CHAPTER 191
# ==============================================================================
ch191_title = "A Sovereign of Ash and Fire"
ch191_content = """
That evening, as the violet twilight settled over the Underworld, Riser returned to his private residence in Kuoh Town.

The quiet human town was blissfully unaware of the apocalyptic battle that had just been fought along the dimensional borders. The autumn air was cool and crisp, carrying the sweet scent of fallen maple leaves and burning wood smoke from nearby hearths. Paper lanterns swayed gently beneath the wooden eaves of the estate, casting warm pools of amber light across the raked gravel pathways of the Japanese garden.

Riser sat on the edge of the polished wooden engawa, his boots removed, dressed in a simple, loose-fitting silk kimono of deep charcoal grey.

A steaming pot of roasted barley tea rested on a low bamboo tray beside him, accompanied by a small porcelain cup. In the dark waters of the garden pond below, several large koi fish swam lazily between the lily pads, their orange and white scales catching the lantern light with gentle, rhythmic glints.

Riser leaned back against the wooden pillar, closing his eyes and letting the deep, peaceful stillness of the night wash over his senses.

Inside his chest, suspended within the quiet sea of his demonic consciousness, the Nirvana Crucible was spinning with serene, unshakeable perfection.

The foreign conceptual energies he had absorbed during the battle had fully integrated into his spiritual framework. In Slot 4, the refined apocalypse ash from Trihexa had settled into a dense, crystalline foundation, granting his physical body an innate resilience that rivaled the tectonic bedrock of the earth. And resting upon the outer rim of the vessel, the mark of Great Red's dream-vitality pulsed with a soft, warm crimson light, expanding his soul's capacity to the very threshold of supreme-tier divinity.

He was no longer merely a high-class devil noble or the promising heir of a Great House.

Through relentless discipline, calculated refinement, and the courage to stand before the apex of existence, Riser Phenex had become a true sovereign of ash and fire—an entity whose power was recognized not by council decrees, but by the cosmic laws of the universe.

A soft rustle of silk sounded along the corridor behind him.

Sona Sitri stepped onto the veranda, dressed in an elegant midnight-blue yukata, her dark hair pinned neatly with a silver haircomb. She carried a plate of warm rice cakes topped with sweet red bean paste, her expression gentle and relaxed.

"You look remarkably peaceful for a man who decapitated an apocalypse beast twenty-four hours ago," Sona said softly, kneeling beside him on the polished floorboards.

Riser opened his amber eyes, offering her a faint, appreciative smile as he poured her a cup of tea. "Peace is the only reward worth winning, Sona. The fighting is merely the dirty work required to clear the board."

Sona accepted the tea, holding the warm porcelain between both hands, her shoulder lightly brushing against his arm. "My parents were in Lilith for the convocation. My father told me that when Sirzechs and the Satans saluted you, half the conservative council elders looked as though they were ready to faint. You have completely dismantled their old political hierarchies, Riser."

"The old hierarchies were built on rotting wood, Sona," Riser answered, looking out over the quiet garden. "They relied on ancestral bloodlines to maintain authority while their martial spirit decayed. When a real crisis arrived, their names meant nothing. If devil civilization is to survive the challenges of the coming century, we must replace aristocratic vanity with genuine merit, education, and strength."

Sona smiled, her violet eyes shining with deep, affectionate warmth. "Which is why we are opening the new academy network next month. House Sitri has already allocated the initial funding, and Lady Ravel has approved the curriculum for magical theory and tactical logistics."

"A perfect partnership," Riser murmured, gently resting his hand over hers.

Sona's fingers intertwined with his, warm and steady in the autumn chill. Together, they sat in the quiet moonlight, watching the koi swim through the still waters, ready to shape the future of their world.
"""

# ==============================================================================
# CHAPTER 192
# ==============================================================================
ch192_title = "The World Rebuilds"
ch192_content = """
In the weeks that followed the sealing of Trihexa, the supernatural world entered an era of unprecedented construction, reform, and diplomatic cooperation.

Under the joint leadership of the Three Factions, reconstruction projects moved forward at breathtaking speed. Celestial engineers from Heaven, working alongside Grigori spatial architects and devil artisans, repaired the northern coastal citadels, installing advanced runic warding networks that made the border fortresses virtually impregnable. The subterranean granaries that Ravel had established during the crisis were opened to the public, distributing grain and medical supplies to civilian communities that had suffered from the initial tremors.

In Lilith, the Devil Council underwent sweeping administrative reforms.

The conservative noble factions that had advocated for isolationism and aristocratic privilege were marginalized, their influence broken by their cowardice during the invasion. In their place, a new coalition of progressive houses—led by House Phenex, House Sitri, and House Gremory—took control of the administrative committees, enacting policies that expanded educational opportunities for common devils and rewarded military merit over ancient pedigree.

Sona Sitri's dream of opening a public rating game academy in the Underworld became reality, backed by massive financial endowments from House Phenex's alchemical manufacturing guilds.

Yet even as the ruined fortresses were rebuilt and the wounded healed, a profound question hung over the gathered pantheons: how would the supernatural world maintain this fragile peace now that the common threat of the apocalypse had been resolved?

The answer came not from a council of politicians, but from the eccentric, brilliant mind of Governor General Azazel.

One afternoon, in the high conference tower of the royal palace in Lilith, Azazel stood before a gathering of the Four Satans, Seraph Michael, and Riser Phenex, unfurling a massive parchment map that depicted not just the Underworld, but the entire mythical cosmos.

"We have proven that we can bleed together to save the world," Azazel declared, leaning across the mahogany table with a broad, infectious grin. "Now, we need a stage where we can compete without tearing the world to pieces. A stage where gods, devils, angels, and heroes can test their strength, settle old rivalries, and entertain the masses under strict, civilized rules."

Sirzechs leaned forward, resting his chin on his hands, his amber eyes gleaming with interest. "You are proposing a global Rating Game tournament."

"Not just global, Sirzechs—universal," Azazel corrected, tapping the center of the map with his pen. "The Azazel Cup. A worldwide tournament open to every pantheon across existence. Olympus, Asgard, the Hindu pantheon, the Jade Emperor, Egyptian pharaohs, and our Three Factions. Seventy-two teams competing in mythological battlefields under strict piece-value rules."

Riser Phenex sat in his high-backed leather chair, his fingers lightly tapping the armrest as he reviewed the preliminary tournament outline.

A faint, confident smile touched his lips.

The battle against Trihexa had concluded Arc 8. The apocalypse beast had been sealed deep beneath the oceanic bedrock, and the living benchmark of Great Red had been witnessed in person. The survival of their world was no longer in question.

Now, a grander, more magnificent stage beckoned—a global colosseum where the strongest warriors in mythological history would clash for supremacy.

"An excellent proposal, Governor," Riser said, his baritone calm and decisive. "House Phenex will enter our full peerage. Let the pantheons bring their finest champions; we will show them how fire burns at the summit."
"""

# ==============================================================================
# CHAPTER 193
# ==============================================================================
ch193_title = "The Azazel Cup Announced"
ch193_content = """
The grand amphitheater in Lilith was packed to the highest vaulted rafters with delegates, ambassadors, and high-ranking dignitaries from every major realm across creation.

Under the towering stained-glass dome of the royal assembly hall, the seating galleries were a breathtaking showcase of mythological diversity. Delegations of golden-armored Greek hoplites under the standard of Olympus sat adjacent to fierce Asgardian valkyries draped in white furs. Hindu ascetics radiating divine solar prana conversed with Egyptian sun-priests, while angelic observers from Heaven sat in harmonious proximity to fallen angel researchers from Grigori.

At the center of the circular arena floor, Governor General Azazel stood at a polished obsidian podium, wearing a dark three-piece suit that sat slightly crooked on his broad shoulders.

Magical scrying crystals and broadcast mirrors hovered in rotating orbits above his head, transmitting his image and voice live to billions of viewers across the human, devil, angelic, and mythological realms.

"Ladies, gentlemen, gods, devils, and assorted primordial horrors," Azazel's voice boomed through the amphitheater, amplified by acoustic runes until it resonated with theatrical charisma. "For thousands of years, our various pantheons have settled disputes by throwing lightning bolts, summoning tidal waves, and devastating entire mortal continents. We have fought over pride, territory, and ancient grudges until we were nearly wiped out by the beast of the apocalypse."

Azazel paused, sweeping his arms wide as a grin broke across his rugged face.

"Well, the era of pointless blood-feuds is officially dead!" Azazel announced to thunderous cheers. "We survived the end of the world, and now we fight for what really matters: glory, international bragging rights, and a frankly obscene amount of prize money! Welcome to the Azazel Cup: the first Worldwide Rating Game Tournament in recorded history!"

The entire amphitheater erupted into a deafening roar of applause, stamping boots, and clashing shields that shook the stained-glass dome.

In the private VIP box overlooking the arena floor, Riser Phenex sat in a plush velvet armchair, his legs crossed comfortably, his amber eyes calm and observant as he watched the spectacle below. He wore an immaculate, tailored black suit with a crimson silk tie and gold cufflinks bearing the twin firebird crest. Beside him sat Ravel, her fingers dancing swiftly across the glowing screen of an alchemical data tablet.

"The registration numbers are extraordinary, brother," Ravel reported, her voice crisp and focused despite the noise. "Seventy-two teams have officially submitted their registration scrolls. Every major mythological pantheon has entered at least one elite squad, and several independent mercenary groups and heroic factions have qualified through regional trials."

"A crowded field," Riser remarked, taking a slow sip of chilled sparkling wine from a crystal flute. "Who holds the top seeding?"

"The tournament committee has established four primary seeds," Ravel explained, turning her tablet to show him the projected brackets. "Team Olympus, led by Ares's champion phalanx; Team Asgard, featuring Thor's elite einherjar; Team Agni, representing the solar vanguard of the Hindu pantheon; and Team Ddraig, registered under Rias Gremory and Issei Hyoudou."

Riser smiled faintly, looking through the glass at the arena floor where Azazel was currently explaining the terrain generation rules.

"And House Phenex?" Riser asked.

"We have been assigned as the sovereign wildcard of the premier bracket," Ravel answered with a proud, beaming smile. "Our team is registered as **Team Sol Phenex**. All fifteen of your retainers stand fully certified under the tournament piece-value regulations."

Karlamine and Yubelluna stood behind Riser's chair, their expressions sharp and eager.

"A worldwide tournament," Karlamine murmured, her hand resting against her rapier hilt. "We will be trading blows with mythological champions who have never witnessed our fire."

"Then we will ensure their education is thorough, Karlamine," Riser said, setting his wine flute aside. "Let the games begin."
"""

# ==============================================================================
# CHAPTER 194
# ==============================================================================
ch194_title = "A Global Stage for Pantheons"
ch194_content = """
The strategic briefing room of the Phenex estate in Lilith was illuminated by the soft, multi-colored light of a hovering holographic projection.

At the center of the mahogany table, a three-dimensional magical map rotated smoothly, displaying the complex bracket architecture of the Azazel Cup. Seventy-two team crests were arranged in four preliminary quadrants, branching inward toward the grand championship ring that would be constructed above the dimensional boundary sea.

Ravel Phenex stood at the head of the table, her blonde twin-tails swaying as she used a slender brass pointer to highlight the primary danger zones.

"The tournament committee has finalized the operational rule set," Ravel briefed the assembled peerage. "Unlike domestic Rating Games, which take place within localized virtual replicas of cities or forests, the Azazel Cup utilizes artificial pocket dimensions generated by Ajuka Beelzebub's Keter Formula. Each arena encompasses an area of over one hundred square leagues, featuring dynamic environmental hazards including volcanic calderas, frozen tundras, ancient labyrinthine ruins, and gravity-inverted skies."

"And the victory conditions?" Siris asked, leaning forward with her arms crossed over her broad chest, her meteoric greatsword resting against the wall behind her chair.

"Elimination occurs through three standard methods," Ravel answered crisply. "First: total physical or magical incapacitation, verified by the automated medical teleportation anchors. Second: voluntary surrender signaled by the team King. Third: ring-out beyond the dimensional boundary wards. Killing blows are strictly prohibited; any attack that would result in permanent soul destruction triggers an automatic emergency extraction that forfeits the offending team."

"A civilized rule set," Yubelluna observed, her crystal staff resting across her knees. "It allows for full martial lethality without the lingering diplomatic complications of permanent casualties. Lord Ajuka's spatial algorithms are truly remarkable."

Ravel tapped her brass pointer against the northern quadrant of the bracket, where a gleaming bronze crest depicting a Spartan helmet and crossed spears rotated slowly.

"Our first-round matchup has been drawn," Ravel announced, her tone sharpening with serious tactical focus. "We have been seeded against **Team Spartan Iron**, the premier vanguard squad of Olympus, commanded directly by the war god Ares's primary general, Leonidas II. Their lineup consists of twelve master hoplites equipped with divine bronze breastplates, runic tower shields, and enchanted spears capable of piercing high-tier magical barriers."

Karlamine's grey eyes narrowed with sharp, predatory focus. "A heavy phalanx formation. They will attempt to pin us in a narrow terrain corridor and grind us down with synchronized shield thrusts."

"They will attempt it," Riser agreed, his baritone cutting through the room with calm, sovereign authority.

Riser stood from his high-backed chair, walking slowly to the edge of the tactical projection. He looked at the Spartan crest, then turned his gaze toward his fifteen retainers.

"Ares believes that war is defined by brute momentum, bloodlust, and stubborn armor," Riser said, his amber eyes burning with steady, golden fire. "He forgets that bronze melts when exposed to the heat of the sun. In our domestic games, we fought to teach our peers humility; in this tournament, we fight to demonstrate to the entire mythical cosmos that House Phenex is an apex power."

Riser placed his hand upon the tactical map, his aura flaring in a brief, brilliant pulse of solar light that illuminated the faces of every retainer.

"Review the terrain telemetry," Riser commanded. "Hone your weapons, calibrate your alchemical canisters, and rest well tonight. Tomorrow, House Phenex steps onto the global stage."

"For the Phoenix King!" the peerage answered in unison, their voices ringing with absolute, unbreakable resolve.
"""

print("Checking and verifying Batch 19 (Chapters 185-194)...")
chapters = [
    (185, ch185_title, ch185_content),
    (186, ch186_title, ch186_content),
    (187, ch187_title, ch187_content),
    (188, ch188_title, ch188_content),
    (189, ch189_title, ch189_content),
    (190, ch190_title, ch190_content),
    (191, ch191_title, ch191_content),
    (192, ch192_title, ch192_content),
    (193, ch193_title, ch193_content),
    (194, ch194_title, ch194_content),
]

for num, title, text in chapters:
    full_text, words = verify_chapter(num, title, text)
    path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")

print("\nBatch 19 verified and saved successfully!")
