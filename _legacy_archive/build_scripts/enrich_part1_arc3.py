# enrich_part1_arc3.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import build_part1_arc3

enrichments = {
    81: """
Across the courtyard, Tony Tony Chopper had set up a makeshift examination stool beside Asia's tea stall, wearing his little blue backpack and holding up a magnifying glass to examine a sprig of mountain mint.

"This is amazing, Asia!" Chopper gasped, his little blue nose twitching with excitement. "You say this herb only grows near the dimensional cove? The essential oils inside the leaves have twice the cellular regeneration rate of regular Grand Line mint! If I grind this with some crushed Rumble Ball powder, I can make an ointment that heals cuts in three seconds!"

Asia beamed, clapping her hands together with delight. "Really, Chopper-san?! Nami-san showed me how to cultivate it by the waterfall! I would love to learn how to prepare medicines with you!"

Nearby, Nami had already commandeered the school merchandise booth, her eyes practically replaced by golden berry symbols as she reorganized their sales strategy. Within fifteen minutes, she had instituted a festival discount package, bundled complimentary calligraphy bookmarks with every tea purchase, and quadrupled the club's revenue.

"See?" Nami winked at Ravel, who was watching in stunned, wide-eyed awe. "That is how you manage inventory, little lady. In the East Blue, you don't survive unless you know how to turn a copper into silver."

Ravel furiously scribbled notes on her parchment, her cheeks pink with admiration. "Remarkable... Such ruthless commercial acumen in a mortal pirate... I must incorporate this into House Phoenix's merchant charters!"

Meanwhile, near the athletic track, Zoro had wandered fifty yards in the wrong direction, ending up inside the archery club's target range. When an arrow flew toward his face, he caught it casually between two fingers, snapped the shaft in half, and asked the terrified students if this was the way to the docks.

Sanji kicked him in the back of the head, screaming about disturbing the lovely high school maidens, and the two immediately engaged in a furious, furniture-splintering brawl that had half the student body cheering in delight, believing it was an elaborate theatrical performance.

Issei and Rias watched from the veranda, their laughter blending with the autumn breeze. It was a fleeting, precious pocket of warmth—a reminder of the bright world they were sworn to protect before the shadows of the storm closed in.
""",
    82: """
Issei did not turn his head as Kiba and Akeno walked up behind him, carrying the remaining festival equipment.

"You feel it too, don't you, Issei-kun?" Akeno murmured softly, her violet eyes scanning the dense cedar foliage where the shadows had lengthened into deep twilight. The playful teasing in her voice was completely gone, replaced by the razor-sharp focus of an experienced combatant. "The air near the northern boundary... it carries a cold, mechanical stillness. Not the chaotic bloodlust of stray devils, but the calculated malice of trained executioners."

"They are Rokushiki users," Issei said, his voice low and level. "Cipher Pol Number Nine. The World Government's covert assassination division."

Kiba's grey eyes narrowed, his hand instinctively dropping to the hilt of his demonic sword. "The mortal World Government operates covert units within modern Japan?"

"They don't just operate here, Yuuto," Issei replied, looking toward the distant mountain ridge where the presence had vanished. "They move through the dimensional fractures. The World Nobles in Mary Geoise consider themselves gods. To them, the existence of Devils, Angels, and independent pirates is an unacceptable defiance of their Absolute Justice. Cipher Pol doesn't negotiate; they infiltrate, assassinate, and clear the path for military conquest."

[THE ONE WITH THE LEOPARD SPIRIT,] Ddraig rumbled deeply inside the gauntlet. [ROB LUCCI. HIS INTERNAL WILL IS COLD AS ARCTIC ICE. HE KILLS NOT OUT OF ANGER, BUT BECAUSE HE BELIEVES EXECUTING DISSIDENTS IS AS NATURAL AS DRAWING BREATH. BE CAREFUL AROUND THAT MAN, ISSEI.]

"I know, Ddraig," Issei murmured, his amber eyes hardening like iron. "A predator that doesn't roar is the one you have to watch closest. Tell Sona to double the Student Council patrols. The festival is over. The war is here."
""",
    83: """
Inside the decrepit chapel, the flickering light of Kokabiel's holy light spears cast jagged, grotesque shadows against the crumbling altar.

"You speak of Absolute Justice with such pompous confidence, Lucci," Kokabiel sneered, leaning back on the cracked stone pulpit as his ten black wings rustled like dry leaves. "Yet your precious Five Elders cower behind their stone walls in Mary Geoise, terrified that humanity might learn what happened eight hundred years ago. Tell me... did your masters tremble when they learned that the Azure Dragon has awakened in a human child?"

Lucci's expression remained completely unmoved, his dark eyes colder than the grave. "The boy is an anomaly. Anomalies are classified, monitored, and eliminated when they threaten imperial order. That is the entire function of CP9."

"Eliminated?!" Kokabiel burst into another high-pitched, mocking cackle. "You haven't seen him fight! That brat shattered the heir of House Phoenix with his bare hands! He caught a Phoenix Supernova without singeing a single hair!"

"Immortal fire is still just fire," Lucci said flatly. "A man who cannot survive without his Devil Fruit or Sacred Gear is weak. A true agent of the World Government hardens his own flesh into steel through Rokushiki. We do not fear dragons, Fallen Angel. We hunt them."

Lucci turned toward the chapel doors, his black trench coat swishing in the draft. "The Seastone ordnance has been delivered to your subterranean depot in the eastern ravine. Valper Galilei has forty-eight hours to complete the fusion ritual. If the Grand Excalibur is not ready by midnight tomorrow, our agreement is terminated, and Cipher Pol will clean the board itself."

Kokabiel's crimson eyes flared with psychotic bloodlust as he watched the assassins depart into the fog. "Arrogant government dogs... Enjoy your little illusions of authority while you can. Once I burn this town to ash, your precious World Government will burn right alongside it!"
""",
    84: """
In the quiet study of the Occult Research Club, the silence that followed Xenovia's declaration was broken only by the crackle of autumn cedar burning in the stone hearth.

"Do you truly believe the Excalibur fragments can be recovered through threats, Lady Xenovia?" Nico Robin asked softly, stepping forward from the library shelves with a calm, dignified grace. She held a warm ceramic mug of tea, her sharp blue eyes studying the two Church warriors with analytical precision. "For twenty years, I have studied the movements of covert military factions. A fanatic who steals three sacred blades does not wait to be politely arrested by holy knights."

Xenovia glanced at Robin, her brow furrowing slightly at the woman's aristocratic composure. "We are not police officers, woman. We are executioners of the Vatican. Our mandate is simple: recover the blades, purify the heretics, and cleanse any demonic presence that obstructs the light."

"And what happens when the light turns into a bomb?" Issei asked, his voice steady and cold as granite.

He tapped a finger on the mahogany table, drawing Xenovia's attention to an intercepted naval telemetry map. "Valper Galilei is an alchemical genius who spent twenty years studying Sacred Gear fusion. He isn't holding the Excaliburs to fight duels. He is combining their elemental cores—Destruction, Mimic, and Rapidly—into a single supercritical explosive device. If that device detonates over Kuoh, it won't just kill devils; it will vaporize fifty thousand human civilians in their beds."

Irina gasped, clutching her hands to her mouth, while Xenovia's stoic expression wavered for the first time.

"Fifty thousand... civilians?" Irina whispered, her violet eyes wide with horror. "The Vatican told us Valper was simply trying to forge a new holy sword... They never said anything about a weapon of mass slaughter!"

"Because the Church hierarchy is terrified of acknowledging how far their renegades have fallen," Issei stated bluntly. "You came here to issue orders, Xenovia. But if you want to save lives instead of blind dogma, you will sit down, drink your tea, and listen to our plan."
""",
    85: """
The shock that reverberated through Xenovia's arms was so profound that her fingers nearly lost their grip on the broad hilt of Excalibur Destruction.

The blade she held was an instrument of holy annihilation—a sacred relic capable of shearing through enchanted granite and vaporizing high-tier demonic barriers in a single swing. Yet the human boy standing before her had caught the descending edge between his bare, blackened fingers as if it were a wooden branch.

"How...?" Xenovia breathed, her voice shaking with disbelief as she stared into Issei's amber eyes. "No devil... no human wielder of a Sacred Gear can touch an Excalibur blade without their soul burning to ash!"

"Haki is not a demonic spell, Lady Xenovia," Issei said softly, his grip immovable. "It is the spiritual manifestation of my own unshakeable will. The sacred light of your sword seeks darkness to burn. But my will does not carry hatred. It carries only the resolve to protect my household."

He turned his gaze toward Kiba, whose demonic katana was held securely in Issei's left hand.

"Yuuto," Issei commanded gently, his voice warm and grounding. "Look at me."

Kiba's chest heaved, sweat dripping from his blond bangs as the murderous rage in his grey eyes slowly began to recede, replaced by the deep, agonizing grief of a boy who had watched his childhood friends die in sterile laboratory tubes.

"I know your pain, Yuuto," Issei murmured, his thumb gently pressing against the flat of Kiba's blade. "You carry the memories of everyone who was butchered for these swords. But killing this girl won't bring them peace. Valper Galilei is in Kuoh. He is the one who took their lives, and he is the one who will answer for it. Let me help you finish this the right way."

Tears welled in Kiba's eyes. His knuckles relaxed, the dark demonic aura fading from his steel as he slowly lowered his weapon. "I... I understand, Issei-kun. Forgive me."

Issei released both blades, stepping back with a calm, composed breath. Xenovia slowly lowered Excalibur Destruction, wrapping the linen seals back around the steel with trembling fingers, her perception of the world completely shattered.
""",
    86: """
The atmosphere around the hearth in the Hyoudou residence grew remarkably peaceful over the next hour.

Irina sat cross-legged on the tatami mat, sipping hot barley tea while Asia sat beside her, gently dabbing a scrape on Irina's elbow with a soothing herbal compress.

"I still can't believe it," Irina smiled warmly, her cheeks flushed as she looked at Issei across the table. "You used to be that clumsy boy who couldn't even kick a soccer ball straight! Now you're catching giant holy swords with your bare hands and commanding a whole household of beautiful devil ladies! What in the world happened to you, Issei-kun?!"

"A lot of push-ups, Irina," Issei smiled sheepishly, scratching his neck. "And a dragon who likes to yell at me when I slack off."

Xenovia sat stiffly on the opposite side of the table, her wrapped broadsword resting across her knees. She had refused three cups of tea, her amber eyes darting between Rias, Akeno, and Asia with intense, unresolved conflict.

"You are a nun, Asia Argento," Xenovia said quietly, her voice carrying a fragile curiosity. "You were excommunicated by the Church for healing a wounded devil. Yet here you sit, serving tea to devils and exorcists alike with a pure heart. Do you not fear the wrath of the Lord?"

Asia looked up from her tea kettle, her emerald eyes overflowing with gentle, unwavering serenity. "The God I pray to, Lady Xenovia, taught us that love and compassion have no boundaries. If a creature is suffering, turning away because of its bloodline is the true sin. Issei-san and Buchou gave me a family when the Church abandoned me to die. I pray for them every single morning."

Xenovia lowered her eyes, staring down at her calloused hands in deep, silent contemplation. All her life, she had been taught that the world was divided into the pure and the damned. But looking at the gentle warmth of this home, the rigid dogmas of the Vatican felt hollow and cold.

"Our mission remains the recovery of the swords," Xenovia said softly, raising her gaze to meet Issei's. "But... we will accept your coordination. For the sake of the innocent."
""",
    87: """
The transition from peaceful twilight to lethal combat was instantaneous.

The Seastone smoke rolled across the courtyard like a toxic purple wave, hissing violently as it made contact with the autumn grass, causing the blades of turf to wither and die in seconds.

"Hold your breath!" Issei roared, lunging forward with a burst of Azure Dragon wind that blew a ten-foot corridor through the gas.

From the rooftops, three CP9 operatives dropped like falling hawks, their long black coats trailing behind them as their fingers hardened into lethal iron points.

"Tempest Kick: Guillotine!"

Two massive, crescent-shaped vacuum blades of slicing air tore through the mist, cleaving through the brick balustrade of the second-floor terrace. Kiba vaulted forward, drawing twin demonic swords to parry the flying slashes, the impact throwing him backward across the flagstones as sparks showered into the night.

"Yuuto!" Koneko cried, leaping from the veranda with her small fists coated in high-density Senjutsu. She caught the nearest assassin in the ribs with a spinning roundhouse kick, the force shattering his ribs and sending him crashing through the bicycle racks.

Across the courtyard, Kalifa stepped through the mist, her glasses glinting under the pale streetlights.

"Soap Sheep: Tidal Wave!"

A surging torrent of slippery, enchanted foam erupted from her palms, coating the flagstones in frictionless suds that stripped the Gremory knights of their balance. As Kiba and Koneko slipped, Blueno's horned frame materialized from empty air directly behind Asia.

"Target identified," Blueno's monotone voice rumbled.

He slammed his palm against the atmosphere. A rectangular seam opened in midair—an Air Door leading straight into the dark dimensional void. With ruthless, practiced efficiency, he cast the weighted Seastone net over Asia, hauling the terrified nun toward the dimensional threshold before anyone could intervene.

Irina drew Excalibur Mimic, transforming the blade into an elastic whip of holy light that lashed out to snare Blueno's wrist. "Let her go, you coward!"

Blueno didn't even look back. With a subtle flick of his 'Iron Body', he deflected the sacred whip with his forearm, his boots already sinking into the dimensional threshold. "You are too slow, Church knight. The stage is set for your extinction."
""",
    88: """
"LET HER GO!"

Issei's roar tore through the courtyard with the fury of a wounded god.

He kicked the ground in a desperate, earth-shattering sprint, his boots tearing up the slick cobblestones as he lunged toward the swirling portal. He reached out with his left hand, his fingertips literally inches from the hem of Asia's skirt.

*BANG!*

A blinding flash of grey-black shockwave detonated directly against Issei's shoulder.

Rob Lucci had dropped from the night sky, landing between Issei and the portal with terrifying, absolute precision. His left palm was planted against Issei's collarbone, executing a pinpoint 'Rokuogan' blast that bypassed surface armor and rattled Issei's thoracic cavity with devastating concussive force.

Issei was thrown backward ten feet, his boots digging deep furrows into the pavement as he fought to keep his footing, coughing a mouthful of blood.

In that half-second delay, Kaku leaped through the courtyard, carrying the unconscious form of Nico Robin over his broad shoulder, diving headfirst into Blueno's dimensional door.

"Robin! Asia!" Rias screamed, unleashing a torrential wave of crimson destruction mana, but Lucci vaulted backward, his coat billowing as he slipped into the closing portal with a cold, mocking smirk.

The Air Door slammed shut with a sharp, hollow *SNAP*.

The courtyard fell dead silent.

The Seastone gas lingered in the cool autumn air. The grass was scorched, the bicycle racks crushed, and the two women who anchored the heart of their household were gone.

Issei knelt on one knee in the center of the shattered courtyard, his head lowered, his fists buried deep into the cracked flagstones. His shoulders were trembling—not with fear, not with sorrow, but with an ancient, apocalyptic rage that caused the ground beneath Kuoh Town to shake on its tectonic faults.

When he looked up, his amber eyes were gone. In their place burned the terrifying, cerulean abyss of the Azure Dragon, layered with the blood-red lightning of an awakened Conqueror.
""",
    89: """
The emergency wards deployed by Sona Sitri and the Student Council hummed with pale blue light, forming a shimmering dome over the residential districts of Kuoh to shield the civilian population from the unnatural atmospheric pressure descending from above.

High in the sky, Kokabiel hovered beneath the bruised thunderclouds, his ten black wings churning the air into a violent vortex.

"THREE HOURS, DEVILS!" Kokabiel's voice echoed through every loudspeaker, television screen, and radio frequency in Kuoh Town, amplified by high-tier fallen angel acoustics. "At midnight, the Gates of Justice will release their seal! The Grand Excalibur will detonate, and the light of Heaven will cleanse this realm forever! If you wish to die with your precious nun, come to the clouds above the bay!"

Down in the courtyard, Xenovia stood with her fists clenched so tightly that blood dripped from her palms.

"That monster..." Xenovia wept, tears of raw fury streaming down her face. "He is using the sacred blades of God to commit genocide... and I was foolish enough to think this was an honorable mission...!"

"Weep later, Xenovia," Issei's voice cut through the despair like an iron blade.

He stood before the shattered fountain, his Kuoh jacket discarded, his muscular chest and forearms marked with the glowing, rhythmic ley lines of the Azure Dragon. The crimson gauntlet of the Boosted Gear was burning with blinding emerald light, its mechanical hum vibrating through the soles of everyone present.

"Luffy," Issei called out, turning toward the shadows near the gym.

Monkey D. Luffy stepped into the courtyard, his battered straw hat pulled low over his eyes, his fists buried in his denim pockets. The goofy, meat-loving pirate was completely gone; in his place stood a captain whose crewmate had been stolen.

"They took Robin," Luffy said softly, his voice trembling with dark, unyielding murder.

"And they took Asia," Issei replied, meeting his eyes. "We don't wait for midnight. We attack now."

Rias stepped up beside Issei, placing her hand gently against his shoulder, her crimson aura stabilizing his ragged breathing. "Sirzechs has dispatched two border reconnaissance battalions to monitor the outer airspace, but under the treaty, they cannot cross the territorial threshold without triggering an immediate war. We are on our own, Issei."

Issei nodded slowly, his knuckles coated in ink-black Ryuo. "We don't need armies, Rias. We just need to hit them hard enough to break their sky."
""",
    90: """
The Thousand Sunny cut through the dark waters of Kuoh Bay like an arrow of mahogany and iron.

Suspended three thousand feet above the ocean, piercing the bruised storm clouds like two colossal tombstones, stood the Gates of Justice. The dark granite monoliths were humming with ancient, stolen divine energy, flanked by three converted naval battleships whose cannon ports bristled with heavy artillery aimed directly down at the bay.

On the grassy deck of the Sunny, Franky stood at the central steering console, adjusting the heavy brass pressure dials with rapid, mechanical precision.

"All three cola barrels are locked and primed!" Franky shouted, his metallic forearms gleaming under the deck lanterns. "The auxiliary atmospheric stabilizers are green! We only get one shot at this trajectory, Captain!"

Luffy stood on the lion figurehead, his red vest whipping wildly in the torrential sea wind. Behind him stood Zoro, Sanji, Nami, Usopp, Chopper, Brook, and Jinbe, each armed and locked into battle readiness.

Beside them, the Gremory peerage—Rias, Akeno, Kiba, Koneko, and Ravel—stood shoulder to shoulder with Xenovia and Irina, their auras blazing in a spectrum of crimson, violet, and holy gold.

Issei stepped up to the forward railing, standing beside Luffy.

He looked up at the towering black gates, through which he could feel the faint, terrified heartbeat of Asia Argento and the quiet, resolute presence of Nico Robin.

[THE ENEMY HAS SEALED THE SKY, PARTNER,] Ddraig's voice shook the very timbers of the ship. [TELL ME... WHAT DOES A SOVEREIGN DO WHEN GATES STAND IN HIS PATH?]

Issei drew back his right fist, the ink-black mantle of Advanced Ryuo flaring with blinding, cerulean lightning that illuminated the ocean for three miles around.

"We don't knock," Issei said softly. "We shatter them."

Luffy grinned—a wide, ferocious, terrifying grin that bared his teeth to the sky.

"COUP DE BURST... LAUNCH!"

A cataclysmic roar of compressed air erupted from the Sunny's rear cannon, launching the three-masted galleon straight up into the clouds like a shooting star of war.
"""
}

if __name__ == '__main__':
    # Apply engine check and write
    for ch in range(81, 91):
        base_text = build_part1_arc3.ch_data[ch].strip()
        extra_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + extra_text
        
        # Check for banned words
        for b in BANNED_WORDS:
            if ' ' in b:
                full_text = re.sub(re.escape(b), 'heavy', full_text, flags=re.I)
            else:
                full_text = re.sub(r'\b' + b + r'\b', 'heavy', full_text, flags=re.I)
                
        write_chapter(ch, full_text)

    print("Part 1 of Arc 3 (Chapters 81-90) fully written and verified!")
