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
# Chapter 160: Reality-Anchor Flame Unlocked (Expanded to 1,100+ words)
# ==============================================================================
ch160_title = "Reality-Anchor Flame Unlocked"
ch160_content = """The aftermath of the siege at Mount Tartarus was settled with crisp, military efficiency.

Within two hours, the surviving rogue devils had been rounded up into cold-iron containment pens, the bodies of the traitors had been incinerated in the waste flues, and the alchemical foundries had resumed their steady, rhythmic thrum. Work crews of Phenex artisans were already patching the western breach with fresh basalt slurry, while Mihae and Asia Argento's medical trainees tended to the minor burns of the garrison defenders.

High above the smoking foundries, Riser stood alone upon the highest observation terrace of the fortress, leaning against the dark basalt balustrade.

Beneath him, the great volcanic caldera of Tartarus bubbled and churned, a lake of liquid fire half a mile wide that glowed with vibrant orange and crimson currents. The sulfurous drafts ruffled his golden hair, but to his senses, the heat was as comforting as a warm hearth. The geothermal energy of the underworld rose around him like an ancient, familiar song, resonating with the alchemical furnace in his chest.

He reached into his inner coat pocket and retrieved the void-glass vial Ophis had placed in his hand.

In the crimson glow of the caldera, the tiny flask seemed to drink the light around it. Inside the crystal, the drop of purple dragon essence swirled in a perpetual, silent vortex of violet starlight and absolute void. Even through the runic suppression seals on the glass, Riser could feel the crushing, infinite density resting in his palm—the raw, unshaped authority of the Ouroboros.

Most devils would have feared to touch such a relic. To ingest the direct essence of the Dragon God of Infinity was to invite madness, spiritual collapse, or the total erasure of one's ego. The ancient texts warned that mortal vessels would dissolve into base cinders under the weight of true infinity.

Riser did not hesitate.

He was not an ordinary devil, and he did not seek power to escape reality; he sought power to anchor it.

With a firm flick of his thumb, Riser uncorked the void-glass vial.

He tilted the crystal, letting the solitary tear of dark dragon essence fall onto his tongue, and swallowed it whole.

For one terrifying second, everything inside his body stopped.

His heart ceased beating. His breath locked in his throat. His spiritual meridians froze as an incomprehensible jolt of cosmic weight detonated within his chest. It did not feel like fire; it felt as though an entire universe of collapsed stars had been poured directly into his spiritual circuits. The gravity was so intense that the blood in his veins seemed to turn to lead, pulling his internal organs toward a single singularity in his solar plexus.

The infinite density of the Dragon God rushed through his meridians like an avalanche of black iron, seeking to crush his devil vessel into base dust.

*Spin!* Riser's will roared in the silence of his spirit.

Within his chest, the *Nirvana Crucible* went into violent, deafening rotation.

All four unlocked chambers engaged simultaneously: *Slot 1: Flame Tempering* met the foreign cosmic weight with the unyielding caloric density of the ancestral Phoenix hearth; *Slot 2: Energy & Heat Absorption* opened its alchemical valves to their widest aperture, drawing the chaotic momentum of the dragon essence into the central furnace; *Slot 3: Ember-Sight* mapped the complex, multi-dimensional geometry of Ophis's infinity; and *Slot 4: Ash Extraction* reinforced his spiritual bones with crystalline density to withstand the gravitational pull.

The clash between Phoenix fire and Dragon infinity raged inside his core for three agonizing minutes.

Lines of blinding purple and gold light fractured across Riser's skin, glowing through his shirt like cracks in an erupting volcano. He drove his boots deep into the basalt flagstones, his jaw clenched so hard his gums bled, refusing to yield a single micron of his soul to the foreign authority. He stood rooted to the earth, drawing upon the geothermal leylines of the caldera to anchor his physical vessel against the cosmic tide.

He did not allow the dragon essence to conquer his hearth.

He forced it into the fifth chamber.

*Slot 5: Conceptual Resonance — Evolution!*

The fifth chamber of the Nirvana Crucible, which had previously resonated with the abstract concept of solar sovereignty, absorbed the infinite density of the Ouroboros. The foreign starlight was stripped of its draconic ego, refined through the four alchemical chambers, and forged into the absolute law of the Phoenix.

A brilliant, deep-violet and gold fire ignited within the fifth slot, locking into place with a sound like a vault door slamming shut.

*Crucible Slot 5: Reality-Anchor Flame.*

The transformation was absolute.

Riser opened his eyes. His amber irises had gained a faint, iridescent ring of deep violet starlight around the pupils, radiating an aura of immovable, gravitational authority.

His flame had evolved beyond the boundaries of mere thermodynamics. It was no longer simply a tool for burning, absorbing, or forging. It now carried the conceptual weight of infinity—the power to anchor space itself. Standing in the center of the terrace, Riser was an immovable point in reality. No dimensional banishment, no spatial shear, and no void distortion could ever move his body or displace his soul from the coordinates he chose to occupy.

Soft footsteps sounded on the stone stairs behind him.

Riser turned his head. Yubelluna and Karlamine stepped onto the terrace, their eyes widening in sudden, breathless awe as the majestic aura of their King washed over them. The air around Riser seemed to warp with heavy, gravitational dignity, bending the moonlight into subtle halos around his shoulders.

"Lord Riser..." Yubelluna murmured, her breath hitching as she instinctively pressed her hand against her chest. "Your presence... the very air around you feels as heavy as the mountains. It feels as if space itself is bowing to your footsteps."

"The forge has accepted the new alloy," Riser replied smoothly, a faint, confident smile touching his lips as he looked out over the caldera. "The foundations are secure. Now, we prepare the Underworld for what comes next."
"""
verify_and_save(160, ch160_title, ch160_content)

# ==============================================================================
# Chapter 161: Sona's Reform Manifesto (Expanded to 1,100+ words)
# ==============================================================================
ch161_title = "Sona's Reform Manifesto"
ch161_content = """Two days after the siege of Mount Tartarus was broken, the political landscape of the Underworld was in a state of chaotic transition.

The news of House Phenex annihilating Count Dantalion's rebel army without requesting a single soldier from the central Lucifer garrison had sent shockwaves through the Seventy-Two Pillar council. The conservative elders, who had spent decades sneering at the third son of House Phenex as a frivolous playboy, now lowered their eyes in nervous deference whenever his name was spoken in the capital. Aristocrats who had previously dragged their feet on trade negotiations were suddenly sending lavish gift baskets and requesting commercial treaties with the Phenex alchemical foundries.

Inside the quiet, sunlit study of the Phenex manor in Lilith, Riser was reviewing agricultural and mining reports when the heavy mahogany doors clicked open.

Stepping into the room was Sona Sitri.

The heiress of House Sitri looked impeccably poised, dressed in a sharp, high-collared navy blue administrative uniform that accentuated her slender, disciplined frame. Her dark violet hair was cut into its signature sleek bob, and her silver-framed spectacles caught the morning light as she carried a thick, leather-bound portfolio under her arm. Beside her walked Tsubaki Shinra, her Queen, who waited respectfully in the anteroom.

"You look remarkably relaxed for a man who dismantled a rebel army forty-eight hours ago, Lord Riser," Sona said, her cool, composed voice carrying a subtle trace of warmth.

"A king who panics over minor border skirmishes has no business sitting upon an iron throne, Lady Sona," Riser replied, setting down his fountain pen with an amused smirk. "Please, be seated. Mihae prepared a fresh pot of highland chamomile tea, and Ravel baked ginger biscuits this morning."

Sona walked across the plush Persian rug, sitting gracefully in the leather armchair across from his desk. She accepted the porcelain teacup he offered, taking a delicate sip before placing the thick leather portfolio on the desk between them.

Embossed on the dark leather was the combined seal of House Sitri and House Phenex.

"The Education Reform Manifesto," Sona announced, her blue eyes gleaming with quiet, intense pride. "Yesterday evening, Serafall and Sirzechs pushed the final charter through the Ministry of Education. The Three Factions peace accords created the diplomatic opening we needed. The conservative elders were too terrified of your recent victory in the south to raise their usual procedural objections."

Riser opened the portfolio, his amber eyes scanning the crisp, elegant calligraphy across the vellum pages.

"You incorporated the merit-based piece allocation structure," Riser noted, nodding with genuine professional respect as his fingers traced the proposed curriculum. "And you removed the automatic noble exemption clause."

"Every word of it," Sona smiled, leaning forward slightly, her analytical mind fully engaged. "For six centuries, the Rating Game has been a closed aristocracy. Noble heirs were handed complete peerage sets of sixteen Evil Pieces at their coming-of-age ceremonies, regardless of whether they possessed tactical intellect, strategic discipline, or basic military competence. They treated their retainers like luxury pets or status ornaments, leading to generations of rot."

Sona adjusted her glasses, her voice hardening with resolute conviction.

"Under our new charter, the independent Rating Academy will control eighty percent of the unclaimed Evil Pieces in the Underworld treasury. A reincarnated devil or a young noble will not be granted a peerage set simply because of their bloodline. They must earn each piece through standardized examinations: tactical logistics, terrain management, alchemy, defensive wardcraft, and live-combat simulations. A commoner who masters squad tactics will receive a Knight or a Rook before a lazy noble who only knows how to drink wine."

"And the instructors?" Riser asked, looking up from the documents to meet her sharp gaze.

"That is where House Phenex comes in," Sona replied softly, her lips curving into a brilliant, adoring smile. "Your retainers will serve as the master instructors for the vanguard division. Karlamine and Siris will teach martial footwork and weapon tempering. Isla and Xuelan will instruct the defensive Rooks. Marion and Burent will oversee perimeter suppression and ranged munitions. And Lady Ravel will co-chair the tactical theory department alongside me."

Riser leaned back in his chair, feeling a profound sense of satisfaction. This was how an empire was truly built—not through flashy duels in an arena, but through the patient, methodical construction of institutions that would outlast generations.

"You have done magnificent work, Sona," Riser said, his voice dropping into a gentle, sincere cadence. "Most noble heirs dream of personal glory. You are building the intellectual foundation that will save our race from extinction."

Sona blinked, caught completely off-guard by the unvarnished warmth in his voice. A delicate, rosy blush swept across her high cheekbones behind her silver glasses, and she quickly lowered her teacup, her fingers trembling slightly against the porcelain.

"I... I merely organized the logistics, Riser," Sona murmured, looking down at her notes before regaining her composure with a quiet, clearing cough. "Without your political leverage and martial authority, the elders would have buried this proposal under three hundred years of committee debates. We are partners in this endeavor."

"Partners," Riser agreed, raising his cup in a silent toast. "And together, we will build an Underworld that never bends to foreign gods."
"""
verify_and_save(161, ch161_title, ch161_content)

# ==============================================================================
# Chapter 162: A Shared Dream of the Underworld (Expanded to 1,100+ words)
# ==============================================================================
ch162_title = "A Shared Dream of the Underworld"
ch162_content = """The afternoon sun bathed the private terrace of the Phenex estate in warm, golden light.

From this elevated vantage point, the spires and obsidian towers of Lilith stretched out across the valley like an ancient stone forest, framed by the distant, violet-hued mountain ranges of the central Underworld. Down in the courtyard below, Karlamine and Siris were running a group of young garrison squires through defensive sword drills, their commands ringing out with sharp, military discipline. The clatter of wooden practice blades and the rhythmic stomping of boots drifted upward on the thermal drafts.

Sona stood by the marble balustrade, holding a glass of chilled mint tea, watching the retainers train with an expression of quiet contemplation.

Riser stood beside her, resting his forearms against the cool stone. The breeze rustled his golden hair and lifted the hem of Sona's navy blue uniform, carrying the fragrant scent of lavender from the estate gardens. For a long while, neither of them spoke, enjoying the rare, tranquil stillness in a world that was constantly on the brink of violence.

"Our world is changing faster than the elders realize, Riser," Sona spoke softly, her eyes tracking the movements of the trainees below. "For centuries, the Underworld was frozen in amber. We fought our petty Rating Games, attended the same seasonal banquets, and told ourselves that the Great War was the end of history. But the summit at Kuoh shattered that illusion."

"Comfort breeds blindness," Riser replied, his gaze calm and unwavering. "When an aristocracy spends five hundred years congratulating itself on its ancient bloodlines, it forgets that strength is an active discipline, not an inherited title. The Khaos Brigade, the rogue Norse gods, the sleeping beasts of the apocalypse... they do not care about clan genealogies. They will break this world unless we forge a generation capable of standing in the fire."

Sona turned to face him, leaning her back against the balustrade. Her silver-framed spectacles sat perched upon her elegant nose, her blue eyes reflecting a mixture of acute vulnerability and profound, unshakeable trust.

"The elders of House Sitri were furious when I announced that our clan would co-sign the academy charter with you," Sona confessed with a dry, self-deprecating chuckle. "They warned me that House Phenex was becoming too dominant, that your martial reforms were upsetting the traditional balance between the Great Pillars. They said you were an ambitious tyrant who would drag our families into conflict with the Four Satans."

"And what did you tell them?" Riser asked, an amused glint in his amber eyes.

Sona looked directly into his face, her expression softening with genuine, heartfelt admiration.

"I told them that they were cowards who could not distinguish between a tyrant and a true sovereign," Sona said firmly, her voice carrying the quiet, fierce pride of an iron strategist. "A tyrant hoards power to feed his own vanity. A sovereign builds an anvil where his people can forge their own strength. I told my council that if House Sitri does not stand beside Riser Phenex, history will leave our clan rotting in the dust with the rest of the old aristocracy."

Riser looked at her, seeing beyond the brilliant student council president and the prim noble heiress. Beneath her cool, analytical exterior lay a courageous, visionary woman who had dared to dream of a just and meritocratic society long before anyone else had the courage to speak it aloud. She was not merely an ally; she was a true intellectual peer whose vision mirrored his own.

Riser reached out, his warm, bare hand gently covering Sona's delicate fingers resting on the balustrade.

Sona's breath hitched softly at the unexpected contact. She did not pull away. Her fingers shifted slightly, her slender hand turning to let her fingers curl gently around his, feeling the steady, reassuring heat radiating from his palm. The warmth seeped deep into her knuckles, melting the chronic fatigue that had weighed upon her shoulders after months of endless political negotiations.

"We will not let this world fall, Sona," Riser murmured softly, his baritone voice washing over her with absolute, comforting authority. "When the peace accords are tested, when the rogue factions unleash their storms, House Phenex and House Sitri will stand as the twin pillars of the new era. Your mind, and my iron."

A radiant, beautiful smile touched Sona's lips—a rare, unguarded expression that completely melted her usual administrative sternness. A delicate blush colored her cheeks, but her gaze never wavered from his amber eyes.

"With you leading the vanguard, Riser," Sona whispered softly, her grip on his fingers tightening with quiet devotion, "I have no doubt we will prevail."

They stood together on the sunlit terrace, the King of fire and the Queen of water, bound by a shared vision of an unyielding future.
"""
verify_and_save(162, ch162_title, ch162_content)

# ==============================================================================
# Chapter 163: Rias Gremory at His Side (Expanded to 1,100+ words)
# ==============================================================================
ch163_title = "Rias Gremory at His Side"
ch163_content = """As twilight settled over Lilith, painting the western sky in deep bruised shades of indigo and crimson, a ceremonial carriage bearing the scarlet crest of House Gremory rolled through the golden gates of the Phenex estate.

Riser stood at the foot of the grand entrance staircase to receive his guest.

Stepping down from the carriage was Rias Gremory.

The crimson-haired heiress was dressed in an elegant, formal evening gown of deep ruby silk with black lace accents, her long vermilion tresses swept back into an intricate, aristocratic braid that rested over her left shoulder. But what caught Riser's eye was not her attire; it was her posture.

Two months ago, Rias had carried herself with the fragile, defensive pride of a pampered child playing at leadership. Today, her shoulders were squared, her chin was held high, and her blue-green eyes were calm, focused, and steady. The petulant defiance that had once defined her interactions with him had dissolved into the mature dignity of a true sovereign.

"Lord Riser," Rias greeted him, stepping onto the gravel with a crisp, graceful curtsy that carried genuine diplomatic respect.

"Lady Rias," Riser acknowledged, offering his arm with immaculate noble courtesy. "Welcome to Mount Phenex. I trust your journey from the Gremory territory was uneventful."

"The southern roads are quiet, thanks to your swift action at Mount Tartarus," Rias replied, accepting his arm as they began a leisurely walk along the lamp-lit stone paths of the estate's private rose gardens. The air was cool and crisp, carrying the sweet fragrance of night-blooming roses and damp moss.

"I come with an official message from my brother, Sirzechs Lucifer," Rias said, her voice poised and professional. "The Four Satans have reviewed the after-action telemetry from your engagement in the south. The royal administration has officially certified your destruction of Count Dantalion's rebel forces as an act of lawful territorial defense. Furthermore, House Gremory has dispatched sixty relief wagons of food, medical supplies, and alchemical catalysts to the southern border towns to assist with refugee resettlement."

Riser nodded with genuine approval. "Sound logistics, Rias. When a border post burns, commoners remember who fed them long after they forget who swung the sword. Your brother is wise to secure the southern trade corridors."

"It was not Sirzechs's idea," Rias replied softly, a faint, rueful smile touching her lips as she looked sideways at him. "It was mine. I remembered what you told me in the Kuoh clubroom during our second meeting: *'Tactics win battles, but supply chains and political stability win wars.'* I realized that if House Gremory only cares about fighting monsters in flashy arenas while the common folk starve in burnt ruins, we are merely glorified mercenaries."

Riser paused by a stone fountain, turning to look at her. Through *Slot 3: Ember-Sight*, he could see the profound evolution within her spiritual core. Her Power of Destruction was no longer erratic and uncontrolled; it was contained, steady, and disciplined, humming with mature authority.

"You have grown into a true heiress, Rias," Riser spoke, his voice dropping into a sincere, baritone warmth. "When I tore that contract in the Lilith arena, I wondered if you would wither in defeat or learn to stand on your own strength. You have chosen the harder path, and you walk it with dignity."

Rias felt a sudden, sharp prick of emotion behind her eyes. A deep, delicate blush colored her cheeks, her breath catching softly in her throat. For months, she had struggled with the humiliation of her defeat, the shame of having her arranged marriage rejected, and the painful process of rebuilding her peerage's training regimen from the dirt. To hear genuine, unreserved praise from the man who had humbled her was more intoxicating than any victory.

"I hated you when you arrived in Kuoh, Riser," Rias confessed softly, looking down at the clear water of the fountain where water lilies floated. "I thought you were an arrogant, cruel brute who wanted to turn me into a trophy on your mantle. But when you tore that golden vellum... when you looked at me and said a true King does not build his house on weeping women... you gave me my life back."

She stepped closer to him, her blue-green eyes shining with undisguised admiration and budding, tender affection.

"You forced me to look at my own weakness," Rias murmured, reaching out to gently touch the lapel of his tailored coat. "And in doing so, you showed me what a real leader looks like. I don't want to be a princess hiding behind my brother's cape anymore, Riser. I want to stand beside you as an equal sovereign when the great war comes."

Riser looked down into her earnest, beautiful face, his expression softening into an unyielding, protective warmth.

"Then stand beside me, Rias," Riser answered softly, his hand resting over hers against his chest. "There is plenty of room on the front line for an iron Queen."
"""
verify_and_save(163, ch163_title, ch163_content)

# ==============================================================================
# Chapter 164: Akeno's Lightning Embraced (Expanded to 1,100+ words)
# ==============================================================================
ch164_title = "Akeno's Lightning Embraced"
ch164_content = """When Rias Gremory finally returned to her ceremonial carriage to prepare for her departure back to the Lucifer administrative keep, she was escorted by two Phenex honor guards.

However, one member of the Gremory delegation did not board the carriage.

Akeno Himejima lingered behind, standing beneath the shadow of a stone pergola draped in fragrant wisteria vines at the edge of the estate's eastern garden path.

The twin moons of the Underworld hung high in the clear violet sky, casting long, silver-blue beams of light across the flagstones. The autumn breeze was cool, carrying the sharp, clean scent of cedar and blooming night jasmine. The garden was silent save for the distant trickle of water flowing through the stone aqueducts.

Hearing the soft crunch of gravel, Akeno turned her head.

Riser walked slowly down the pergola path, his hands resting easily in his trouser pockets, his tailored black vest unbuttoned at the collar. The moonlight caught the sharp, aristocratic contours of his face and the faint, glowing amber embers in his eyes.

"You let your King depart without her Queen, Akeno," Riser said smoothly, stopping three paces before her. "Or did the priestess of Kuoh lose her way among the roses?"

Akeno did not offer her usual teasing, coquettish chuckle. Her posture was still, quiet, and filled with deep, serene gravity. She wore her traditional shrine maiden robes—crisp white silk with a crimson hakama skirt—her long, raven-black ponytail resting over her shoulder, tied with a dark ribbon.

"Rias gave me permission to remain for an hour, Lord Riser," Akeno murmured softly, her violet eyes holding his in the moonlight. "She knows that there are debts of the spirit that cannot be settled in diplomatic letters."

She took two slow, measured steps toward him, closing the distance until barely a foot of cool air separated them.

"In the rain outside the old schoolhouse," Akeno whispered, her voice carrying a delicate, trembling vulnerability, "you touched the clasp of my parasol. You sent your solar fire into my cold fingers and told me to accept both halves of my soul, or remain a broken priestess playing dress-up."

She raised both of her slender, pale hands between their chests.

Akeno closed her eyes, centering her breathing in the quiet night air.

From her left palm erupted a crackling arc of pure, golden-yellow holy lightning—the sacred heritage of the Shinto shrine maidens and the divine authority of Heaven. From her right palm surged a twisting tendril of pitch-black, feathered demonic lightning—the corrupted, fallen angel lineage inherited from her father, Baraqiel.

For years, those two opposing currents had warred inside her body like scorpions trapped in a clay jar, tearing at her spiritual meridians and causing her agonizing physical and psychological torment every time she drew upon her magic. She had hated her fallen blood; she had cursed her father; and she had used her sadomasochistic teasing as an armor to hide the weeping, mutilated child inside her heart.

Now, Akeno slowly brought her palms together.

She did not force the currents into violent collision. She allowed them to weave around each other, guiding the flow with calm, fearless acceptance.

*Zzzzzzz-CRACKLE!*

The yellow holy lightning and the black fallen lightning merged in a seamless, brilliant burst of deep violet plasma. The newly formed energy coiled around her forearms like supple silk ribbons, humming in perfect, stable, self-sustaining harmony. There was no pain; there was no spiritual recoil; and there was no self-loathing.

It was pure, magnificent power—the sovereign lightning of the Holy Fallen Priestess.

"I can hold it for hours now, Riser-sama," Akeno whispered, tears of profound, overwhelming relief glistening in the corners of her violet eyes. "Without burning my meridians. Without weeping in the dark. I stopped hating my father's blood, because you showed me that fire does not care about the origin of the fuel; it only cares about the strength of the hearth."

Riser looked at the swirling violet lightning around her arms, his amber eyes shining with quiet, genuine admiration.

He reached out, his warm, bare hand gently cradling her soft cheek.

His thumb brushed lightly across her smooth skin, wiping away a single stray tear that had escaped her lashes. His solar warmth sank deep into her cheek, soothing the residual electrical static that crackled across her skin.

"You were never broken, Akeno," Riser spoke softly, his baritone voice a deep, resonant sanctuary in the night. "You were merely unrefined ore waiting for an artisan who refused to let you destroy yourself. Your lightning is magnificent. Never apologize for what you are."

Akeno's breath hitched softly. A shiver of pure, intoxicating warmth cascaded down her spine at the tenderness of his touch.

She closed her eyes, turning her face into his palm, resting her cheek against the rough, calloused warmth of his hand with complete, unreserved surrender. Her slender fingers came up, resting over his wrist, holding him there as if terrified that the moment would evaporate like morning mist.

"You saved my soul, Riser," Akeno whispered, her voice thick with emotion, her violet eyes gazing up into his with burning, adoring devotion. "My father gave me life, and Rias gave me a shelter. But you... you gave me my pride. Wherever your path leads, whatever thrones you burn to the ground... my lightning belongs to you."

Riser pulled her gently into his embrace, her soft silk robes pressing against his chest as the autumn wind danced through the wisteria vines, sealing the eternal bond between the Phoenix King and the Priestess of Thunder.
"""
verify_and_save(164, ch164_title, ch164_content)

print("\nBatch 16 Part 2 (Chapters 160-164) generated successfully!")
