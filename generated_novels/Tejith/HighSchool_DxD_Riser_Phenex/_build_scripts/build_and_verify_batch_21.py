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

He was no longer just an immortal who regenerated from physical wounds; his fire had acquired the divine property of spiritual sanctity.

A soft click of the mahogany door announced the arrival of Sona Sitri.

The heiress of House Sitri carried a black lacquer tray bearing a tall glass pitcher of iced peach tea and two crystal tumblers garnished with fresh mint leaves. She wore her tailored Sitri council uniform of deep navy blue, her silver-framed glasses catching the warm lantern light as she stepped gracefully into the room.

"Two rounds completed, two dominant victories, and zero injuries across all sixteen pieces of your household," Sona said, a proud, radiant smile illuminating her composed features as she set the tray upon the low table. "The sports broadsheets in Lilith and Grigori are running out of superlatives. The betting parlors have shortened your odds of winning the entire tournament to three-to-two."

Riser opened his amber eyes, offering her a faint, appreciative smile as he accepted a glass of iced tea. "Odds are for gamblers and spectators, Sona. A warrior who pays attention to betting lines has already lost focus on the next blade."

Sona sat gracefully upon the tatami mat beside him, smoothing her pleated skirt with slender fingertips. "I expected nothing less from you. But the entire Underworld is celebrating your performance. By dismantling the champions of Olympus and the Hindu pantheon without shedding a drop of blood, you have elevated the international prestige of the devil race higher than it has been in five centuries."

"How is the Gremory bracket progressing?" Riser asked, taking a slow, refreshing sip of the peach tea.

Sona pulled up an illuminated magical pad, projecting a floating holographic feed of the western tournament quadrant. "Issei and Rias are currently competing in their quarter-final match against Team Valkyrie, the third-seeded squad of Asgard. The battle has entered its final phase."

Riser turned his gaze toward the holographic projection, watching the red-armored silhouette of the Red Dragon Emperor moving across a simulated snowy tundra with disciplined, mature footwork.

"The boy is no longer swinging with blind fury," Riser observed with genuine approval. "He maintains his center of gravity, coordinates his thrusts with Kiba's speed, and lets Xenovia anchor his flank. He fights like a true commander now."

"Because you set the standard, Riser," Sona said softly, her violet eyes shining with deep tenderness as she looked at him. "When you defeated him in Kuoh, you did not break his spirit; you gave him a model of what true nobility requires. Issei sees you as the benchmark he must reach."

Riser smiled faintly, looking out through the lounge window toward the colosseum sky. "Then let us see if his dragon scales can hold their edge when the semi-finals arrive."
"""

# ==============================================================================
# CHAPTER 206
# ==============================================================================
ch206_title = "The Gremory Team's Pride"
ch206_content = """
On the holographic display in the recovery lounge, the clash between Team Ddraig and Team Valkyrie reached its dramatic climax.

The simulated battlefield was a harsh, wind-swept glacial plain surrounded by jagged walls of blue ice. The six Asgardian valkyries, clad in winged silver helmets and wielding runic spears of cold-forged iron, had formed an interlocking spear-wheel, attempting to trap Issei Hyoudou in a high-speed rotational crossfire.

In his earlier days, Issei would have panicked, unleashing wildly inefficient bursts of boosted power that drained his stamina in seconds.

Now, guided by the tactical discipline he had absorbed while watching House Phenex operate, the Red Dragon Emperor remained calm. He planted his boots into the packed snow, using the low center of gravity that Riser had demonstrated during their early spars.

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

"The tournament committee has announced the semi-final draw, brother," Ravel reported, presenting her ledger. "Our match is scheduled for the night session under the starlight ceiling. We have drawn **Team Tiamat**."

Riser's amber eyes sharpened with intense, predatory focus. "The Dragon Kings."

"Yes," Karlamine confirmed, her hand resting against her rapier hilt. "Led directly by Crom Cruach, the Karma Dragon King. The strongest dragon alive beneath Ophis and Great Red."

Riser allowed a slow, fearless grin to spread across his lips. "A worthy opponent. Assemble the peerage; tonight, we hunt dragons."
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

Issei straightened, rubbing the back of his neck with a sheepish grin, but his brown eyes remained completely serious. "During my fight against the valkyries, their captain used a high-speed rotational spear technique that almost caught my blind spot. Three months ago, I would have thrown a wild punch and let them skewer my ribs. But I remembered what you told me after our duel in Lilith: *A warrior whose feet leave the earth before his blade is aligned is merely a falling target.*"

Issei held his crimson gauntlet before his chest, clenching his fist with quiet intensity. "I kept my center of gravity low. I waited for Kiba to create the opening, and I controlled my burst. You taught me how to fight like a real man, Riser. Not just a guy with a overpowered sacred gear, but someone who deserves to protect the people he loves."

Riser studied the boy for a long moment, seeing the steady, mature fire burning in his gaze. The childish arrogance and crude antics that had defined Issei in the past had been completely burned away, leaving behind a young sovereign in the making.

"A good weapon only cuts when the wielder has the courage to hold the edge steady, Issei," Riser said softly, his baritone warm and reassuring. "You did not panic because you trusted your comrades, and your comrades moved because they trusted your command. That is the essence of a true peerage."

Riser extended his right hand toward the Red Dragon Emperor.

Issei blinked in surprise, then his face broke into a broad, radiant grin as he reached out and firmly gripped Riser's hand in a warrior's handshake. A brief, harmonious spark of golden solar flame and crimson dragon mana flickered between their palms—a quiet seal of mutual respect between two leaders of the new era.

"Do not let Crom Cruach overwhelm you tonight, Riser," Issei said, his eyes bright with competitive fire. "Because when we meet in the finals, I want to face House Phenex at their absolute peak!"

"Win your own semi-final first, dragon," Riser retorted with a smirk. "The Phoenix King does not wait for slow challengers."
"""

# ==============================================================================
# CHAPTER 208
# ==============================================================================
ch208_title = "Sona's Strategic Triumph"
ch208_content = """
In the tactical division of the Azazel Cup, held concurrently in the southern stadium, Sona Sitri led her peerage into combat against **Team Anubis**—an elite squad of veteran combat mages and divine guardians from the Egyptian pantheon.

The match took place within a simulated desert necropolis, complete with towering sandstone pyramids, limestone labyrinth corridors, and shifting sandstorms imbued with necrotic death-curses.

The Egyptian champions, renowned for their mastery of mummification bindings and soul-draining sand traps, attempted to pin Team Sitri within a narrow tomb corridor, deploying high-tier death wards designed to exhaust the devils' magical reserves.

Yet Sona Sitri did not engage in a battle of attrition.

Standing upon an elevated stone sarcophagus with her tactical ledger glowing with live mana telemetry, Sona orchestrated her retainers with the icy, mathematical precision of a grandmaster moving chess pieces across a board.

"Tsubaki, deploy the third hydro-inversion field at intersection four," Sona commanded calmly through her communication crystal. "Momo, channel your alchemical mist along the ventilation shafts. Saji, hold the center gateway and absorb their spear thrusts with your black dragon cords."

Her retainers responded with clockwork discipline.

Instead of fighting the desert heat, Sona used her profound mastery of water magic to transform the arid air into an inescapable web of pressurized, liquid-dense containment barriers. The dry sand beneath the Egyptians' feet was turned into an alchemical quicksand that trapped their legs, while cascading walls of purified water neutralized their necrotic curses upon contact.

Within seven minutes, the twelve Egyptian champions found themselves completely surrounded, their magical pathways paralyzed by Sona's hydro-locks, their weapons stripped from their hands without a single fatal injury.

"Team Anubis incapacitated by complete spatial containment!" the referee crystal announced. "Victory goes to Team Sitri!"

A roaring ovation swept through the southern stadium as the spectators cheered the intellectual brilliance of the Sitri heiress. Sona adjusted her glasses with a composed, elegant smile, bowing formally to her defeated opponents before leading her unblemished peerage off the field.

That evening, in the private garden salon of the Phenex estate, Sona sat across from Ravel, comparing tactical notes over cups of warm jasmine tea.

"Your hydro-inversion field was brilliant, Sona," Ravel praised, marking the efficiency metrics on her tablet. "You neutralized an entire divine squad with less than fifteen percent mana expenditure. The academic committee in Lilith is already petitioning to include your containment algorithms in the official school curriculum."

Sona took a delicate sip of tea, her cheeks coloring with modest pride. "A grand strategist only designs the board, Ravel. It was our retainers' discipline that executed the plan. Just as your logistical net allowed Lord Riser to dismantle the Spartan vanguard without a wasted motion."

The two young women shared a warm, knowing smile—the architects of the new Underworld, working in seamless harmony to secure the glory of their households.
"""

# ==============================================================================
# CHAPTER 209
# ==============================================================================
ch209_title = "Semi-Finals Under Starlight"
ch209_content = """
When the hour of the semi-finals arrived, the sky above the grand colosseum in Lilith was transformed into an infinite expanse of deep indigo velvet, illuminated by millions of shimmering celestial stars and rotating cosmic nebulae generated by the Keter Formula.

The artificial pocket dimension for this historic clash was designated as **The Celestial Plain of Babylon**.

It was an awe-inspiring mythological landscape: an expansive plateau of midnight-blue lapis lazuli stone, bordered by towering ziggurat temples adorned with golden astronomical glyphs that pulsed in rhythm with the celestial constellations above. The air was cool, thin, and dense with ancient primordial mana, carrying the heavy scent of crushed frankincense and ozone.

Across the shimmering lapis lazuli plain, four hundred yards away, their semi-final opponents emerged from the northern starlight.

**Team Tiamat**.

The squad was an assembly of legendary Dragon Kings and ancient primordial serpents who had reigned over the skies long before the rise of the Three Factions. They possessed physical bodies forged from petrified dragon bone and ancient stardust, their scales radiating dark, dense auras of raw draconic authority that caused the lapis lazuli flagstones beneath their claws to groan under intense gravitational pressure.

At their head stood **Crom Cruach**, the legendary Karma Dragon King.

Crom Cruach stood in his humanoid-dragon hybrid form, towering seven feet tall. His body was clad in interlocking jet-black scales that absorbed ambient light like a bottomless pit, his broad shoulders flanked by two folded wings of petrified bone. His crimson dragon eyes burned with an ancient, predatory hunger that had slaughtered thousands of gods during the primeval age of the world.

Beside Crom Cruach stood five other ancient Dragon Kings, their fangs dripping with caustic elemental saliva, their tails sweeping the stone in heavy, rhythmic arcs.

Zephon's announcer crystal blazed with blinding celestial radiance above the ziggurats:

"Cosmic citizens of all realms, welcome to the Semi-Finals of the Azazel Cup!" Zephon's voice shook the firmament. "In the northern sector stands the living terror of antiquity, the unbroken vanguard of dragons: Team Tiamat! Facing them is the sovereign flame of the new era, the undisputed heroes of the Trihexa breach: Team Sol Phenex!"

Over two hundred thousand spectators packed into the colosseum galleries erupted into deafening cheers, waving banners of gold and crimson that fluttered in the night wind.

"Combatants, take your positions! Three... two... one... Match start!"

Crom Cruach let out a guttural, earth-shattering roar that shattered three decorative obelisks along the perimeter of the field.

"Devils!" Crom Cruach's voice boomed across the plain like grinding boulders. "You proved your fire against beasts and mortal champions! Now let us see if your little hearth can endure the wrath of a True Dragon King!"

Riser Phenex stepped to the front of his fifteen retainers, his golden ceremonial coat billowing in the turbulent updrafts. His amber eyes burned with absolute, unflinching serenity as he drew his hands from his pockets.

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

The strike carried enough blunt physical force to split a mountain peak in two. The air compressed before his knuckles into a high-pressure sonic cone that screamed like a dying god.

Riser Phenex did not evade. He did not call upon Isla's shield, nor did he deploy Yubelluna's gravity wards.

He stepped directly into the strike.

Within Riser's chest, Slot 5 and Slot 6 of the Nirvana Crucible locked into flawless alignment. The **Reality-Anchor Flame** grounded his physical coordinates to the bedrock of the universe, while the **Crown of the Sol Phoenix** ignited upon his right fist in a brilliant, white-gold corona of stellar plasma.

Riser drove his bare right fist forward to meet Crom Cruach's dragon strike head-on.

The collision of two supreme sovereigns produced no ordinary sound.

A deafening, bell-like ring of shattered dimensional space rippled across the colosseum, followed by a shockwave of blinding golden and black light that tore through the starlight ceiling. The lapis lazuli flagstones for eighty yards in every direction were pulverized into fine azure dust, exposing the glowing runic foundations of the Keter Formula beneath the arena floor.

The two fighters remained frozen at the point of impact.

Crom Cruach's crimson eyes widened in genuine, startled bewilderment. His seven-foot draconic bulk, which had driven divine phalanxes into the dirt for eons, had been brought to a dead, absolute halt by a young devil noble standing with one foot braced behind him.

"You... you stopped my karma punch with an unarmored fist?" Crom Cruach growled, his voice trembling with disbelief as his black scales began to smoke under the blistering heat radiating from Riser's knuckles.

"Your karma carries the weight of past sins, Dragon King," Riser replied, his baritone steady, calm, and utterly unruffled. "But the sun recognizes no past. It only brings the dawn."

Riser's left hand snapped forward with blinding speed, delivering a focused palm strike directly into the center of Crom Cruach's chest scales.

"Slot 6: Coronal Pulse!"

The detonation of solar plasma inside the dragon's chest sent Crom Cruach skidding fifty yards backward across the stone, his talons digging deep furrows into the lapis lazuli as he fought to maintain his balance. The black scales over his breastplate were scorched grey, shedding clouds of white steam as the dragon king coughed up a plume of burning sulfur.

High in the spectator gallery, Governor General Azazel leaned over the railing, his jaw slack. "He just traded a direct physical punch with Crom Cruach and pushed the dragon backward! The kid's physical density is completely off the charts!"

Across the plain, Crom Cruach straightened his spine, a savage, ecstatic grin splitting his draconic maw. "Splendid, devil! Absolutely splendid! Now let us see how much fire your vessel can hold!"
"""

# ==============================================================================
# CHAPTER 211
# ==============================================================================
ch211_title = "Champion's Flame Resonates"
ch211_content = """
While Riser held the center against the Karma Dragon King, the remaining five ancient Dragon Kings converged upon the flanks of Team Sol Phenex with earth-shattering fury.

"Secondary vanguard, execute doctrine!" Yubelluna commanded from the elevated ziggurat steps.

The fifteen retainers of House Phenex operated not as panicked defenders, but as a single, lethal organism of absolute martial precision.

Isla planted her runic basalt tower shield into the lapis lazuli floor, interlocking her bulwark with Xuelan's iron cestus just as a crimson-scaled fire dragon unleashed an inferno of draconic breath. The runic matrix of Uruz and Berkana absorbed the crushing thermal wave, channeling eighty percent of the energy directly into the subterranean bedrock while Xuelan's frost-gauntlets cooled the remaining flame into harmless steam.

"Knight line, sever the wings!" Karlamine called out, blurring into motion across the flagstones.

Karlamine and Siris moved in perfect, synchronized harmony. Karlamine's slender rapier struck with high-frequency thermal vibration, slicing through the thick wing-tendons of a lumbering earth dragon before it could take flight. In the same breath, Siris brought her meteoric greatsword around in a devastating upward diagonal sweep that cleaved through the beast's armored horn, staggering the ancient creature onto its knees.

Above them, Burent, Marion, Shuriya, and the Pawns operated with clockwork lethal efficiency.

Burent's cold-iron bolts punched through the eye-clusters of the flying serpents; Marion's silver wires wrapped around dragon tails, tripping their heavy strides; while Shuriya's red-hot basalt chains bound their jaws shut, preventing secondary breath attacks. In the rear trench, Mihae and Ravel coordinated medical triage and spatial telemetry, ensuring that not a single retainer suffered a critical wound.

In the center of the battlefield, Riser watched his peerage dominate the field with quiet, sovereign pride.

"Your dragons are falling, Crom Cruach," Riser said, stepping forward onto the scorched stones.

Crom Cruach roared, gathering every drop of his remaining karma mana into a final, apocalyptic breath weapon. "A dragon king does not yield to a fledgling house!"

Riser did not draw back his fist. He simply expanded his spiritual aura to its absolute limit:

"**War-Ember Domain: Zenith Release!**"

A dome of blinding, white-gold solar fire expanded outward in a five-hundred-yard sphere, completely enveloping the lapis lazuli plateau.

It was not a fire that burned flesh; it was the sovereign authority of the sun itself. Within the domain, the air grew dry, pure, and filled with the unyielding presence of an awakened star. The dark karma mana sustaining Crom Cruach's aura was systematically purged, evaporated into clean grey vapor like morning mist before the midday sun.

Simultaneously, the domain acted as an infinite alchemical font for the fifteen retainers, infusing their meridians with boundless stamina and soothing their muscle fatigue in a continuous loop of radiant warmth.

Crom Cruach felt his dragon aura collapse inward, his strength draining away as the overwhelming presence of the Phoenix King pressed down upon his soul.

The Karma Dragon King dropped his arms to his sides. He fell to one knee upon the cracked lapis lazuli stone, bowing his horned head in deep, unreserved reverence.

"I have fought gods, titans, and devil lords since the dawn of creation," Crom Cruach said, his deep voice carrying through the quiet stadium. "None possessed a fire as pure as yours. I yield, Phoenix King. The championship belongs to your hearth."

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

Sirzechs Lucifer, clad in his regal crimson and gold formal cape, walked forward alongside Governor General Azazel and Seraph Michael. The three supreme leaders carried an ornate velvet cushion upon which rested the grand prize of the Azazel Cup: **The Laurel of the Underworld**.

It was a crown of breathtaking craftsmanship: woven from slender, leaves of pure celestial gold and studded with burning phoenix feathers that radiated an eternal, gentle solar warmth.

Sirzechs stepped up to Riser, his amber eyes shining with unspeakable, brotherly emotion. For centuries, the Underworld had struggled under the weight of ancient civil wars and external prejudice. Today, before the gathered gods of Olympus, Asgard, and the Far East, a young devil noble had proven that the devil race was second to none.

"By the unanimous verdict of the Tournament Committee, the Four Satans, and the High Heavens," Sirzechs proclaimed, his voice echoing across all realms via the broadcast mirrors, "we declare Team Sol Phenex the absolute champions of the Azazel Cup."

Sirzechs lifted the golden laurel, placing it gently upon Riser's blond brow.

The moment the crown touched his head, the phoenix feathers resonated with his Nirvana Crucible, flaring in a soft, majestic halo of white-gold light that illuminated the entire stadium.

"You have brought honor to our realm, Riser," Sirzechs whispered, placing a firm, emotional hand on Riser's shoulder. "You stand as the undisputed sovereign of our generation."

Azazel stepped forward, offering a broad, grinning salute. "I have to admit, kid, when I organized this tournament, I hoped for a good show. You gave us a masterclass in sovereign warfare. The gods of Olympus will be talking about your Knights for the next thousand years."

Michael bowed deeply, his silver armor reflecting Riser's solar crown. "Heaven rejoices in the triumph of a King whose fire purges rather than destroys. May your reign bring eternal peace to our realms."

Riser turned to face the roaring stands, raising his right hand in a calm, composed salute to the cheering thousands. Behind him, Karlamine, Yubelluna, Ravel, and the retainers raised their weapons high, their cries of triumph joining the chorus of creation.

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

Karlamine and Siris stood near a marble fountain, surrounded by admiring Asgardian valkyries and Greek hoplites who were eagerly asking for fencing tips and equipment specifications. Karlamine smiled with quiet, noble grace, demonstrating her rapier grip, while Siris laughed heartily as she challenged a burly Norse warrior to an arm-wrestling match upon an iron table.

Isla and Xuelan were seated on a garden bench with Sona's retainers, enjoying bowls of sweet almond pudding, while the eight Pawns—Burent, Marion, Shuriya, and the rest—were laughing together as they tried on decorative flower crowns woven by church sisters from Heaven.

Riser stood apart from the noise, leaning against the polished marble balustrade of the highest observation terrace overlooking the capital city.

The cool evening wind rustled his tailored black coat, the golden laurel resting comfortably upon his brow. Below him, the lights of Lilith sparkled like a sea of fallen stars, tranquil, prosperous, and secure.

A soft rustle of silk announced Yubelluna's approach.

The Queen of House Phenex stepped onto the terrace, holding two crystal flutes of vintage nectar. She wore an exquisite, off-the-shoulder evening gown of deep amethyst velvet that complemented her dark violet hair, her eyes shining with quiet, tender adoration as she stepped to his side.

"A toast, my King," Yubelluna murmured softly, offering him a glass. "To the man who conquered the world without losing a single piece of his heart."

Riser accepted the glass, gently touching his rim to hers with a quiet, musical chime. "To the family that made the climb possible, Yubelluna. A crown is merely cold metal without the people who give it meaning."

Yubelluna leaned her head gently against his shoulder, inhaling the warm, comforting scent of cedar wood and solar embers that was uniquely his. "We climbed to the summit, Riser. There is no one left to challenge House Phenex in this world."

Riser took a slow sip of the nectar, his amber eyes gazing past the sparkling city toward the deep velvet sky.

"In this world, yes," Riser said softly, his voice carrying a thoughtful, distant cadence. "We have mastered this board, Yubelluna. But the universe is far larger than the Three Factions."

Yubelluna looked up at his profile, sensing the profound, unyielding focus in his gaze. She did not feel fear; she felt only the unshakeable certainty of a woman who knew her King would conquer whatever awaited beyond the horizon.
"""

# ==============================================================================
# CHAPTER 214
# ==============================================================================
ch214_title = "A Tear in the Deep Stars"
ch214_content = """
Late that night, as the music in the royal gardens began to soften into quiet melodies and the guests retreated to their pavilions, a profound chill touched the upper atmosphere.

It was not the cold of winter, nor was it the icy mist of an Asgardian spell.

It was an absolute, terrifying absence of temperature—a void-chill that did not belong to the elemental framework of the known universe.

Riser Phenex remained standing upon the high palace terrace, his amber eyes narrowing as he looked directly upward into the zenith of the night sky.

Through the third slot of his spiritual vessel—the all-seeing lattice of Ember-Sight—he detected a micro-fracture in the deep spatial fabric of reality.

Thousands of miles above the Underworld, far beyond the dimensional boundary where Great Red swam and Trihexa was sealed, a silent, geometric tear opened across the stars.

It did not bleed crimson dragon mana; it did not roar with the chaotic corruption of an apocalypse beast. It was perfectly, unnervingly geometric—a clean, hexagonal incision in the fabric of space that emitted a cold, silver frequency of pure technological calculation.

Inside Riser's chest, the Nirvana Crucible gave a sudden, violent shudder.

The mark of Great Red's dream-vitality pulsed with frantic, defensive heat upon the outer rim of the vessel, while Slot 5—the Reality-Anchor Flame—strained against an incomprehensible external pressure that sought to overwrite the physical constants of their reality.

Far away, across the dimensional gap in a universe where gods had never existed and organic life was treated as an obsolete error, an ancient, cosmic intelligence had registered the coordinates of this world.

The **ExE World**.

Regalzeva's vanguard had located the resonance of the Azazel Cup. The radiant clash of mythological powers that had united the Three Factions had served as an unintentional beacon, drawing the cold, calculating eyes of an alien empire toward the mortal plane.

Riser tightened his fingers against the marble balustrade, feeling the stone crack softly beneath his grip.

A slow, grim smile crossed his lips.

He had conquered the Rating Games of the Underworld; he had survived the breach of the Apocalypse Beast; and he had defeated the champions of Olympus, Asgard, and the Hindu pantheon. Arc 9 was officially complete. The championship was won, and House Phenex stood at the apex of mythological creation.

Now, the true, final war was approaching from beyond the stars.

"Let them come," Riser whispered into the night wind, the golden laurel burning with unyielding solar defiance upon his brow. "Our fire has conquered the gods. Now, we will teach the stars how to burn."
"""

if __name__ == '__main__':
    print("Finalizing Batch 21 (Chapters 205-214)...")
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
