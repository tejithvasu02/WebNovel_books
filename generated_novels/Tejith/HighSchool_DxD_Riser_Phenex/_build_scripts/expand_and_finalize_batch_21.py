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
# CHAPTER 205
# ==============================================================================
ch205_title = "Divine Authority Refined"
ch205_content = """
In the private VIP recovery lounge allocated to Team Sol Phenex beneath the grand arena, the atmosphere was tranquil, cool, and filled with the quiet aroma of freshly brewed sencha.

Riser Phenex sat cross-legged upon a raised tatami mat, his eyes closed in deep spiritual concentration. He had removed his formal coat, leaving him in a clean white silk shirt with the sleeves rolled up to his forearms. His breathing was slow, rhythmic, and perfectly attuned to the geothermal heartbeat of the earth.

Inside his spiritual vessel, the Nirvana Crucible was spinning with radiant, majestic perfection.

The second-round clash against Team Agni had provided an unprecedented alchemical harvest. The sacred Vedic flame he had absorbed through Slot 2 and refined through Slot 4 had not merely replenished his reserves; it had permanently enriched his foundational fire. A golden-vermilion ring of sacred purification now encircled the outer perimeter of the stone vessel, imbuing his ancestral Phenex flame with a cleansing authority capable of burning away spiritual curses, mental illusions, and soul-binding hexes.

Within the intricate architecture of the crucible, all five chambers operated in flawless synchronization:
Slot 1 held the ancestral flame, tempered by dragon-blood and refined solar essence.
Slot 2 processed external thermal absorption, acting as an unyielding vortex against enemy fire.
Slot 3 maintained the all-seeing ocular lattice of Ember-Sight, scanning dimensional layers with crystalline clarity.
Slot 4 sustained the Ash Extraction and runic solar matrix, channeling Uruz for unyielding strength and Sowilo for radiant dawn.
Slot 5 anchored reality itself through the dense conceptual resonance inherited from the Luciferian bloodline.
Above them all, Slot 6 shone as the Crown of the Sol Phoenix, ready to project coronal flares capable of vaporizing divine barriers.

He was no longer just an immortal who regenerated from physical wounds; his fire had acquired the divine property of spiritual sanctity.

A soft click of the mahogany door announced the arrival of Sona Sitri.

The heiress of House Sitri carried a black lacquer tray bearing a tall glass pitcher of iced peach tea and two crystal tumblers garnished with fresh mint leaves. She wore her tailored Sitri council uniform of deep navy blue, her silver-framed glasses catching the warm lantern light as she stepped gracefully into the room.

"Two rounds completed, two dominant victories, and zero injuries across all fifteen retainers of your household," Sona said, a proud, radiant smile illuminating her composed features as she set the tray upon the low table. "The sports broadsheets in Lilith and Grigori are running out of superlatives. The betting parlors have shortened your odds of winning the entire tournament to three-to-two."

Riser opened his amber eyes, offering her a faint, appreciative smile as he accepted a glass of iced tea. "Odds are for gamblers and spectators, Sona. A warrior who pays attention to betting lines has already lost focus on the next blade."

Sona sat gracefully upon the tatami mat beside him, smoothing her pleated skirt with slender fingertips. "I expected nothing less from you. But the entire Underworld is celebrating your performance. By dismantling the champions of Olympus and the Hindu pantheon without shedding a drop of blood, you have elevated the international prestige of the devil race higher than it has been in five centuries."

"How is the Gremory bracket progressing?" Riser asked, taking a slow, refreshing sip of the peach tea.

Sona pulled up an illuminated magical pad, projecting a floating holographic feed of the western tournament quadrant. "Issei and Rias are currently competing in their quarter-final match against Team Valkyrie, the third-seeded squad of Asgard. The battle has entered its final phase."

Riser turned his gaze toward the holographic projection, watching the red-armored silhouette of the Red Dragon Emperor moving across a simulated snowy tundra with disciplined, mature footwork.

"The boy is no longer swinging with blind fury," Riser observed with genuine approval. "He maintains his center of gravity, coordinates his thrusts with Kiba's speed, and lets Xenovia anchor his flank. He fights like a true commander now."

"Because you set the standard, Riser," Sona said softly, her violet eyes shining with deep tenderness as she looked at him. "When you defeated him in Kuoh, you did not break his spirit; you gave him a model of what true nobility requires. Issei sees you as the benchmark he must reach."

Riser smiled faintly, looking out through the lounge window toward the colosseum sky. "Then let us see if his dragon scales can hold their edge when the semi-finals arrive."

Sona leaned slightly closer, her shoulder lightly brushing his. "Our analysts have been cross-referencing your mana output during the match against Agni. The international observers were stunned by the lack of collateral damage. Usually, high-level solar combat scorches the arena into glass, destroying the protective wards and endangering the front rows. Yet your domain localized every single thermal spike within a five-yard perimeter of your targets."

"True mastery is containment, not reckless dispersal," Riser noted, turning his glass in his hand. "Any fool with an evil piece or a sacred gear can detonate enough energy to level a city block. It takes discipline, patience, and rigorous internal refinement to direct that same power into a needle that pierces only the enemy's core while leaving the surrounding flagstones untouched."

"And that discipline is why House Sitri stands proudly beside House Phenex," Sona replied, adjusting her glasses with a contented sigh. "My sister Serafall sent a message through the royal courier thirty minutes ago. She said the Four Satans have never felt more united. For decades, the Great Houses bickered over minor trade routes and border jurisdictions in the outer territories. But seeing our peerages sweep through this tournament with immaculate cooperation has silenced the reactionary factions."

"The old guard respects only strength, Sona," Riser murmured, his voice laced with the quiet authority of an undisputed sovereign. "They spent centuries reminiscing about the ancient civil wars because they had no present victories to celebrate. We are giving the devil race a future that does not depend on past ghosts."

Ravel and Yubelluna entered the chamber shortly after, each carrying tactical dossiers stamped with the seal of the Rating Game Commission.

"Brother," Ravel said with a crisp, formal bow, her blonde drill curls swaying gracefully over her shoulders. "The tournament organizers have finalized the semi-final roster. Team Valkyrie has officially yielded to House Gremory, locking the western bracket. Our own semi-final match has been scheduled for the prime evening slot beneath the grand starlight canopy."

"And our opponent?" Riser inquired, placing his glass upon the lacquer tray.

Yubelluna stepped forward, her dark violet eyes glittering with sharp, predatory focus. "Team Tiamat. Led directly by Crom Cruach, the Karma Dragon King. The ancient dragons have swept their side of the bracket with absolute physical dominance. They have not conceded a single point."

Riser rose to his feet, smoothing his white silk shirt as his aura flared with quiet, resolute heat. "Then we give the dragons a match worthy of legend. Let them witness the full dawn of House Phenex."
"""

# ==============================================================================
# CHAPTER 206
# ==============================================================================
ch206_title = "The Gremory Team's Pride"
ch206_content = """
On the holographic display in the recovery lounge, the clash between Team Ddraig and Team Valkyrie reached its dramatic climax.

The simulated battlefield was a harsh, wind-swept glacial plain surrounded by jagged walls of blue ice. The six Asgardian valkyries, clad in winged silver helmets and wielding runic spears of cold-forged iron, had formed an interlocking spear-wheel, attempting to trap Issei Hyoudou in a high-speed rotational crossfire.

In his earlier days, Issei would have panicked, unleashing wildly inefficient bursts of boosted power that drained his stamina in seconds.

Now, guided by the tactical discipline he had absorbed while watching House Phenex operate, the Red Dragon Emperor remained calm. He planted his boots into the packed snow, using the low center of gravity that Riser had demonstrated during their early spars in the Underworld training grounds.

"Kiba, take the left spear tip! Xenovia, split the center!" Issei's voice boomed through the arena audio pickups, crisp, confident, and authoritative.

Kiba Yuuto blurred into motion, his holy-demonic blades deflecting two incoming runic spears with blinding, high-speed parries that allowed Xenovia Quarta to leap forward with her heavy holy sword Durandal. Xenovia's downward cleave shattered the valkyrie shield-lock, creating a clean, three-foot opening directly into the center of the Asgardian formation.

Issei did not hesitate.

With a short, controlled burst of his Welsh Dragon booster thrusters, he accelerated into the pocket, his crimson gauntlet glowing with concentrated crimson dragon mana.

"Dragon Shot: Piercing Burst!" Issei roared.

Instead of unleashing a wide, destructive explosion that would tear up the terrain, Issei fired a compact, needle-thin beam of red plasma that struck the valkyrie captain's breastplate with pinpoint precision. The shockwave lifted the captain off her boots, depositing her cleanly outside the arena boundary ring without causing internal bone damage.

The remaining valkyries lowered their weapons, bowing their heads in honorable submission as the referee crystal sounded the match conclusion.

"Team Ddraig advances to the semi-finals!" the broadcast announcer cheered, accompanied by roaring applause from the spectator stands.

In the arena below, Issei retracted his dragon helmet, his brow covered in sweat, but his expression radiant with mature, hard-earned pride. He stepped up to the Asgardian captain, extending his hand to help her to her feet with a respectful, chivalrous smile, before raising his fist to salute Rias and his cheering teammates.

In the Phenex recovery lounge, Sona closed her magical pad with a pleased, triumphant smile.

"A clean victory in under six minutes," Sona said, turning to Riser. "Issei has grown into a warrior worthy of his sacred gear. House Gremory has earned their place among the elite four."

Riser stood from the tatami mat, walking to the balcony railing overlooking the stadium floor. "Rias has guided him well. She stopped treating him like a pampered servant and allowed him to face the forge. When young devils are given high standards and genuine discipline, they rarely fail to rise."

Ravel and Karlamine entered the lounge, their faces bright with battle anticipation.

"The tournament committee has announced the semi-final draw, brother," Ravel reported, presenting her ledger. "Our match is scheduled for the night session under the starlight ceiling. We have drawn Team Tiamat."

Riser's amber eyes sharpened with intense, predatory focus. "The Dragon Kings."

"Yes," Karlamine confirmed, her hand resting against her rapier hilt. "Led directly by Crom Cruach, the Karma Dragon King. The strongest dragon alive beneath Ophis and Great Red. He has fought without weapons, relying purely on petrified dragon bone, ancient draconic aura, and brute physical power. In his previous three matches, he shattered opposing teams within two minutes."

"Crom Cruach is an old warrior from the dawn of mythology," Riser said, his baritone steady and reflective. "He does not fight for gold, territory, or political favor. He fights because combat is the only language his ancient soul understands. Facing someone like that requires more than tactical cleverness; it demands unyielding spiritual presence."

"Will we deploy the full retainers vanguard?" Siris asked, stepping into the lounge behind Karlamine, her broadsword strapped securely across her shoulders.

"Every single one of you has trained for this level of competition," Riser replied, his gaze sweeping over his gathered household. "Our Knights will match their draconic agility. Our Rooks will anchor the perimeter against their breath weapons. Our Pawns will execute tactical containment, while Yubelluna and our Bishops control the aerial geometry. We do not fight as isolated heroes; we fight as an unbroken peerage."

Yubelluna stepped forward, her dark violet hair catching the lantern light as she inclined her head. "The tactical formations are already committed to memory, my King. Isla has reinforced her basalt tower shield with layered Uruz runes, and Xuelan's frost-cestus has been calibrated to absorb high-temperature draconic exhaust. We will hold the perimeter while you take the center."

Ravel opened her tactical ledger, displaying the energy dispersal patterns of Crom Cruach's earlier bouts. "Notice the frequency of his karma strikes, brother. His draconic aura acts as a gravitational sink, pulling surrounding elemental mana toward his fists before detonating it outward. If our frontline tries to parry his blows directly with standard demonic barriers, the sheer density will crush their shields. That is why Isla's basalt matrix must channel the force into the bedrock rather than attempting to absorb it in midair."

"Precisely," Riser agreed, tapping the screen with a steady finger. "We do not oppose dragon inertia with static rigidity. We ground it, redirect it, and allow the earth to swallow their momentum. Burent, ensure your cold-iron bolts are treated with the liquid nitrogen vials Karlamine brought from the northern vaults. Draconic scale joints become brittle under sudden thermal transitions. A well-placed shot behind the knee joint can break their balance before they complete an acceleration step."

Burent nodded crisply from the doorway, her cold-iron crossbow cradled against her hip. "Target coordinates will be locked via Marion's puppet threads, Lord Riser. We will deny them lateral movement."

"Good," Riser said, his amber eyes flaring with quiet fire. "Take the next two hours to rest, hydrate, and inspect your equipment. When we step onto that lapis lazuli plain, we show all three realms that the fire of House Phenex does not bow to ancient myths."
"""

# ==============================================================================
# CHAPTER 207
# ==============================================================================
ch207_title = "Issei's True Red Dragon Stride"
ch207_content = """
Later that afternoon, as the golden autumn sun cast long shadows across the tournament gardens, Riser walked along the gravel pathways beneath the blossoming wisteria arbors.

A hurried rustle of boots on gravel made him pause.

Turning, Riser saw Issei Hyoudou jogging toward him through the archway, accompanied by Kiba and Asia Argento. The Red Dragon Emperor had washed the snow from his hair and changed into a clean Kuoh Academy blazer, though his crimson Boosted Gear gauntlet remained manifested upon his left arm.

Stopping three paces before Riser, Issei snapped to attention and bowed deeply from the waist—a full, ninety-degree bow of profound, unfeigned respect.

"Lord Riser!" Issei said, his voice ringing with earnest humility. "I wanted to thank you properly before the semi-finals begin."

Riser leaned casually against the stone railing of a marble bridge, looking down at the young dragon with a faint, amused arch of his brow. "Thank you for what, Hyoudou? You won your match with your own fists."

Issei straightened, rubbing the back of his neck with a sheepish grin, but his brown eyes remained completely serious. "During my fight against the valkyries, their captain used a high-speed rotational spear technique that almost caught my blind spot. Three months ago, I would have thrown a wild punch and let them skewer my ribs. But I remembered what you told me after our duel in Lilith: A warrior whose feet leave the earth before his blade is aligned is merely a falling target."

Issei held his crimson gauntlet before his chest, clenching his fist with quiet intensity. "I kept my center of gravity low. I waited for Kiba to create the opening, and I controlled my burst. You taught me how to fight like a real man, Riser. Not just a guy with an overpowered sacred gear, but someone who deserves to protect the people he loves."

Riser studied the boy for a long moment, seeing the steady, mature fire burning in his gaze. The childish arrogance and crude antics that had defined Issei in the past had been completely burned away, leaving behind a young sovereign in the making.

"A good weapon only cuts when the wielder has the courage to hold the edge steady, Issei," Riser said softly, his baritone warm and reassuring. "You did not panic because you trusted your comrades, and your comrades moved because they trusted your command. That is the essence of a true peerage."

Kiba Yuuto stepped forward, offering a graceful, knightly bow of his own. "Lord Riser, your tactical manuals on dual-blade energy circulation helped me stabilize the transition between holy and demonic mana. Without that balance, the Asgardian runic spears would have disrupted my balance during the second exchange. House Gremory is deeply indebted to your guidance."

"Knowledge hoarded in a vault is useless, Kiba," Riser replied, inclining his head slightly. "An alliance is only as strong as its constituent blades. If the Gremory peerage had collapsed against Asgard, it would have reflected poorly on the entire devil vanguard. You fought with honor, discipline, and sharp execution."

Asia smiled warmly, holding her hands together over her chest. "Lord Riser, we were praying for your match tonight. The dragon kings look very fierce on the broadcast screens, but everyone in Kuoh knows that your fire is the warmest and strongest in the world."

Riser let out a soft chuckle, his amber eyes softening as he looked at the former nun. "Thank you, Asia. Your faith does credit to your kind heart."

Issei stepped a pace closer, looking up at Riser with earnest curiosity. "Lord Riser, how do you handle the pressure? When you stand out there in the center of the arena, with two hundred thousand people screaming and the gods watching from their balconies... do you ever feel the urge to doubt yourself?"

Riser gazed out over the shimmering carp pond beneath the bridge, watching the golden fish glide gracefully through the clear water. "Doubt is an indulgence born of vanity, Issei. When a man fights for his own vanity, he constantly wonders whether he looks strong, whether he might fail, whether people will judge him. But when you fight for the people who placed their lives in your hands, vanity disappears. There is only the duty to stand upright so they have a wall behind them. If you keep your eyes on the welfare of your comrades, fear finds no crevice to take root."

Issei listened with rapt attention, absorbing every word as if it were sacred scripture. The Welsh Dragon inside his gauntlet gave a low, appreciative hum of agreement:
"The boy speaks the truth, partner," Ddraig's voice resonated through the jewel. "The Phoenix King has the heart of a true sovereign. Listen to him well."

Turning back to Issei, Riser extended his right hand toward the Red Dragon Emperor.

Issei blinked in surprise, then his face broke into a broad, radiant grin as he reached out and firmly gripped Riser's hand in a warrior's handshake. A brief, harmonious spark of golden solar flame and crimson dragon mana flickered between their palms—a quiet seal of mutual respect between two leaders of the new era.

"Do not let Crom Cruach overwhelm you tonight, Riser," Issei said, his eyes bright with competitive fire. "Because when we meet in the finals, I want to face House Phenex at their absolute peak!"

"Win your own semi-final first, dragon," Riser retorted with a smirk. "The Phoenix King does not wait for slow challengers."

Issei laughed, clapping his right fist into his open left palm with renewed vigor. "We won't lose! Rias has drawn up a strategy against Team Vali, and we are going to fight with everything we have!"

As the trio of Gremory retainers bowed once more and headed toward their preparation rooms, Riser watched their retreating backs with quiet satisfaction. The future of the Underworld was no longer a bleak landscape of decadent nobles and stagnant traditions. It was alive with passion, honor, and unshakeable brotherhood.
"""

# ==============================================================================
# CHAPTER 208
# ==============================================================================
ch208_title = "Sona's Strategic Triumph"
ch208_content = """
In the tactical division of the Azazel Cup, held concurrently in the southern stadium, Sona Sitri led her peerage into combat against Team Anubis—an elite squad of veteran combat mages and divine guardians from the Egyptian pantheon.

The match took place within a simulated desert necropolis, complete with towering sandstone pyramids, limestone labyrinth corridors, and shifting sandstorms imbued with necrotic death-curses.

The Egyptian champions, renowned for their mastery of mummification bindings and soul-draining sand traps, attempted to pin Team Sitri within a narrow tomb corridor, deploying high-tier death wards designed to exhaust the devils' magical reserves.

Yet Sona Sitri did not engage in a battle of attrition.

Standing upon an elevated stone sarcophagus with her tactical ledger glowing with live mana telemetry, Sona orchestrated her retainers with the icy, mathematical precision of a grandmaster moving chess pieces across a board.

"Tsubaki, deploy the third hydro-inversion field at intersection four," Sona commanded calmly through her communication crystal. "Momo, channel your alchemical mist along the ventilation shafts. Saji, hold the center gateway and absorb their spear thrusts with your black dragon cords."

Her retainers responded with clockwork discipline.

Instead of fighting the desert heat, Sona used her profound mastery of water magic to transform the arid air into an inescapable web of pressurized, liquid-dense containment barriers. The dry sand beneath the Egyptians' feet was turned into an alchemical quicksand that trapped their legs, while cascading walls of purified water neutralized their necrotic curses upon contact.

Saji Genshirou anchored the central choke point with remarkable tenacity. His black dragon cords snaked through the sandstone pillars, wrapping around incoming obsidian khopeshes and diverting their force into the bedrock. Whenever an Egyptian warrior attempted to break through the perimeter, Tsubaki Shinra met them with her naginata, using fluid redirection techniques to parry their blows and guide them directly into Sona's waiting water prisons.

Momo Hanakai dispersed a specialized alchemical mist that absorbed ambient heat, lowering the temperature inside the tomb from scorching desert heat to a crisp autumn chill. This sudden drop in temperature disrupted the Egyptian mages' solar invocations, throwing their spell-timings out of sync. In the rear line, Reya Kusaka and Tomoe Meguri maintained perimeter surveillance, ensuring that no shadow-assassins could flank Sona's command platform.

Within seven minutes, the twelve Egyptian champions found themselves completely surrounded, their magical pathways paralyzed by Sona's hydro-locks, their weapons stripped from their hands without a single fatal injury.

"Team Anubis incapacitated by complete spatial containment!" the referee crystal announced. "Victory goes to Team Sitri!"

A roaring ovation swept through the southern stadium as the spectators cheered the intellectual brilliance of the Sitri heiress. Sona adjusted her glasses with a composed, elegant smile, bowing formally to her defeated opponents before leading her unblemished peerage off the field.

In the locker room afterward, Saji collapsed onto a bench, breathing heavily but grinning from ear to ear. "President, those black dragon cords worked like a charm! Absorbing their spear energy felt like catching lightning in a bottle!"

Tsubaki wiped her naginata blade clean with a silk cloth, smiling fondly at the Pawn. "You held the line admirably, Saji. Your dragon cords provided the precise three-second delay President Sona needed to establish the fourth hydro-barrier."

"You all performed exceptionally," Sona said, offering each of them a refreshing sports drink. "Our tactics proved that intellectual preparation surpasses raw brute force every time."

That evening, in the private garden salon of the Phenex estate, Sona sat across from Ravel, comparing tactical notes over cups of warm jasmine tea.

"Your hydro-inversion field was brilliant, Sona," Ravel praised, marking the efficiency metrics on her tablet. "You neutralized an entire divine squad with less than fifteen percent mana expenditure. The academic committee in Lilith is already petitioning to include your containment algorithms in the official school curriculum."

Sona took a delicate sip of tea, her cheeks coloring with modest pride. "A grand strategist only designs the board, Ravel. It was our retainers' discipline that executed the plan. Just as your logistical net allowed Lord Riser to dismantle the Spartan vanguard without a wasted motion."

"Our retainers have trained under the same integrated regimen," Ravel pointed out, turning the screen so Sona could examine the energy expenditure charts. "Look at the cross-comparison between your water containment fields and Isla's basalt barrier formations. The runic frequency curves are nearly identical. By harmonizing our research, we have effectively created a unified tactical doctrine for the Sitri and Phenex houses."

Sona adjusted her silver frames, studying the telemetry with keen intellectual pleasure. "If we deploy this doctrine across the regional defense networks in the Underworld, our garrisons could neutralize hostile incursions with less than half the current budget. The Four Satans would no longer need to maintain high standing armies in the frontier zones."

"And that economic surplus can be channeled directly into the new academies and magical research institutes in Kuoh," Ravel added, her violet eyes twinkling. "Brother has already spoken with Sirzechs Lucifer regarding the charter for the joint vocational institute."

"A school where lineage does not dictate destiny," Sona murmured softly, her eyes distant as she envisioned the future. "For thousands of years, lower-class devils and reincarnated humans were treated as disposable pawns in noble feuds. They were taught only how to obey, never how to think. In our academy, every student will learn spell formulation, tactical geometry, and runic engineering. We will cultivate an entire generation of scholars and innovators who can stand proudly on the global stage."

The two young women shared a warm, knowing smile—the architects of the new Underworld, working in seamless harmony to secure the glory and prosperity of their households.

When Riser entered the salon, draped in his dark ceremonial robes, both Sona and Ravel stood to greet him.

"You fought brilliantly today, Sona," Riser said, placing a warm, appreciative hand on her shoulder. "Your victory demonstrated that true strength does not require brutal bloodshed. You won with intellect, control, and immaculate leadership."

Sona leaned slightly into his touch, her composed facade softening into a radiant smile. "I learned from the best, Riser. Now it is your turn to show the world how the Phoenix King commands the sky."
"""

# ==============================================================================
# CHAPTER 209
# ==============================================================================
ch209_title = "Semi-Finals Under Starlight"
ch209_content = """
When the hour of the semi-finals arrived, the sky above the grand colosseum in Lilith was transformed into an infinite expanse of deep indigo velvet, illuminated by millions of shimmering celestial stars and rotating cosmic nebulae generated by the Keter Formula.

The artificial pocket dimension for this historic clash was designated as The Celestial Plain of Babylon.

It was an awe-inspiring mythological landscape: an expansive plateau of midnight-blue lapis lazuli stone, bordered by towering ziggurat temples adorned with golden astronomical glyphs that pulsed in rhythm with the celestial constellations above. The air was cool, thin, and dense with ancient primordial mana, carrying the heavy scent of crushed frankincense and ozone. Along the borders of the field, ancient basalt columns rose eighty feet into the air, carved with cuneiform incantations that stabilized the spatial boundaries against high-tier apocalyptic energy.

High above in the VIP balconies, the supreme dignitaries of creation were gathered in solemn anticipation.

In the Underworld box, Sirzechs Lucifer leaned over the velvet banister alongside Ajuka Beelzebub. Ajuka's eyes were fixed on his floating analytical matrices, monitoring the ambient mana fluctuations of the plain.
"The compression of draconic aura from Team Tiamat is extraordinary," Ajuka murmured, adjusting his glasses. "Crom Cruach alone generates enough gravitational distortion to warp light by three degrees. If Riser tries to disperse his heat broadly, the dragon's aura will swallow the energy whole."
"Riser will not disperse his heat," Sirzechs replied with quiet confidence. "He understands concentration better than anyone in our realm."

Across the stadium in the Grigori box, Azazel leaned back with a mug of spiced mead, gesturing toward the Norse delegation where Odin and his valkyries were taking bets. "Keep your eyes on the boy's footwork, old man," Azazel shouted over the roar of the crowd. "You are about to see what happens when devil bloodline magic is rebuilt from the ground up."

Across the shimmering lapis lazuli plain, four hundred yards away, their semi-final opponents emerged from the northern starlight.

Team Tiamat.

The squad was an assembly of legendary Dragon Kings and ancient primordial serpents who had reigned over the skies long before the rise of the Three Factions. They possessed physical bodies forged from petrified dragon bone and ancient stardust, their scales radiating dark, dense auras of raw draconic authority that caused the lapis lazuli flagstones beneath their claws to groan under intense gravitational pressure.

At their head stood Crom Cruach, the legendary Karma Dragon King.

Crom Cruach stood in his humanoid-dragon hybrid form, towering seven feet tall. His body was clad in interlocking jet-black scales that absorbed ambient light like a bottomless pit, his broad shoulders flanked by two folded wings of petrified bone. His crimson dragon eyes burned with an ancient, predatory hunger that had slaughtered thousands of gods during the primeval age of the world.

Flanking the Karma Dragon King were five other legendary behemoths:
The Bronze Wyrm of the Euphrates, whose metallic scales ground together with the sound of grinding iron gears;
The Obsidian Hydra of the Nile, its five serpentine heads spitting venomous black mist that hissed against the lapis lazuli floor;
The Thunder Serpent of the Steppes, crackling with violet lightning that arched across its petrified spine;
And two Elder Earth Drakes from the primeval caves of the North, whose muscular forearms were thick as ancient redwood trunks.

Zephon's announcer crystal blazed with brilliant celestial radiance above the ziggurats:

"Cosmic citizens of all realms, welcome to the Semi-Finals of the Azazel Cup!" Zephon's voice shook the firmament. "In the northern sector stands the living terror of antiquity, the unbroken vanguard of dragons: Team Tiamat! Facing them is the sovereign flame of the new era, the undisputed heroes of the Trihexa breach: Team Sol Phenex!"

Over two hundred thousand spectators packed into the colosseum galleries erupted into deafening cheers, waving banners of gold and crimson that fluttered in the night wind. Envoys from Mount Olympus leaned forward in their marble boxes; Norse valkyries held their breath; and the archangels of Heaven watched with solemn anticipation.

Riser stood at the head of his fifteen retainers, his golden ceremonial coat billowing in the turbulent updrafts. His amber eyes burned with absolute, unflinching serenity as he inspected his formation.

To his right stood his Queen, Yubelluna, her staff glowing with gravitational containment matrices.
Beside her stood his two Knights, Karlamine and Siris, their blades drawn and gleaming with high-frequency thermal vibrations. Riser checked the runic balance on Karlamine's rapier, nodding in approval at the precision of the Sowilo carvings.
Behind them anchored his two Rooks, Isla and Xuelan, their basalt shield and frost-cestus locked in defensive perimeter.
At the command hub stood his two Bishops, Ravel and Mihae, managing real-time telemetry and restorative wards.
And across the forward screen operated his eight Pawns: Burent with her heavy cold-iron crossbow, Marion manipulating her web of silver puppet strings, Shuriya balancing her glowing basalt chains, alongside Ile, Nel, Ni, Li, and Mira, ready to execute tactical encirclement.

Exactly fifteen retainers. An unbroken household forged through fire and discipline.

"Remember our doctrine," Riser said, his baritone calm and cutting cleanly through the howling winds of the plain. "We do not rush into their jaws. We control the spacing, exhaust their primordial reserves, and let our runic coordination break their pride. House Phenex stands as one."

"As one!" the fifteen retainers responded in unison, their voices ringing with absolute loyalty.

"Combatants, take your positions! Three... two... one... Match start!"

Crom Cruach let out a guttural, earth-shattering roar that shattered three decorative obelisks along the perimeter of the field.

"Devils!" Crom Cruach's voice boomed across the plain like grinding boulders. "You proved your fire against beasts and mortal champions! Now let us see if your little hearth can endure the wrath of a True Dragon King!"

Riser Phenex stepped forward onto the lapis lazuli stone, drawing his hands calmly from his coat pockets.

"You have lived in the dark for ten thousand years, Crom Cruach," Riser replied, his baritone calm and cutting through the roaring wind. "Step into the light and discover what the sun feels like."
"""

# ==============================================================================
# CHAPTER 210
# ==============================================================================
ch210_title = "Riser Against the Dragon Kings"
ch210_content = """
The velocity of Crom Cruach's charge broke the sound barrier instantaneously.

The Karma Dragon King did not bother with preliminary spells or evasive maneuvering. With a single explosive thrust of his petrified dragon legs, he crossed four hundred yards of lapis lazuli stone in less than half a second, leaving a gouged trench in the floor where the sheer force of his acceleration had pulverized the bedrock.

His right fist, coated in dense, swirling vortexes of pitch-black karma aura, drew back like a siege engine.

The strike carried enough blunt physical force to split a mountain peak in two. The air compressed before his knuckles into a high-pressure sonic cone that screamed like a dying gale.

Riser Phenex did not evade. He did not call upon Isla's shield, nor did he deploy Yubelluna's gravity wards.

He stepped directly into the strike.

Within Riser's chest, Slot 5 and Slot 6 of the Nirvana Crucible locked into flawless alignment. The Reality-Anchor Flame grounded his physical coordinates to the bedrock of the universe, anchoring his mass directly into the dimensional leylines. Meanwhile, the Crown of the Sol Phoenix ignited upon his right fist in a brilliant, white-gold corona of stellar plasma.

Riser drove his bare right fist forward to meet Crom Cruach's dragon strike head-on.

The collision of two supreme sovereigns produced no ordinary sound.

A deafening, bell-like ring of shattered dimensional space rippled across the colosseum, followed by a shockwave of blinding golden and black light that tore through the starlight ceiling. The lapis lazuli flagstones for eighty yards in every direction were pulverized into fine azure dust, exposing the glowing runic foundations of the Keter Formula beneath the arena floor.

The two fighters remained frozen at the point of impact.

Crom Cruach's crimson eyes widened in genuine, startled bewilderment. His seven-foot draconic bulk, which had driven divine phalanxes into the dirt for eons, had been brought to a dead, absolute halt by a young devil noble standing with one foot braced behind him.

The mountain-splitting inertial energy carried by the dragon's fist did not shatter Riser's arm. Instead, through the intricate circulation of Slot 2, the crushing inertial pressure was instantly converted into pure geothermal heat, absorbed into the crucible's outer chamber, and channeled directly into Slot 4's runic matrix to fuel the Solar Crown.

"You... you stopped my karma punch with an unarmored fist?" Crom Cruach growled, his voice trembling with disbelief as his black scales began to smoke under the blistering heat radiating from Riser's knuckles. "No devil has ever possessed physical density comparable to a True Dragon!"

"Your karma carries the weight of past sins, Dragon King," Riser replied, his baritone steady, calm, and utterly unruffled. "You swing with the bitterness of ancient defeats. But the sun recognizes no past. It only brings the dawn."

Riser's left hand snapped forward with blinding speed, delivering a focused palm strike directly into the center of Crom Cruach's chest scales.

"Slot 6: Coronal Pulse!"

The detonation of solar plasma inside the dragon's chest sent Crom Cruach skidding fifty yards backward across the stone, his talons digging deep furrows into the lapis lazuli as he fought to maintain his balance. The black scales over his breastplate were scorched grey, shedding clouds of white steam as the dragon king coughed up a plume of burning sulfur.

High in the spectator gallery, Governor General Azazel leaned over the railing, his jaw slack. "He just traded a direct physical punch with Crom Cruach and pushed the dragon backward! The kid's physical density is completely off the charts! Look at the telemetry—Riser's bone density registered higher than enchanted adamantine!"

Sirzechs Lucifer smiled with quiet, profound pride. "Riser did not just strengthen his muscles, Azazel. Through the Nirvana Crucible, his entire skeletal and muscular system has been reforged with primordial solar density. Striking him is like punching the core of an unyielding star."

Across the plain, Crom Cruach straightened his spine, a savage, ecstatic grin splitting his draconic maw. "Splendid, devil! Absolutely splendid! For five thousand years, gods have run from my knuckles or hidden behind magical barriers! You are the first warrior in ten millennia to meet my punch head-on and make my bones rattle!"

Crom Cruach gathered his dark mana into a secondary ancestral art: "Karma Dragon Maw!"
A spectral, thirty-foot draconic jaw of compressed void-essence snapped shut around Riser's upper torso, seeking to sever his spiritual connection to the earth.

Riser did not flinch. Within his chest, Slot 1 and Slot 4 flared in radiant concert. Bringing his right elbow upward in a clean, sharp rising strike, Riser discharged the Sowilo Runic Matrix directly into the phantom jaw. The white-hot solar dawn shattered the void-teeth like brittle glass, the backdraft forcing Crom Cruach two paces backward with smoke pouring from his nostrils.

Crom Cruach roared, spinning his seven-foot frame to bring his armored tail around in a horizontal whip designed to shatter stone fortifications. The tail cut through the air with a supersonic shriek.

Riser raised his left forearm, meeting the draconic tail with calm precision. The moment the petrified scales made contact with his sleeve, Slot 2 opened like an insatiable thermal maw. The crushing force of the tail-strike was instantaneously drained of its momentum, converted into heat, and circulated through the crucible's fourth chamber. Before Crom could retract his tail, Riser drove a lightning-fast counter-jab directly into the dragon's jaw, snapping his head back with a sharp crack that scattered obsidian tooth fragments across the flagstones.

Crom Cruach flexed his petrified wings, his black aura flaring with twice its previous intensity. The ground beneath his feet began to melt into bubbling obsidian slag as the Karma Dragon King tapped into his deepest primordial reserves.

"Let us see how much fire your vessel can hold, Phoenix King!" Crom roared, leaping forward once more in a blur of black lightning, his claws tearing through the air in a flurry of lethal combinations.

Riser shifted his stance, his golden coat billowing as white-hot embers danced across his knuckles. "Come, Dragon King. Let us finish our dance beneath the stars."
"""

# ==============================================================================
# CHAPTER 211
# ==============================================================================
ch211_title = "Champion's Flame Resonates"
ch211_content = """
While Riser held the center against the Karma Dragon King, the remaining five ancient Dragon Kings converged upon the flanks of Team Sol Phenex with earth-shattering fury.

"Secondary vanguard, execute doctrine!" Yubelluna commanded from the elevated ziggurat steps.

The fifteen retainers of House Phenex operated not as panicked defenders, but as a single, lethal organism of absolute martial precision.

Isla planted her runic basalt tower shield into the lapis lazuli floor, interlocking her bulwark with Xuelan's iron cestus just as the Bronze Wyrm and the fire dragon unleashed an inferno of draconic breath. The runic matrix of Uruz and Berkana carved into the shield face absorbed the crushing thermal wave, channeling eighty percent of the energy directly into the subterranean bedrock while Xuelan's frost-gauntlets cooled the remaining flame into harmless steam.

"Knight line, sever the wings!" Karlamine called out, blurring into motion across the flagstones.

Karlamine and Siris moved in perfect, synchronized harmony. Karlamine's slender rapier struck with high-frequency thermal vibration, slicing through the thick wing-tendons of the lumbering earth dragon before it could take flight. In the same breath, Siris brought her meteoric greatsword around in a devastating upward diagonal sweep that cleaved through the beast's armored horn, staggering the ancient creature onto its knees.

The Obsidian Hydra attempted to spit venomous black mist toward their rear line, but Marion flicked her slender fingers, deploying dozens of silver puppet wires coated in alchemical salt. The wires wrapped around the hydra's five necks, jerking its heads backward into a tangled knot.

"Burent, target the throat sacs!" Marion shouted.

Burent did not waste a heartbeat. Her cold-iron crossbow snapped up, firing three successive bolts treated with liquid nitrogen. The projectiles pierced the hydra's exposed throat scales, freezing the venom glands and causing the dark mist to crystallize into brittle ice that shattered harmlessly on the stones.

Shuriya advanced alongside the twins, Ile and Nel, swinging her glowing basalt chains in wide horizontal sweeps that entangled the legs of the Thunder Serpent. Whenever the serpent tried to discharge violet lightning, Ni, Li, and Mira deployed grounding spikes into the lapis lazuli floor, dissipating the electric current safely into the stadium's containment grid. Mira added a pressurized stream of de-ionized water, neutralizing the static discharge and leaving the serpent's scales damp and vulnerable.

High above, Yubelluna pointed her jewel-encrusted staff downward, releasing a heavy gravitational suppression field that flattened the Bronze Wyrm's wings against the stone flagstones, preventing it from regaining aerial leverage.

In the rear trench, Mihae channeled gentle healing luminescence to maintain the retainers' stamina, while Ravel relayed real-time tactical updates to every position.

Karlamine and Siris executed their signature combination—the "Solar Crescent Divide". Karlamine's rapier traced a searing white-hot arc through the air, creating a thermal shockline that Siris followed with a crushing downward overhead cleave of her meteoric greatsword. The combined strike fractured the armor of the remaining Earth Drake, forcing its imposing bulk into the bedrock where Marion's silver wires pinned its claws securely.

Within three minutes of disciplined combat, the five secondary dragons were systematically disarmed, their wings pinned to the arena floor by runic anchors, their breath weapons neutralized by frost and earth wards.

Every member of the household knew her precise vector without needing spoken orders. Years of shared drills in the Underworld had bound their spiritual signatures into a harmonic matrix. When Isla stepped left, Xuelan instinctively covered her blind spot; when Burent released a bolt, Shuriya's chains cleared the flight path. They were not merely fifteen retainers and their sovereign on a chessboard; they were an unbreakable engine of absolute unity.

In the center of the battlefield, Riser watched his peerage dominate the field with quiet, sovereign pride.

"Your dragons are falling, Crom Cruach," Riser said, stepping forward onto the scorched stones.

Crom Cruach roared, gathering every drop of his remaining karma mana into a final, apocalyptic breath weapon. "A dragon king does not yield to a fledgling house!"

A sphere of concentrated pitch-black void energy formed within Crom's gaping jaws, radiating enough destructive power to obliterate a small moon. The dimensional fabric around the dragon's head began to splinter, emitting high-pitched screeching noises as reality buckled under the density of ancient karma.

Riser did not draw back his fist. He did not raise a shield. He simply expanded his spiritual aura to its absolute limit:

"War-Ember Domain: Zenith Release!"

A dome of blinding, white-gold solar fire expanded outward in a five-hundred-yard sphere, completely enveloping the lapis lazuli plateau.

It was not a fire that burned flesh; it was the sovereign authority of the sun itself. Within the domain, the air grew dry, pure, and filled with the unyielding presence of an awakened star. The dark karma mana sustaining Crom Cruach's aura was systematically purged, evaporated into clean grey vapor like morning mist before the midday sun.

Simultaneously, the domain acted as an infinite alchemical font for the fifteen retainers, infusing their meridians with boundless stamina and soothing their muscle fatigue in a continuous loop of radiant warmth.

Crom Cruach felt his dragon aura collapse inward, his strength draining away as the overwhelming presence of the Phoenix King pressed down upon his soul. The apocalyptic breath sphere in his throat fizzled out, leaving only a puff of harmless grey smoke.

The Karma Dragon King dropped his arms to his sides. He fell to one knee upon the cracked lapis lazuli stone, bowing his horned head in deep, unreserved reverence.

"I have fought gods, titans, and devil lords since the dawn of creation," Crom Cruach said, his deep voice carrying through the quiet stadium. "None possessed a fire as pure as yours. I yield, Phoenix King. The championship belongs to your hearth."

Crom Cruach slowly rose to his feet, wiping the grey ash from his chest scales with a clawed hand. "I will remember this day, Riser Phenex," the dragon king rumbled, his crimson eyes gleaming with ancient admiration. "When the stars tear open and the void calls, call upon my name. Team Tiamat will answer the summons of the Phoenix King."

Riser bowed respectfully from the waist. "Your blade and honor are welcome by my hearth, Dragon King." With those words, an alliance between dragons and devils was forged beneath the celestial vault.

The referee crystals flared brilliant gold in the starlit sky:

"Team Tiamat yields! The victory in the Semi-Finals goes to Team Sol Phenex!"

The entire colosseum erupted into a deafening roar of standing applause that echoed across the three realms.
"""

# ==============================================================================
# CHAPTER 212
# ==============================================================================
ch212_title = "The Laurel of the Underworld"
ch212_content = """
The thunderous roar of the crowd did not stop for twenty minutes.

Over two hundred thousand spectators representing every pantheon across existence stood to their feet, stomping their boots, clashing their shields, and chanting the name of Riser Phenex in a unified chorus that shook the celestial ziggurats.

Down on the arena floor, the medical teleportation anchors extracted the battered dragon champions, leaving Team Sol Phenex standing alone at the center of the vast lapis lazuli plateau.

All fifteen retainers stood in immaculate parade formation behind their sovereign. Their armor was unblemished, their weapons were whole, and their faces shone with the fierce, radiant pride of warriors who had conquered the greatest martial tournament in history without suffering a single casualty.

A beam of pure, brilliant starlight descended upon the center of the field, solidifying into the high ceremonial dais of the International Rating Game Committee.

Sirzechs Lucifer, clad in his regal crimson and gold formal cape, walked forward alongside Governor General Azazel and Seraph Michael. The three supreme leaders carried an ornate velvet cushion upon which rested the grand prize of the Azazel Cup: The Laurel of the Underworld.

Beside them walked Serafall Leviathan and Falbium Asmodeus, carrying the Grand Champion's Banner of the Underworld—a magnificent standard of woven phoenix-fire silk bearing the golden crest of House Phenex intertwined with the crest of the Four Satans.

It was a crown of breathtaking craftsmanship: woven from slender leaves of pure celestial gold and studded with burning phoenix feathers that radiated an eternal, gentle solar warmth.

Sirzechs stepped up to Riser, his amber eyes shining with unspeakable, brotherly emotion. For centuries, the Underworld had struggled under the weight of ancient civil wars and external prejudice. Today, before the gathered gods of Olympus, Asgard, and the Far East, a young devil noble had proven that the devil race was second to none.

"By the unanimous verdict of the Tournament Committee, the Four Satans, and the High Heavens," Sirzechs proclaimed, his voice echoing across all realms via the broadcast mirrors, "we declare Team Sol Phenex the absolute champions of the Azazel Cup."

Sirzechs lifted the golden laurel, placing it gently upon Riser's blond brow.

The moment the crown touched his head, the phoenix feathers resonated with his Nirvana Crucible, flaring in a soft, majestic halo of white-gold light that illuminated the entire stadium.

"You have brought honor to our realm, Riser," Sirzechs whispered, placing a firm, emotional hand on Riser's shoulder. "You stand as the undisputed sovereign of our generation."

Azazel stepped forward, offering a broad, grinning salute. "I have to admit, kid, when I organized this tournament, I hoped for a good show. You gave us a masterclass in sovereign warfare. The gods of Olympus will be talking about your Knights for the next thousand years. Grigori officially recognizes House Phenex as a supreme sovereign power."

Michael bowed deeply, his silver armor reflecting Riser's solar crown. "Heaven rejoices in the triumph of a King whose fire purges rather than destroys. May your reign bring eternal peace to our realms. The Seraphim council extends our permanent blessing over your house."

Sona Sitri stepped onto the ceremonial dais, carrying an embroidered silk rosette bearing the crest of House Sitri. With graceful poise, she pinned the rosette beside the golden laurel upon Riser's collar, her violet eyes shining with unreserved devotion.
"As the heiress of House Sitri, I pledge our house's eternal military and intellectual alliance to the Phoenix King," Sona declared, her clear voice carrying across the quieted arena.

Falbium Asmodeus, supreme commander of the Underworld military defense forces, stepped forward to deliver the official commendation of the Four Satans. "Lord Riser, your peerage has rewritten the military doctrine of our realm. By proving that tactical coordination, defensive grounding, and alchemical runes surpass raw individual strength, you have given our standing legions a template that will save countless lives in future conflicts."

Beside him, Ravel Phenex stepped to the podium, presenting the official match records bound in dragon-scale parchment to be archived permanently in the Royal Library of Lilith. The Three Factions and the visiting pantheons signed the formal Tournament Concordat, pledging mutual non-aggression and technological cooperation under the watchful light of the Phoenix King's dawn.

Ajuka Beelzebub stepped forward, presenting Riser with a ceremonial golden cipher key that granted House Phenex full access to the High Mathematical Archives of the Underworld. "Your crucible proves that magic is not static heritage, Riser," Ajuka said, his keen eyes gleaming with intellectual appreciation. "It is an evolving science. Use these archives to push the boundaries of what our people can achieve."

In the high galleries, over two hundred thousand voices rose into the sky once more, singing the ancient victory hymns of the devil race. The golden light radiating from Riser's crown cast long, warm rays over the entire arena, bathing every devil, fallen angel, and human spectator in the gentle, protective radiance of a new dawn. For the first time in millennia, the Three Factions looked toward tomorrow not with anxiety, but with unyielding hope.

Lord and Lady Phenex watched from the front row of the royal box, tears of uncontainable pride shimmering in their eyes. The ancient House of Phenex, once regarded merely as durable healers and stubborn regenerators, had ascended to the apex of the supernatural world. Their son had forged an empire of discipline, virtue, and unyielding honor that commanded the respect of gods and kings alike.

Riser turned to face the roaring stands, raising his right hand in a calm, composed salute to the cheering thousands.

"This crown does not belong to me alone," Riser's voice resonated across the colosseum, magnified by the broadcast crystals. "It belongs to the fifteen retainers who stood beside me in every battle. It belongs to the devils who refused to surrender to despair, and to the allies who believed that different races could forge a shared dawn. The Underworld has entered a new era. We will protect this peace with our lives!"

Behind him, Karlamine, Yubelluna, Ravel, and the retainers raised their weapons high, their cries of triumph joining the chorus of creation.

The summit had been reached. The Phoenix King was crowned.
"""

# ==============================================================================
# CHAPTER 213
# ==============================================================================
ch213_title = "Celebration in the High Gardens"
ch213_content = """
That night, an opulent victory banquet was hosted in the legendary Hanging Gardens of the Underworld Royal Palace in Lilith.

Under the soft, eternal violet twilight of the Underworld sky, illuminated by floating spheres of starlight and paper lanterns swaying in the fragrant breeze, hundreds of dignitaries from across the cosmos mingled in joyful celebration. Fountains of chilled pomegranate wine and sparkling ambrosia flowed into crystal basins, while tables draped in crimson silk were laden with roasted meats, exotic fruits from Asgard, and delicate pastries baked by the finest confectioners in the human realm.

All fifteen retainers of House Phenex were the undisputed stars of the evening.

Karlamine and Siris stood near a marble fountain, surrounded by admiring Asgardian valkyries and Greek hoplites who were eagerly asking for fencing tips and equipment specifications. Karlamine smiled with quiet, noble grace, demonstrating her rapier grip, while Siris laughed heartily as she challenged a burly Norse warrior to an arm-wrestling match upon an iron table, slamming his arm down to the cheers of the onlookers.

Isla and Xuelan were seated on a garden bench with Sona's retainers, enjoying bowls of sweet almond pudding, while the eight Pawns—Burent, Marion, Shuriya, and the rest—were laughing together as they tried on decorative flower crowns woven by church sisters from Heaven. Saji sat nearby with a plate of grilled sausages, grumbling good-naturedly about how exhausted his dragon cords felt, while Tsubaki rewarded him with an amused smile and an extra skewer of roasted peppers.

Rias Gremory, Issei, Akeno, and the rest of Team Ddraig approached the terrace to offer their congratulations. Issei raised a goblet of fruit cider, his face beaming with honest admiration.

"Lord Riser! That match against Crom Cruach was the most incredible thing I have ever seen in my life!" Issei exclaimed. "When you stopped his punch with your bare hand, Ddraig and I were cheering so loud we almost broke the VIP lounge windows!"

"You fought with honor today as well, Issei," Riser replied, raising his glass in return. "Hold onto that focus. The Underworld will need strong guardians in the days ahead."

Akeno Himejima stepped forward, offering Riser a delicate cup of spiced herbal tea she had prepared herself. "Congratulations on your coronation, Lord Riser. Seeing you standing tall beneath the starlight brought peace to all our hearts. Kuoh is blessed to have you as our protector."

"Thank you, Akeno," Riser said, taking a warm sip. "Your lightning wards during the preliminaries showed remarkable refinement. You have become an exceptional priestess."

Rias stepped forward, offering a graceful curtsy. "Congratulations, Lord Riser. Seeing you receive the laurel from my brother filled all of us with pride. House Gremory is honored to stand as your ally."

"Thank you, Rias," Riser said gently. "You have guided your peerage into true maturity. That is the finest victory a King can achieve."

Earlier in the evening, Karlamine and Siris had approached Riser and Yubelluna on the lower garden path, raising their crystal goblets with bright, affectionate smiles. "To our King and Queen," Karlamine had toasted with a crisp salute of her glass. "Thank you for giving us a purpose, a family, and a kingdom worth fighting for."

Siris had laughed, draping an arm over Karlamine's shoulder. "And thank you for letting us fight dragons! My greatsword hasn't tasted battle that sweet since we faced the rogue beasts in the outer territories!"

Riser had smiled warmly at his two Knights, feeling the deep, unbreakable bond of shared blood and sweat that connected every member of his peerage.

After exchanging pleasantries with the other dignitaries, Riser excused himself and walked apart from the noise, leaning against the polished marble balustrade of the highest observation terrace overlooking the capital city.

The cool evening wind rustled his tailored black coat, the golden laurel resting comfortably upon his brow. Below him, the lights of Lilith sparkled like a sea of fallen stars, tranquil, prosperous, and secure.

A soft rustle of silk announced Yubelluna's approach.

The Queen of House Phenex stepped onto the terrace, holding two crystal flutes of vintage nectar. She wore an exquisite, off-the-shoulder evening gown of deep amethyst velvet that complemented her dark violet hair, her eyes shining with quiet, tender adoration as she stepped to his side.

"A toast, my King," Yubelluna murmured softly, offering him a glass. "To the man who conquered the world without losing a single piece of his heart."

Riser accepted the glass, gently touching his rim to hers with a quiet, musical chime. "To the family that made the climb possible, Yubelluna. A crown is merely cold metal without the people who give it meaning."

Yubelluna leaned her head gently against his shoulder, inhaling the warm, comforting scent of cedar wood and solar embers that was uniquely his. "We climbed to the summit, Riser. There is no one left to challenge House Phenex in this world. The gods of Olympus sent their emissaries with formal peace pacts thirty minutes ago, and Odin himself toasted your name before the entire council."

Riser took a slow sip of the nectar, his amber eyes gazing past the sparkling city toward the deep velvet sky.

"In this world, yes," Riser said softly, his voice carrying a thoughtful, distant cadence. "We have mastered this board, Yubelluna. But the universe is far larger than the Three Factions."

Yubelluna looked up at his profile, sensing the profound, unyielding focus in his gaze. She did not feel fear; she felt only the unshakeable certainty of a woman who knew her King would conquer whatever awaited beyond the horizon.

"Whatever comes, Riser, we will stand beside you," Yubelluna whispered, her hand sliding into his, fingers interlacing with familiar warmth. "From the days when we were just an untested household in the Phenex estates to this high terrace in Lilith, our lives have belonged to your flame. We will follow you to the ends of the cosmos."

Riser squeezed her hand gently, allowing himself to enjoy the peace of the quiet terrace. Below, the laughter of his retainers echoed through the flowering gardens, an enduring monument to the life and honor they had carved together from the fires of destiny.
"""

# ==============================================================================
# CHAPTER 214
# ==============================================================================
ch214_title = "A Tear in the Deep Stars"
ch214_content = """
Late that night, as the music in the royal gardens began to soften into quiet melodies and the guests retreated to their pavilions, a profound chill touched the upper atmosphere.

It was not the cold of winter, nor was it the icy mist of an Asgardian spell.

It was an absolute, terrifying absence of temperature—a void-chill that did not belong to the elemental framework of the known universe. It was a cold that did not freeze water into ice; it froze the fundamental vibrations of mana itself, stilling the subtle currents of magical energy that flowed through the cosmos.

Riser Phenex remained standing upon the high palace terrace, his amber eyes narrowing as he looked directly upward into the zenith of the night sky.

Through the third slot of his spiritual vessel—the all-seeing ocular lattice of Ember-Sight—he detected a micro-fracture in the deep spatial fabric of reality.

Thousands of miles above the Underworld, far beyond the dimensional boundary where Great Red swam and Trihexa was sealed, a silent, geometric tear opened across the stars.

It did not bleed crimson dragon mana; it did not roar with the chaotic corruption of an apocalypse beast. It was perfectly, unnervingly geometric—a clean, hexagonal incision in the fabric of space that emitted a cold, silver frequency of pure technological calculation. Through that geometric wound, a lattice of sterile, unfeeling light pulsed into the void.

Inside Riser's chest, the Nirvana Crucible gave a sudden, violent shudder.

The mark of Great Red's dream-vitality pulsed with frantic, defensive heat upon the outer rim of the vessel, while Slot 5—the Reality-Anchor Flame—strained against an incomprehensible external pressure that sought to overwrite the physical constants of their reality. The Luciferian resonance hummed in deep warning, identifying a foreign authority that operated outside the laws of magic, divinity, and demonic power.

Far away, across the dimensional gap in a universe where gods had never existed and organic life was treated as an obsolete error, an ancient, cosmic intelligence had registered the coordinates of this world.

The ExE World.

Regalzeva's vanguard had located the resonance of the Azazel Cup. The radiant clash of mythological powers that had united the Three Factions had served as an unintentional beacon, drawing the cold, calculating eyes of an alien empire toward the mortal plane.

Through the hexagonal tear, cold, metallic probes drifted into the void between dimensions, scanning the mana currents, charting the divine leylines, and measuring the thermal output of the sun. They did not possess souls; they possessed only algorithms of absolute assimilation and mechanical conquest. Where they traveled, organic thought was cataloged for conversion into raw computational data.

Riser tightened his fingers against the marble balustrade, feeling the stone crack softly beneath his grip.

A sudden flare of golden flame erupted from his palm, instantly cauterizing the micro-fracture in the stone. He did not sound the alarm. He did not shout for the guards or interrupt the peaceful slumber of his retainers in the guest pavilions below.

Panic was the weapon of the unprepared.

He turned toward the interior corridor, where Sirzechs Lucifer, Azazel, and Michael were walking together, reviewing the post-tournament administrative reports.

"Sirzechs. Azazel. Michael," Riser called out, his voice low, firm, and carrying a gravitas that made all three leaders freeze in their tracks.

Sirzechs turned, his expression instantly shifting from relaxed celebration to sharp vigilance as he noted the serious focus in Riser's eyes. "What is it, Riser?"

"Look above the northern dimensional barrier," Riser said, gesturing toward the sky. "A tear has formed beyond the dimensional gap. It is not demonic, nor is it divine. It is cold, geometric, and calculating. An alien vanguard has breached our outer perimeter."

Azazel pulled out a complex scrying apparatus, his fingers flying across runic dials as he calibrated the lenses toward the zenith. Within five seconds, the fallen angel's face lost all its color.

"Mother of God..." Azazel breathed, his voice trembling. "The energy readings... they aren't registering on any mythological frequency. It is pure mechanical conversion code. Someone is scanning our entire reality's dimensional matrix from outside the universe."

Michael looked into his holy mirror, his golden wings stiffening with ancient dread. "The prophecy of the False Stars... The sacred texts of Heaven spoke of an empire of steel and void that devoured neighboring cosmos before the dawn of humanity."

"Regalzeva," Riser stated coldly, his golden laurel burning with unyielding solar defiance upon his brow. "The machine empire from the ExE world has arrived. The Azazel Cup was the prologue. The true war for the survival of creation begins now."

Riser turned to the gathered leaders, his voice sharp with operational clarity. "We have no time for delayed committee debates. We must implement a three-stage defense protocol immediately. First, Ajuka and Azazel will construct dimensional anchor pylons along the northern void boundary to stabilize our spatial constants against external mathematical overwriting. Second, our foundries will begin production of runic-treated armor for all standing legions across the Three Factions. Third, the Gremory, Sitri, and Phenex peerages will integrate into a unified vanguard battalion."

Sirzechs Lucifer stepped to Riser's side, his red aura flaring in dark, solemn determination. "Then we prepare the Three Factions for total mobilization. We will fortify the dimensional gap, synthesize runic armor for every standing legion, and unify our commands under a single supreme council. Falbium will issue the mobilization decrees before dawn."

Azazel cracked his knuckles, his relaxed demeanor completely vanished. "If these machine invaders think they can turn our world into raw computational data, they are about to learn that organic blood burns hotter than any circuit."

Riser looked back up toward the stars, his amber eyes burning with absolute, unbroken resolve.

Arc 9 was officially complete. The championship of the Underworld was won.

Now, House Phenex would face the machine-gods of the outer cosmos.

"Let them come," Riser whispered into the night wind, his fists igniting with the blinding radiance of the Sol Phoenix. "Our fire has conquered the gods. Now, we will teach the stars how to burn."
"""

if __name__ == '__main__':
    print("Expanding, auditing, and finalizing Batch 21 (Chapters 205-214)...")
    chapters = [
        (205, ch205_title, ch205_content),
        (206, ch206_title, ch206_content),
        (207, ch207_title, ch207_content),
        (208, ch208_title, ch208_content),
        (209, ch209_title, ch209_content),
        (210, ch210_title, ch210_content),
        (211, ch211_title, ch211_content),
        (212, ch212_title, ch212_content),
        (213, ch213_title, ch213_content),
        (214, ch214_title, ch214_content),
    ]
    for num, title, text in chapters:
        full_text, words = verify_chapter(num, title, text)
        path = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(full_text)
        print(f"  [PASS] Chapter {num:03d}: {title} ({words} words)")
    print("\nBatch 21 finalized successfully!")
