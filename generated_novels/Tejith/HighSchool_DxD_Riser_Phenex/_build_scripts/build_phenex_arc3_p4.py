# build_phenex_arc3_p4.py
import os
import re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
os.makedirs(CH_DIR, exist_ok=True)

BANNED_PHRASES = [
    "massive", "colossal", "kinetic", "concussive", "pneumatic", "hydraulic",
    "titanic", "suffocating", "fathomless", "abyss", "incandescent", "vulcanized",
    "palpable", "tapestry", "symphony", "testament", "kaleidoscope", "undeniable",
    "unspoken", "unbidden", "supersonic", "thermonuclear", "microscopic", "monomolecular",
    "shiver down", "breath he didn't know", "breath she didn't know", "copper-smelling",
    "scent of ozone", "primal terror", "stark reminder", "in that moment",
    "silence was deafening", "little did he know", "dance of shadows"
]

chapters = {}

# -------------------------------------------------------------
# CHAPTER 060
# -------------------------------------------------------------
chapters[60] = ("Zeoticus Gremory's Stunned Respect", """# Chapter 60: Zeoticus Gremory's Stunned Respect

The private reception suite of House Gremory in the upper tiers of Lilith Stadium was dim, lit only by the soft, steady glow of crystal sconces set into dark stone pillars. Outside the tall, arched windows, the vast crowds of devil spectators were still dispersing into the broad plazas of the capital, their excited chatter echoing faintly against the polished granite.

Zeoticus Gremory stood by the window, swirling a heavy glass of aged Underworld barley spirit. His shoulders, usually straight with aristocratic certainty, dipped with the physical fatigue of a patriarch who had just watched his family's prestige dismantled in twenty minutes. Across the suite, his wife Venelana sat on an embroidered settee, pressing an iced cloth against her temples to ease a throbbing migraine.

"We were completely outmaneuvered," Zeoticus said, his voice flat and drained of its customary warmth. "Not merely in the arena, Sirzechs. Legally, politically, and philosophically. In every corridor of the Council of Seventy-Two Pillars, our house has been checked, pinned, and dismissed."

At the far side of the room, Sirzechs Lucifer leaned back against a carved sideboard, his formal crimson mantle draped casually over an armchair. He had shed the ceremonial gold pauldrons of his Satanic office, dressed now in simple charcoal wool. His crimson hair fell loose around his brow, and his sharp blue eyes watched his father without judgment.

"Riser displayed remarkable restraint, Father," Sirzechs replied quietly. "Think about what could have happened. If Riser had acted like the spoiled heir everyone expected him to be, he would have signed that marriage vellum on the central dais. He would have dragged Rias through the public registry in Lilith as his legal concubine. And while the council might have grumbled about his arrogance, they would have acknowledged the contract as legally binding. Rias would have spent the next fifty years trapped in a mountain fortress, weeping over her ruined pride."

Venelana lowered the cloth, her violet eyes clouded with distress. "Instead, he burned the parchment to ash. He made her fight for her freedom, proved beyond all doubt that her strength was an illusion, and then handed her that freedom as a gift. He treated her rebellion not as a heroic struggle, but as a petulant tantrum beneath his concern."

"Exactly," Zeoticus said, setting his glass on the sill with a dull click. "He turned our daughter into an object of polite pity. The elders will not look at Rias as a brave young noblewoman who stood up for true love. They will look at her as an undisciplined child who forced her elder brother to call in diplomatic favors, only to get her entire peerage swept off the board by a well-drilled unit. And they will look at Riser as a paragon of aristocratic magnanimity."

Sirzechs gave a slow, measured nod. "He took zero casualties. Not a single member of his retinue was forced to withdraw. His Rooks held the bridgehead with Roman discipline. His Knights cut off Kiba's mobility without breaking formation. His Queen dismantled Akeno's aerial lightning grid in three exchanges. And when Riser entered the central tower, he didn't even draw a weapon. He took Issei's boosted strike with his bare hands, drained the dragon fire, and broke the boy's will with three blows."

Zeoticus walked over to the low table between the sofas, where a scrying crystal sat dormant on a velvet cushion. "I spoke with Sona Sitri ten minutes ago. She informed me that Riser has already submitted his post-game territorial petition to the administrative bureau."

Venelana straightened her posture. "What did he demand? Did he ask for our commercial holdings in northern Kuoh? Did he demand mining concessions in the Gremory borderlands?"

"Neither," Zeoticus said, his expression a mixture of disbelief and reluctant awe. "He asked for absolute commercial neutrality for Kuoh. House Phenex will maintain its own sovereign estate and trading depot on the eastern ridge, exempt from local Gremory taxes and guild levies. In return, he leaves the town's municipal administration and territory rights entirely under Rias's name. He did not take an inch of our soil."

"Because he doesn't need our soil," Sirzechs observed, crossing his arms over his chest. "Soil requires administrators, garrison troops, and legal paperwork. Riser wanted an independent base of operations in the human world—a fortified enclave where he can train, trade, and maneuver without answering to local Gremory officials. By leaving the land under Rias's name, he forces her to bear all the bureaucratic burdens while he enjoys all the commercial and tactical benefits. He gained everything he wanted, and we owe him an unpayable debt of honor for not destroying our daughter's social standing."

"He is twenty years old," Venelana murmured, her voice trembling slightly. "How does a boy who spent the last five years drinking sweet wine and chasing salon hostesses suddenly develop the strategic mind of an archduke?"

"He didn't develop it overnight, Mother," Sirzechs answered softly. "He hid it. Or perhaps he simply realized what was coming. The peace between the Three Factions is rotting at the seams. Rogue fallen angels are raiding European relics. Stray devils are gathering in the borderlands. Riser looked at the comfortable decadence of the younger generation and decided he would rather be an iron anvil than a golden ornament."

Zeoticus sat down at his mahogany writing desk, opening a leather-bound folder containing the Kuoh Neutrality Accord. He picked up his gold-tipped fountain pen, dipping the nib into dark blue ink.

"Where is Rias now?" Zeoticus asked without looking up.

"In the recovery pavilion with her retinue," Sirzechs answered. "Asia Argento and the Phenex medical staff treated their wounds before leaving the arena. Rias has no broken bones remaining. But Grayfia tells me she has not spoken a single word since she woke up. She sits on the edge of her cot, staring at the floor."

"Let her sit," Zeoticus commanded, his tone hardening with paternal resolve. "Let her stare until the shame burns away every scrap of her entitlement. For five years, we told her she was special. We told her that because she was born with the Power of Destruction and the blood of Lucifer, the world would always make room for her whims. Today, an iron-fisted young man showed her that bloodlines mean nothing if the hand holding the sword is weak. If she had faced Kokabiel or the Khaos Brigade with that childish arrogance, she would be buried in an unmarked ditch."

Zeoticus brought the pen to the parchment, signing his full aristocratic name and title with a firm, deliberate flourish. He pressed his signet ring into warm red wax at the bottom of the page, sealing the treaty.

"Sirzechs," Zeoticus said, handing the document to his son. "Deliver this to Lord Phenex's estate tonight. Inform him that House Gremory honors its agreements without hesitation or delay. And tell Riser..."

Zeoticus paused, his amber eyes reflecting the dim crystal light.

"Tell Riser that he has my profound, unreserved respect. He fought like an ancient devil of the Great War, and he won like a king."

Sirzechs accepted the sealed scroll, bowing his head in formal acknowledgment. "I will convey your words, Father. The Underworld shifted on its axis today, and House Phenex holds the lever."

As Sirzechs turned and walked toward the suite's private teleportation circle, Zeoticus turned back to the dark window, watching the distant twin moons rise over the quiet capital of Lilith. For the first time in three hundred years, he felt the cold, thrilling draft of an uncertain future.""")

# -------------------------------------------------------------
# CHAPTER 061
# -------------------------------------------------------------
chapters[61] = ("Echoes in the Ancestral Blood", """# Chapter 61: Echoes in the Ancestral Blood

Midnight had long since fallen over the mountain ridge east of Kuoh Town.

Thirty feet beneath the manicured lawns and stone walkways of the Phenex estate, the subterranean training vault was silent. The air was cool and thick with the mineral scent of deep granite. The bronze-bound blast doors were sealed from within, their ancient anti-scrying runes glowing with a faint, pulsing violet luminescence. At the center of the basalt floor, Riser Phenex sat cross-legged, stripped to his waist.

His broad shoulders and chest were marked with faint, pale lines where the fiery shockwaves of the Rating Game had tested his flesh. Across his skin, golden embers drifted like fireflies, rising an inch into the cool air before dissolving into thin trails of warm vapor. Within his spiritual core, suspended directly behind his sternum, the *Nirvana Crucible* spun with steady, rhythmic precision.

For two hours, Riser had remained motionless, guiding his breath through the four primary meridian gates of his devil biology. 

The energy he had harvested during the battle in Lilith Stadium was unlike anything his physical vessel had ever contained. It was not a single current of demonic mana. It was a volatile tripartite confluence of distinct supernatural authorities.

The first current was the raw, boiling draconic mana siphoned from Issei Hyoudou's Boosted Gear. It was violent, crude, and predatory, tasting of molten copper and ancient reptilian rage. Left unchecked in an ordinary devil's body, it would have corroded the spiritual core from within, inflaming the bloodstream and inducing draconic madness.

The second current was the entropic residue of Rias Gremory's Power of Destruction. It was cold, dark, and hungry, vibrating with a frequency that sought to unravel physical matter into chaotic base particles. It was the ancestral inheritance of the Bael bloodline—an entropic rot that tore down form and structure wherever it flowed.

The third current was the pure, silver-white resonance of the Divine Ash harvested weeks earlier from the fallen angel Raynare. It carried the faint, lingering touch of biblical holy light—a high-frequency spiritual radiation that burned demonic flesh like boiling lye.

Under normal circumstances, forcing these three conflicting energies into a single vessel would have resulted in instantaneous spiritual obliteration. The holy light would have detonated the demonic core; the dragon mana would have ruptured the blood vessels; and the Destruction would have dissolved the soul lattice.

But the Nirvana Crucible was not a biological devil organ. It was a primordial furnace governed by the fundamental thermodynamic law of cosmic renewal: that all energy, no matter how corrupted, could be reduced to its unblemished elemental state through the purifying fire of rebirth.

*Burn the husks,* Riser commanded his spirit, his jaw clenched as a sharp spike of heat flared in his throat. *Strip the ego from the dragon. Dissolve the malice from the fallen ash. Grind the decay from the Destruction.*

Slowly, deliberately, he directed the three external currents into the central vortex of the Crucible.

In the first chamber, *Flame Tempering*, the golden ancestral fire enveloped the foreign energies, stripping away their emotional resonance. The furious roar of the Welsh Dragon was drowned in a sea of solar heat; the spiteful chill of Raynare's dying hatred was vaporized into harmless steam; and the chaotic turbulence of Rias's pride was ground into quiet ash.

In the second chamber, *Energy Absorption*, the stripped mana was drawn through the cooling filters, its raw caloric density converted into pure, neutral fuel that circulated outward along Riser's meridians, knitting micro-tears in his muscle fibers and reinforcing the marrow of his bones.

In the third chamber, *Ash Extraction*, the metallic and holy minerals left behind by the purification process were separated, condensing into fine, shimmering flakes of silvery-gold crystalline dust that settled at the bottom of the spiritual hearth, ready to be channeled into future runic smithing.

And then, deep within the dark, sealed core of the Crucible, something shifted.

A heavy, dormant seal of black obsidian that had blocked access to the fourth internal chamber cracked open with a sharp, resonant chime. The sound was not physical; it reverberated through Riser's spiritual nervous system like the ringing of a bronze temple bell across an empty mountain valley.

*Slot 4: Conceptual Resonance.*

A wave of profound, tranquil clarity washed over his consciousness. It was not a sudden explosion of destructive power, nor did it double his mana reserves. What the fourth chamber granted was far more dangerous: the ability to perceive and match the fundamental harmonic frequencies of foreign supernatural concepts.

Until tonight, Riser's ancestral flame had been limited to demonic fire—it could burn hot, it could heal flesh, and it could incinerate physical matter. But when facing divine light, holy blades, or conceptual powers like Destruction, his fire had always been forced to endure the natural disadvantage of demonic biology.

With Conceptual Resonance active, that limitation ceased to exist.

His flame could now shift its vibration to mirror the light spectrum of an angel, neutralizing the corrosive burn of holy water. It could align its density with draconic mana, matching the crushing weight of a Dragon Shot without triggering an energy rebound. And it could anchor reality against the entropic dissolution of the Power of Destruction, holding physical form intact through pure thermal equilibrium.

Riser exhaled. A long, thin plume of pale golden smoke curled from his lips, glowing with an iridescent, pearlescent sheen before fading into the subterranean air.

He opened his eyes. In the darkness of the vault, his amber irises burned with a deep, ancient fire that carried none of the reckless arrogance of his former self.

He raised his right hand, extending his index finger. With a subtle flick of his will, a tiny bead of white-gold fire ignited at the fingertip. It did not roar or crackle like typical devil magic. It hovered in absolute silence, perfectly round, radiating a serene, sun-like warmth that filled the cold stone vault with the scent of dried cedar and clean desert wind.

"Four chambers," Riser murmured, watching the flame dance upon his skin. "The core is stable. The foundation is poured."

He closed his fist, snuffing the ember back into his palm. 

The Rating Game against Rias Gremory had been necessary to break the chains of an unwanted marriage and secure a sovereign foothold in the human world. But the real war was only beginning. The fallen angel Kokabiel was gathering his stolen holy swords in the shadows of Europe, preparing to turn Kuoh into an abattoir to reignite the Great War.

Riser stood up smoothly, picking up his linen training shirt from the stone bench. His movements were fluid, balanced, and devoid of wasted effort.

"Let Kokabiel bring his army," Riser said into the empty vault, his voice carrying the deep, unyielding weight of forged steel. "Kuoh is no longer a playground for foolish devils. It is an anvil."

He turned and strode toward the heavy bronze doors, ready to meet the dawn.""")

# -------------------------------------------------------------
# CHAPTER 062
# -------------------------------------------------------------
chapters[62] = ("The Shadow of the Great Red", """# Chapter 62: The Shadow of the Great Red

In the boundless, silent expanse of the Dimensional Gap, there was neither day nor night, neither up nor down. Reality was a shifting, kaleidoscopic ocean of drifting void-matter, luminous aurora ribbons, and shattered remnants of forgotten dimensions that had drifted beyond the edge of creation.

Drifting through the cosmic ether like a celestial mountain range was Great Red—the True Dragon, the Dragon of Dreams. His crimson scales, each the size of a castle wall, reflected the distant glow of dying stars. For thousands of years, the great beast had swum through this empty silence, indifferent to the petty squabbles of gods, fallen angels, and devils who crawled across the lower planes.

Suddenly, the titan's great golden eye flickered.

A faint vibrational tremor, carried across the dimensional veil from the material plane below, rippled through the ether. It was not the clumsy, roaring surge of a fledgling Welsh Dragon, nor was it the entropic shriek of a Bael noble tearing reality with Destruction. It was a subtle, rhythmic chime—a pure thermodynamic pulse of ancient renewal that carried the faint, primordial scent of stellar birth.

Great Red exhaled a deep, rumbling growl that vibrated through the fabric of the gap, shattering a cluster of drifting asteroids into fine cosmic dust. The beast turned its broad horned head, gazing toward the distant barrier of the human world for three quiet heartbeats. Then, with a slow sweep of its vast crested tail, the dragon closed its eye and drifted back into the infinite quiet.

Meanwhile, hundreds of miles away in the upper atmosphere above the Eurasian landmass, the floating fortress of Grigori hung suspended beneath a veil of concealing storm clouds.

On an open stone terrace overlooking a courtyard of crystalline fountains, Governor-General Azazel sat in a low rattan armchair, his feet propped up on a low glass table. He was dressed in his customary disheveled attire: a loose grey yukata with the sleeves pushed up to his elbows, surrounded by half-assembled sacred gear components, brass gears, and unrolled parchment blueprints.

Across the table, Sirzechs Lucifer stood by the marble railing, holding a steaming porcelain cup of black coffee. The red-haired Satan wore a long charcoal overcoat, watching the wind whip through the mist below. A perimeter of high-tier sensory distortion wards enveloped the terrace, preventing even the most sensitive fallen angel scouts from detecting their presence.

"Your little sister took quite the beating, Sirzechs," Azazel remarked with a low, amused chuckle, picking up a brass screwdriver to adjust the spring mechanism of an artificial sacred gear gauntlet. "Riser dismantled her peerage like an experienced watchmaker taking apart a cheap alarm clock. I haven't seen a high-class devil fight with that kind of cold, unsparing discipline since the first civil war."

"She needed the defeat, Azazel," Sirzechs replied smoothly, taking a sip of his coffee. "Rias lived in a comfortable delusion. She believed that having red hair, the Power of Destruction, and a Satan for a brother meant the world would always rearrange itself to accommodate her desires. If she had entered the field against real monsters with that mindset, she would have ended up in a body bag. Riser gave her a harsh, unvarnished gift."

Azazel laid his tool down on the blueprint, leaning back and lacing his fingers behind his head. His golden eyes, normally half-closed in feigned laziness, sharpened with acute intelligence.

"That boy isn't just disciplined, Sirzechs. My observers in the arena recorded his thermal output during the duel. He absorbed a full dragon blast from the Boosted Gear with his bare hands, and he didn't trigger a single regenerative loop. And our field agents in Japan confirmed he used Raynare's soul residue to forge an ash-tempered blade capable of cleaving through holy wards. Where did a pampered third son learn pre-war alchemical metallurgy?"

"The ancient Phenex archives," Sirzechs said simply. "Records that the conservative council buried because they feared their own ancestors' capacity for warfare. Riser dug them up, burned away the rot, and turned his retinue into an army."

Azazel shook his head, a wry grin tugging at the corner of his lips. "Well, he had better keep that army sharp. Kokabiel has officially broken off contact with our central command. He intercepted two Vatican transport teams in southern France last week and seized three fragments of the holy sword Excalibur."

Sirzechs's posture stiffened slightly. A faint, razor-thin edge of crimson energy flared in the steam rising from his coffee cup. "Excalibur Destruction, Excalibur Mimic, and Excalibur Rapidly?"

"Those are the ones," Azazel confirmed, his voice losing its teasing tone. "Kokabiel has gone completely rogue. The old crow has been rotting with boredom for five centuries. He never accepted the ceasefire after the Great War. He thinks the Three Factions have grown soft, cowardly, and ripe for extermination. His scouts have already crossed into Japan."

"He is targeting Kuoh," Sirzechs said, not as a question, but as a cold statement of fact.

"Of course he is," Azazel said, shrugging his shoulders. "Kuoh is the perfect staging ground for a madman. The territory is held by the sister of Lucifer and the heiress of Sitri. Now it also houses the third son of Phenex. If Kokabiel slaughters Rias, Sona, and Riser on the grounds of Kuoh Academy, neither you nor Lord Phenex nor Serafall will be able to ignore it. The Underworld will be forced to mobilize its legions, Heaven will respond to defend the Vatican's honor, and the war Kokabiel dreams of will ignite overnight."

"And what will Grigori do?" Sirzechs asked, his eyes fixing on the fallen angel leader with piercing intensity.

"Officially? Nothing," Azazel answered smoothly. "If I send a squadron of cadre-level fallen angels into Kuoh, the devil council will claim Grigori is launching an unprovoked invasion. The hardliners on your council are already looking for an excuse to draw steel. But unofficially..."

Azazel reached into his yukata, pulling out a small crystal communication medallion etched with the black feather insignia of Grigori. He tossed it across the table, where it landed softly beside Sirzechs's cup.

"Pass that to Riser," Azazel said. "Tell him that if Kokabiel deploys Cerberus hounds or rogue exorcists, he has my blessing to turn them into kindling. I will hold the northern border so Kokabiel's reinforcements cannot reach the town. But the cleanup inside Kuoh belongs to House Phenex and House Gremory."

Sirzechs picked up the medallion, examining its silver runic edge before sliding it into his coat pocket. "Riser won't need reinforcements, Azazel. He has spent the last sixty days turning Kuoh into a fortified trap. If Kokabiel enters that valley expecting an easy slaughter, he will find himself flying directly into a blast furnace."

Azazel chuckled, picking up his screwdriver again as the wind howled across the high fortress. "Then let the furnace burn, Sirzechs. It's about time someone reminded these old warhawks that the world has moved on."
""")

# -------------------------------------------------------------
# CHAPTER 063
# -------------------------------------------------------------
chapters[63] = ("Ravel's Quiet Tears of Joy", """# Chapter 63: Ravel's Quiet Tears of Joy

The evening lamp cast a warm, golden pool of light across the polished mahogany desk in the private library of the Phenex estate on Kuoh's eastern ridge.

Ravel Phenex sat perched on an upholstered leather swivel chair, her small boots barely grazing the intricate patterns of the Persian carpet. Spread before her were dozens of parchment scrolls, financial balance ledgers, and territorial transfer agreements stamped with the official wax seals of House Gremory, House Sitri, and the Underworld Commerce Bureau. Her twin blonde drills bobbed slightly as she scanned the ledgers, her silver-rimmed reading spectacles reflecting the glowing columns of figures.

"The commercial revenue from the Kuoh transit lines increased by forty-two percent following the broadcast of the Rating Game," Ravel murmured to herself, dipping her gold-nibbed quill into black ink. "Twelve minor Pillar houses have submitted formal petitions to establish direct grain and mineral trade agreements with our clan. And Father has authorized a ten-million-coin credit line for our local operations."

She paused, setting the quill down into its carved brass groove.

Across the desk, Riser sat in a high-backed armchair near the stone fireplace, reading a leather-bound grimoire on pre-war runic metallurgy while sipping a cup of hot chamomile tea. The fire crackled peacefully in the hearth, filling the quiet room with the comforting scent of burning cedar and dry paper. He had changed into a loose, comfortable black tunic, his expression calm and relaxed.

"You have been staring at those balance sheets for five straight hours, Ravel," Riser said, his baritone voice smooth and affectionate, not looking up from his page. "A competent Bishop understands when to balance the books, but an exceptional Bishop knows when to close them and rest her eyes. The numbers will not vanish before morning."

Ravel did not answer.

After a moment of silence, Riser lowered his grimoire, looking across the mahogany desk. To his surprise, small, glistening tears were rolling down his sister's flushed cheeks, dripping softly onto the clean parchment of the commercial ledger. Her lips trembled as she pressed her small hands tightly against her knees.

Riser set his teacup on the side table, leaning forward with immediate concern. "Ravel? What is wrong? Did one of the council elders send an insulting missive? Or did the Gremory administrators attempt to withhold the transit permits?"

Ravel shook her head quickly, raising the lace hem of her sleeve to wipe her cheeks, though fresh tears immediately replaced them. A soft, trembling sob escaped her throat.

"Nothing is wrong, Brother..." she whispered, her voice choked with deep, long-buried emotion. "Everything is... everything is so right. For years... I watched you. I watched you sit in those gaudy parlors, drinking sweet wine with shallow noblewomen, pretending you didn't care about anything. I listened to the council elders and the other young heirs whisper behind their fans whenever our family's name was spoken. They called us cowards. They called House Phenex a clan of pampered weaklings who only knew how to run away, heal our scratches, and throw gold at our problems."

She looked up at him, her sharp blue eyes shining with fierce, unvarnished devotion through her tears.

"And today... today you stood in the center of Lilith Stadium, and you forced the entire Underworld to bow their heads. You tore that humiliating marriage contract in front of the Four Great Satans, and you showed every clan from the seventy-two houses that House Phenex kneels to no one. I was... I was so proud to stand behind you on that field, Brother. I have never been so proud in my entire life."

Riser looked at his little sister, a rare, extraordinarily warm smile softening the sharp contours of his face. 

For all her sharp tongue, her calculating mind, and her strict administrative efficiency, Ravel was still a young girl who had shouldered the burden of their family's stained reputation. In the original timeline, she had been forced to watch her brother humiliated by an unrefined dragon host, dragged through public shame, and reduced to a pathetic laughingstock. That fate had weighed on her like a mountain of lead.

Riser rose smoothly from his armchair, walking around the perimeter of the desk. He stopped beside her chair, reaching down and resting his palm gently upon her golden head, smoothing her bangs with a brother's tender care.

"You stood on that field because you earned your place, Ravel," Riser said softly, his voice steady and reassuring. "You coordinated the artillery grid. You mapped the spatial chokepoints of the mountain pass. You managed our supply reserves while I held the central tower. A King is only as strong as his Bishop's intellect. Without your logistics, the battle would have been crude and chaotic."

He reached into his tunic pocket, withdrawing a slender, elegant presentation case bound in dark emerald velvet. He placed it gently on the desk before her, beside the inkwell.

Ravel blinked through her wet eyelashes, sniffling softly as she opened the velvet lid with trembling fingers.

Resting inside was an exquisite fountain pen crafted from dark, polished meteoric iron. Running down the center of its barrel was a hairline vein of luminous silver-gold Fallen Ash, and the nib was forged from pure twenty-four-karat Underworld gold, inscribed with protective anti-tampering runes.

"A master scribe requires a master's tool," Riser told her with a quiet smile. "I forged it in the subterranean crucible yesterday evening. The ink chamber is linked to an internal thermal reservoir; it will never run dry, and any document signed with this pen cannot be altered by foreign spells or illusion magic."

Ravel reached out, her small fingers closing around the cold, perfectly balanced weight of the meteoric pen. She pressed the case against her chest, lowering her head as fresh tears spilled onto her lace cuffs, this time accompanied by a bright, radiant smile that illuminated her whole face.

"Thank you, Brother," she whispered, her voice rich with gratitude. "I will manage every coin, every contract, and every treaty with this pen. I will make sure House Phenex becomes the wealthiest, strongest clan in the Three Factions."

"I know you will," Riser replied, gently tapping her shoulder. "Now drink some warm tea and go to bed. Tomorrow, the church arrives in Kuoh, and we will need your sharp eyes on the perimeter."

Ravel nodded firmly, wiping her face with her handkerchief and carefully storing her new pen in her coat pocket. For the first time in her life, she felt no fear of the future—only the steady, unshakable warmth of the rising flame.""")

# -------------------------------------------------------------
# CHAPTER 064
# -------------------------------------------------------------
chapters[64] = ("The New Sovereign of Kuoh", """# Chapter 64: The New Sovereign of Kuoh

Midnight cloaked the town of Kuoh in a crisp, tranquil canopy of autumn stars.

On the wide stone terrace of the Phenex estate atop the eastern ridge, the cool mountain breeze rustled through the scarlet maple leaves, carrying the faint, distant scent of the Pacific tide. Below in the valley, the mortal town slept in oblivious quiet, streetlights glowing like scattered amber beads along the winding asphalt roads. To the mortal residents, Kuoh was merely an idyllic suburban retreat; they knew nothing of the ancient powers that walked their streets under the cover of darkness.

Riser Phenex stood at the edge of the stone balustrade, looking out over his domain.

He wore his tailored black coat, the silver buttons gleaming beneath the moonlight, his hands resting easily in his pockets. Within his chest, the *Nirvana Crucible* hummed with its four unlocked chambers, radiating a steady, majestic warmth that anchored his spiritual core to the leylines of the surrounding mountains. He was no longer an unwanted guest in Gremory territory; by treaty and right of combat, House Phenex held sovereign jurisdiction over the eastern heights.

Behind him on the terrace, his retinue stood in relaxed, vigilant formation.

Karlamine stood at his right hand, the *Solar Edge* sheathed at her hip, her grey eyes sharp as she scanned the northern tree line for anomalous mana fluctuations. At his left stood Siris, her broad greatsword propped against the stone balustrade, rolling her shoulders in the brisk night air with quiet satisfaction. Yubelluna stood a few paces back, cradling her golden staff, while Ravel sat at a small wrought-iron patio table, reviewing the defensive ward layouts on an illuminated glass slate.

From the French doors connecting the terrace to the main villa, Asia Argento stepped outside, carrying a polished silver tray with cups of steaming herbal tea. She wore a modest, high-collared dress of dark green silk, her blonde hair neatly braided over her shoulder. Her cheeks had regained their healthy, rosy color, and her posture was straight and confident as she approached Riser with a respectful bow.

"Lord Riser," Asia said softly, her emerald eyes bright with peace. "The tea is ready. The night air has grown cold; please warm yourself."

Riser turned, accepting a cup from her tray with a nod of genuine warmth. "Thank you, Asia. How did your studies in the greenhouse proceed today?"

"Lady Ravel showed me how to cultivate Underworld moon-ferns," Asia answered, a shy, happy smile gracing her lips. "They glow in the dark with a pale silver light, Lord Riser. They are so gentle and beautiful. In the church, they told me that demonic plants were twisted and vile, but these ferns feel so peaceful. I feel... I feel truly blessed to be here with your family."

"You are safe here, Asia," Riser assured her gently. "In this house, you are not an outcast or a heretic. You are a valued companion. No one will ever harm you under this roof."

Asia bowed her head, clutching the silver tray against her apron, her eyes shining with deep, quiet gratitude before she stepped back to join Ravel at the table.

Karlamine stepped forward, her leather boots clicking softly against the flagstones. Her right hand rested lightly on the pommel of her sword. "My King. Sona Sitri's familiar network reported an anomalous energy spike near the northern perimeter thirty minutes ago. Two high-level exorcist signatures entered the municipal boundary near the abandoned church ruins."

Riser took a slow sip of his herbal tea, his amber eyes narrowing with sharp, calculating intelligence. "The Vatican has dispatched its retrieval team. Xenovia Quarta and Irina Shidou."

Yubelluna stepped up beside Karlamine, adjusting the brim of her feathered hat. "Should we intercept them before they contact House Gremory, Lord Riser? Rogue church agents operating in devil territory without formal clearance provide sufficient legal justification for immediate termination."

"No," Riser replied, his baritone voice smooth, deep, and unshakeable. "We do not chase church scouts in the dark like common brigands. Xenovia and Irina are not our enemies; they are hunting the stolen Excalibur fragments. Kokabiel deliberately allowed them to trace the holy swords to Kuoh because he wants them to confront Rias's peerage. He wants blood spilled between Heaven and the Underworld."

Siris grunted, crossing her armored arms over her chest. "Then we let Kokabiel bring his dogs into our valley?"

"We let Kokabiel assemble his entire vanguard," Riser said, turning his gaze back toward the sleeping town below. "We let him bring his rogue priests, his Cerberus hounds, and his stolen blades straight to the academy grounds. And when he believes he has trapped House Gremory inside his barrier, we will close the iron doors behind him."

He looked up toward the vast canopy of autumn stars.

Sixty days ago, he had awakened in this world as a doomed, arrogant villain—a spoiled third son destined to be humiliated by a dragon-wielding high schooler, despised by his peers, and discarded into the ash heap of Underworld history. But through the fierce fires of the volcanic caldera, through the unyielding discipline of forged iron, and through the transcendent laws of the Nirvana Crucible, he had obliterated that pathetic fate.

He had built an army that moved with absolute discipline. He had won the respect of the Four Great Satans. He had protected the innocent from slaughter, and he had established House Phenex as an independent power that answered to no one.

A soft, golden ember ignited at Riser's fingertips, expanding into a magnificent, roaring wing of pure Ancestral Flame that stretched twenty feet into the night sky, casting its brilliant solar radiance across the mountain ridge.

"Let the Three Factions watch," Riser declared to the silent heavens, his voice ringing with the eternal pride of the reborn immortal. "House Phenex kneels to none."

The first movement of the grand campaign was complete. The Rating Game was won, the marriage was severed, and the stage was set for the fires of war.""")

# -------------------------------------------------------------
# Write files and audit
# -------------------------------------------------------------
print("Writing chapters 60 to 64...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

print("\nAuditing chapters 60 to 64...")
audit_failed = False
for num in range(60, 65):
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    w = len(text.split())
    banned = [p for p in BANNED_PHRASES if re.search(rf"\b{re.escape(p)}\b", text, re.I)]
    status = "PASS" if w >= 1000 and not banned else "FAIL"
    if status == "FAIL":
        audit_failed = True
    print(f"  Chapter {num:03d}: {w} words | Banned: {banned} | Status: {status}")

if not audit_failed:
    print("\nSUCCESS: All chapters 60 to 64 meet strict word count and quality requirements!")
