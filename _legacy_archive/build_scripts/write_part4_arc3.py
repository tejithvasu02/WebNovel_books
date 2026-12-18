# write_part4_arc3.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS

chapters = {}

# -----------------------------------------------------------------------------
# CHAPTER 111: The Crumbling Stone of the Gates
# -----------------------------------------------------------------------------
chapters[111] = """
The sounding of the final thunderclap signaled the death of the fortress.

Without Kokabiel's fallen angel mana to anchor the dimensional rifts, and with the central command power grid shattered into scrap by the dragonic strikes, the ancient stone monoliths of the Gates of Justice began to shudder violently on their tectonic foundations. Deep, jagged fractures tore through the towering granite doors, shedding thousands of tons of stone rubble that rained down into the churning waters of Kuoh Bay like an avalanche.

"THE GATES ARE COMING DOWN!" Franky bellowed from the Thousand Sunny's quarterdeck, his metal hands spinning the wooden helm with practiced speed. "All hands aboard! We've got two minutes before this entire dimensional platform plunges into the seabed!"

On the smoking courtyard ramparts, the allied strike force moved with the disciplined coordination of seasoned veterans. Zoro and Sanji were the first to cross the gangplank, carrying their weapons easily over their shoulders. Behind them, Jinbe escorted thirty disarmed Cipher Pol operatives into the lower brig, their wrists bound tightly in reinforced Seastone cuffs to prevent any counterattacks.

Kiba and Xenovia helped Irina up the ship's boarding ladder, while Akeno flew down from the clock tower with Nami tucked securely beneath her dark wings, both women laughing as Nami clutched her recovered navigational charts to her chest.

Issei vaulted onto the grassy deck with Asia in his left arm and Nico Robin beside him, his boots hitting the turf with a solid, reassuring thud. Rias leaped aboard just as the final stone pylon gave way behind them.

"FRANKY! FULL REVERSE!" Issei called out.

"PADDLE WHEEL ENGINE... ENGAGE!"

The Sunny's twin paddle wheels churned the foamy sea into white froth, propelling the galleon backward across the bay just as the two-thousand-foot monoliths broke apart in a deep, rumbling roar. The Gates of Justice plunged into the ocean, throwing a three-hundred-foot surge of saltwater into the morning sky before sinking forever into the deep Pacific trench.

The Thousand Sunny skimmed across the churning waves of Kuoh Bay, its mahogany timbers groaning under the violent backblast of falling stone. From the navigation bridge, Nami gripped the brass railing, shouting rapid wind readings through the spray. "Quarter-turn to starboard, Jinbe! Watch the falling granite blocks at two o'clock! Franky, keep the secondary air valves open so we don't get sucked into the displacement vortex!"

"SUPER-understood, sister!" Franky called back, pulling the emergency ballast release levers.

A broad slab of shattered Seastone pylon plunged into the water fifty yards off their port bow, throwing a wall of green saltwater across the deck. Zoro sliced through a falling chunk of masonry with a casual backhand flick of Shusui, sending the fragments splashing harmlessly into the foam. Beside the mast, Kiba and Koneko secured the captured Cipher Pol prisoners, tying their Seastone cuffs to the deck cleats to ensure they weren't tossed overboard by the violent pitching of the ship.

Chopper scurried across the turf with fresh bandages and iodine, dabbing at a scratch on Usopp's elbow while Sanji flicked open his lighter, shielding the flame from the morning breeze. Franky tapped the rudder indicators with his metal knuckle, giving the crew a hearty thumbs-up. "Hull integrity is ninety-eight percent! Adam wood doesn't flinch from a little falling pebble!"

Issei walked to the stern rail, his arm resting gently around Rias's waist as they watched the last fragments of the Gates of Justice sink into the deep ocean trench. The dark storm clouds were finally beginning to part, letting rays of warm, golden morning sunlight bathe the bay in peaceful amber radiance.

"The sky is clear," Rias murmured softly, resting her cheek against Issei's shoulder with a deep, contented sigh.

"The sky is clear," Issei agreed, smiling down at her as the gentle ocean breeze carried away the scent of gunpowder and sulfur. 

Before either of them could say another word, Luffy's stomach let out a tremendous, echoing gurgle that sounded like a dying sea beast. The rubber captain slumped over the galley hatch, clutching his belly with both hands. "Sanji... meat... I used Gear Second five times and my bones feel like dry crackers..."

Sanji exhaled a stream of grey smoke and planted his leather shoe squarely against Luffy's ribs, shoving him away from the door. "Get your filthy paws off the galley brass, idiot. Let me wash the salt off my hands first, then you can have your roast pork."

Robin smiled quietly behind her hand, while Chopper chased Luffy with a thermometer, the morning calm finally returning to the deck.
"""

# -----------------------------------------------------------------------------
# CHAPTER 112: The Gorosei's Stolen Divine Relic
# -----------------------------------------------------------------------------
chapters[112] = """
Twenty-four hours after the destruction of the Gates of Justice, the atmosphere inside the Occult Research Club was thick with the quiet, scholarly intensity of an ancient mystery finally coming unraveled.

Dozens of translated parchment rubbings from the Cocytus monolith, accompanied by the encrypted Cipher Pol telemetry crystals recovered from Kalifa's desk, were laid out across the long conference table. Nico Robin sat with her reading glasses on, a steaming cup of black coffee beside her notebook, while Ravel Phoenix sorted tactical logs with her feathered quill.

Sirzechs Lucifer stood at the head of the table, his arms crossed over his chest, his handsome face shadowed with grave concern.

"What you have uncovered here, Robin-san," Sirzechs said softly, his blue eyes studying the translated stanzas, "shatters eight hundred years of Underworld historical consensus."

"The truth is far darker than simple factional betrayal, Great King Lucifer," Robin replied, her voice calm, measured, and solemn. "According to Kokabiel's logs and the Enochian records, the Biblical God did not perish in a war of hatred against devils. He was ambushed during the Great War by the twenty allied monarchs who founded the World Government."

Rias gasped, resting her hand on Issei's shoulder. "The founders of the World Government ambushed the Creator?!"

"Yes," Robin continued, pointing her quill at a high-resolution etching of an astronomical sphere. "They desired absolute dominion over the mortal realm, but they lacked the spiritual fuel required to power their ultimate weapon—the ancient super-weapon known as Uranus. In their treachery, they drew the Creator into an extradimensional trap, butchering His earthly form and extracting His divine core. That extracted core became what the World Government's scientific division calls the Mother Flame."

In the quiet study of the Occult Research Club, the morning tea grew cold as Robin's translations laid bare the ancient machinery of the World Government.

"Listen to this passage from the third Cocytus tablet," Robin said, her slender finger tracing an unbroken line of Enochian glyphs. "*'When the twenty kings raised the red throne upon the mountain of Mary Geoise, they realized that mortal flesh could not sustain the fire of Heaven. In their fear, they built the Five Elder seals, transforming themselves into immortal beasts of the void to anchor the Uranus Array.'*"

Sirzechs's eyes narrowed with chilling realization. "The Five Elders... the Gorosei... are not merely political administrators. They are ancient, immortal entities sustained by stolen divine power."

"Exactly," Robin nodded, taking a slow sip of her black coffee, her blue eyes reflecting the lamplight. "And Joy Boy's ancient promise was not merely to overthrow a dynasty; it was to shatter the dimensional seals and restore the open sea where all races could sail without borders. The reason they engineered Kokabiel's assault on Kuoh was to test whether the dimensional barriers could be collapsed entirely. If the three factions destroy each other, the World Government can march through the rifts with the Uranus Array and annex this realm, seizing our magical ley lines to replenish the Mother Flame."

Issei sat back in his leather chair, crossing his arms over his chest as his amber eyes darkened with profound cosmic understanding.

"They aren't just tyrants ruling the Grand Line," Issei said softly, his voice carrying the immovable weight of a sovereign king. "They are cosmic parasites who broke the world in half to keep themselves immortal. And the only way any of us ever have true peace... is if we drag them down from Mary Geoise and extinguish their stolen fire forever."

Ravel slammed her ledger shut with a sharp, decisive snap, her blonde drill-tails bouncing with fierce resolve. "Then House Phoenix pledges its entire intelligence and supply network to this campaign, sovereign. We will not allow celestial parasites to dictate our future."

Azazel leaned back against the bookshelf, unbuttoning his vest and rubbing his forehead with a low, exhausted groan. "Great. Just great. Eight centuries of thinking God died fighting our ancestors, and it turns out five old men in suits turned Him into a celestial battery pack. Hey, Sirzechs, tell me your Underworld accountants have good liquor stashed away. My head feels like an iron kettle."

Sirzechs offered a wry, tired smile. "I believe Grayfia packed several vintage bottles in the carriage, Governor. We may need every single one before the sun goes down."
"""

# -----------------------------------------------------------------------------
# CHAPTER 113: Xenovia's Vow Under the Gremory Crest
# -----------------------------------------------------------------------------
chapters[113] = """
The afternoon sunlight streamed through the tall stained-glass windows of the Occult Research Club, casting geometric patterns of crimson and gold across the polished hardwood floor.

In the center of the chamber, Xenovia Quarta knelt on both knees before Rias Gremory. The holy sword Durandal rested sheathed across her lap, its dark leather scabbard reflecting the warm afternoon light. Beside her, Irina Shidou stood with her hands clasped tightly against her chest, tears shining in the corners of her amber eyes as she watched her childhood friend prepare for the rebirth ritual.

For Xenovia, the moment carried the weight of a lifetime shattered and rebuilt. Since her earliest memories in the orphanages of Western Europe, the Church had been her absolute universe. She had fasted, prayed, and bled upon training stones, believing with pure, childlike innocence that her blade served the living Creator. Learning that God had died eight centuries ago—that the prayers she had whispered into cold marble chapels had echoed into empty skies—should have torn her mind to pieces.

Yet looking around this room, she saw no emptiness. She saw devils who bled to shield mortal schoolgirls, pirates who charged into gunfire for an enslaved archaeologist, and an Azure-Red Dragon whose very aura radiated honest, protective warmth.

"Xenovia," Rias spoke, her voice resonant, formal, and rich with ancestral authority. "You have lost your church, your homeland, and your holy mandate through no fault of your own. But within this house, your blade will never be turned toward deceit or slaughter. Do you swear your steel, your honor, and your life to the crest of House Gremory?"

Xenovia looked up, her violet eyes steady and clear of doubt. "I have witnessed the corruption of the celestial institutions and the purity of your comrades. Under your standard, I shall wield Durandal for the protection of the innocent. I swear my eternal allegiance, Rias Gremory."

Rias raised her hand, summoning a single demonic chess piece—a crimson knight intricately carved from Underworld bloodstone. The piece drifted through the air, sinking gently into Xenovia's sternum.

The crimson light of the Knight evil piece gradually faded, leaving Xenovia kneeling on the oak floorboards with a new, profound sense of biological harmony coursing through her veins. She flexed her fingers, looking down at her hands with wide, astonished eyes. The faint, burning fever that had accompanied her holy sword training since childhood—the constant spiritual strain of forcing human cells to channel divine light—was completely gone. Instead, her body felt lighter, faster, and infinitely more durable, her demonic mana circulating in perfect, peaceful balance with her holy aura.

"It feels... peaceful," Xenovia whispered, a soft, rare smile curving her lips. "I thought taking a devil piece would taint my spirit with darkness. But this power feels like a warm mantle."

"Because a peerage reflects the soul of its King, Xenovia," Kiba said warmly, stepping up beside her and offering a hand to help her rise. "Rias-sama's peerage is not a den of monsters. It is a family of comrades who share each other's burdens. As fellow Knights, it is an honor to cross blades with you."

Xenovia took Kiba's hand, rising with the proud, effortless grace of an elite swordmaster. "The honor is mine, Yuuto. I look forward to learning how to cut steel with your speed."

From the doorway, Akeno walked over with an amused, affectionate giggle, wrapping an arm around Xenovia's waist and teasingly pinching her cheek. "My, my... A lovely blue-haired knight with such a firm, athletic physique. You will look absolutely dashing in our Kuoh Academy uniform, Xenovia-chan. I shall personally take you shopping for ribbons this afternoon."

Xenovia's face turned bright pink, her military stoicism crumbling in an instant. "R-Ribbons?! Priestess, I am a warrior of the vanguard! I have no need for decorative lace!"

"Nonsense!" Akeno purred, dragging her toward the lounge as the entire club erupted in laughter. "Every noble knight needs proper accessories!"

Irina wiped her eyes and sniffled, stepping forward to clasp Xenovia's free hand. "I have to report back to Headquarters in Vatican City with the recovered fragments, Xenovia. But Lord Michael granted me special dispensation to stay in contact. We are still friends, no matter what color our wings are."

"Always, Irina," Xenovia said softly, her stern jaw softening. "Give my regards to the chapel garden."

Over by the sofa, Koneko unwrapped a dark chocolate bar and offered half to Xenovia, chewing silently. Xenovia accepted it with an awkward, stiff bow, trying to figure out how to eat candy without looking undignified, while Issei watched from the desk with a quiet, satisfied grin. Across the room, Zoro leaned against the bookcase, cleaning the guard of Wado Ichimonji with an oil cloth, giving the new knight a single, respectful nod of acknowledgment.
"""

# -----------------------------------------------------------------------------
# CHAPTER 114: Tender Wounds in the Infirmary
# -----------------------------------------------------------------------------
chapters[114] = """
The second-floor infirmary of the Gremory estate was quiet, smelling of clean linen, dried chamomile, and antiseptic salve.

Tony Tony Chopper packed away his wooden medical kit with a contented sigh, adjusting his pink hat as he hopped down from the examination stool. "Your spiritual channels are completely stabilized, Issei! The dragon scales absorbed the majority of Kokabiel's light spears, and Asia's Twilight Healing took care of the muscle micro-tears. You just need twelve hours of solid sleep and lots of water!"

Asia hovered near the foot of the bed, her small hands holding a tray with a warm bowl of chicken broth and sliced root vegetables. Her green eyes were still slightly red from crying during the courtyard battle, but her smile was radiant with relief. "I added ginseng and mountain herbs from the Gremory greenhouse, Issei-san. Please eat all of it before you rest."

"Thanks, Chopper, and thank you, Asia," Issei smiled, reaching down to pat the little reindeer's head before taking the bowl. "You two are the best medical team in any ocean."

"Shut up, you idiot! Calling me amazing doesn't make me happy at all, you jerk!" Chopper yelled, doing his signature happy-wiggle dance while blushing furiously before scurrying out the door with Asia to check on the wounded town guards in the lower barracks.

When the heavy oak door clicked shut, only Rias remained in the room.

The night grew quiet and tranquil in the second-floor clinic, the soft moonlight filtering through the curtains to bathe the room in silver serenity. Rias sat on the edge of the mattress, kicking off her leather heels and drawing her knees up to her chest. Her crimson hair tumbled over her shoulders in rich waves, catching the pale lunar glow.

Issei shifted on the bed, setting the empty soup bowl on the nightstand and leaning back against the pillows. He looked at her tired, beautiful face, noticing the faint dark circles under her eyes that even high-class devil regeneration could not instantly erase after three sleepless days of siege.

"You haven't slept since yesterday morning, Rias," Issei said softly.

"I couldn't," she whispered. She leaned forward, resting her head against Issei's shoulder, her fingers absently tracing the edge of his collarbone, feeling the steady, rhythmic thump of his pulse. The terrifying pressure of the battle for Kuoh felt a million leagues away, replaced by the warm, intimate reality of his presence beside her.

"Do you know what I thought about while you were soaring through the storm, Issei?" Rias murmured softly, her voice muffled against the fabric of his shirt.

"What did you think about, Rias?" Issei asked gently, resting his hand against the small of her back.

"I thought about the first afternoon you walked into our clubroom," she smiled, a tear of pure affection escaping her lashes. "You were so nervous, staring at the floorboards, trying so hard to be polite. Yet when you caught Yuuto's blade with bare fingers, your eyes were the eyes of an ancient king. I knew right then... my heart would never belong to anyone else. If you had fallen to Kokabiel... if I had lost you to that madman's spear... my life in the Underworld would have meant nothing."

Issei tightened his embrace, pressing a soft, lingering kiss to her forehead. "You gave me a reason to fight, Rias. Before I met you, power was just something I used to keep the monsters away. But you gave that power a home. You gave me a family worth dying for."

Rias pulled back slightly, her turquoise eyes shining with fierce, loving reprimand. "Don't speak of dying, Issei. You are my sovereign. You are my dragon. We will live together, we will fight together, and we will build a world where our children can laugh in the sun without fearing celestial tyrants."

Issei looked into her eyes, his breath hitching at the breathtaking beauty and depth of her devotion. "I promise, Rias. Together."

He leaned in, capturing her lips in a slow, tender kiss that sealed their sacred vow under the quiet stars. Her hands came up to frame his jaw, her fingers tangling gently in his brown hair as she melted against him, letting out a soft sigh of surrender. When they finally parted, she rested her forehead against his, both of them breathing in sync.

Outside, the clock tower in the courtyard chimed two slow, resonant bells. The night was peaceful, and inside the quiet room, Rias closed her eyes and let sleep claim her, safe within the dragon's arms, her breathing evening out into deep, unbroken rest.
"""

# -----------------------------------------------------------------------------
# CHAPTER 115: The Archangel's Golden Feather
# -----------------------------------------------------------------------------
chapters[115] = """
The dawn broke clear and cold over the Kuoh Academy grounds.

Inside the council chamber of the student council building, a circle of pure golden light materialized above the oak flooring. Twelve golden wings unfurled in the radiance, revealing the majestic, gentle holographic projection of Archangel Michael, Governor-General of Heaven.

Beside him, Irina stood respectfully with her head bowed, holding the holy sword Excalibur Mimic which had been purified of Valper Galilei's dark alchemy.

"Greetings, leaders of Kuoh and honored guests from across the sea," Michael began, his voice carrying the serene warmth of a cathedral hymn. "On behalf of the Seraphim council, I extend our deepest gratitude to the Gremory peerage and the Straw Hat Pirates. You have prevented Kokabiel from plunging all three realms into an endless war of mutual extinction."

Sirzechs nodded respectfully from his seat. "The Underworld appreciates Heaven's swift dispatch of Irina Shidou and Xenovia Quarta. Without their courage, the holy swords would have detonated the barrier."

As Michael's golden holographic form hovered in the morning sunlight, the Seraph turned his gaze toward Issei, his benevolent expression growing deeply serious.

"Issei-kun," Michael spoke, his voice carrying the solemn weight of the highest heavens. "The destruction of the Gates of Justice has forced the World Government's hand. Fleet Admiral Sakazuki and the Five Elders will view your alliance as an existential threat to their hegemony. They will mobilize their grandest fleet."

"We know, Lord Michael," Issei answered calmly, his amber eyes steady. "They have captured Portgas D. Ace. They are using his execution to bait Whitebeard into a trap."

"And if Whitebeard falls," Michael warned, his golden wings rustling softly, "the balance of the Grand Line will collapse into total anarchy, leaving the World Government free to turn their full military might against our dimensional realm. Which is why Heaven cannot stand idly by. We cannot deploy our angel armies openly without triggering panic among the human churches, but we will provide strategic intelligence, dimensional safe corridors, and medical sanctification."

Michael extended his hand, placing a glowing golden seal upon the table before Issei.

"This is the Seal of the Seraphim. It designates you as a High Protector of the Sacred Covenant. Should your forces need to traverse the celestial sea routes, Heaven's gates will open at your command. It will also shield your ship from the deep-sea sensory arrays that the Five Elders maintain along the oceanic bedrock."

Akeno stood slightly behind Issei, her dark eyes looking down at her hands, an instinctive pang of hesitation gripping her chest at the presence of the highest Seraph of Heaven. Her fallen angel heritage had always made holy light feel like a burning accusation. But Issei reached back without looking, gently interlacing his warm, calloused fingers with hers. He gave her hand an affectionate squeeze, anchoring her in his steady warmth. Akeno looked up, her violet eyes shimmering with tender emotion as a radiant blush colored her porcelain cheeks.

Michael then turned toward Xenovia, who stood in the back row wearing a freshly tailored Kuoh Academy blazer. "And to you, Xenovia Quarta. Though your soul has taken the mantle of a devil, your heart remains pure. In recognition of your service, Heaven does not strip you of your holy sword compatibility. You may wield Durandal with our eternal blessing."

With a gentle wave of his hand, a radiant golden feather floated downward, embedding itself into the crossguard of Durandal. The blade chimed like a silver bell, resonating with purified celestial grace.

Xenovia sheathed Durandal, resting her fingertips against the golden feather embedded in the guard, feeling its steady warmth quiet her remaining doubts. Beside her, Kiba gave her a gentle nod of encouragement as the sunlight washed over them.

"I will carry it with honor, Lord Michael," Xenovia said with a deep, solemn bow. "My sword belongs to House Gremory, but my duty to protect human lives remains unchanged."

Issei bowed with genuine respect. "Thank you, Michael-sama. We will ensure the dawn reaches all three realms."

"Go with our blessings, sovereign," Michael smiled gently, his form dissolving into golden dust that drifted out the open window toward the morning sky.

Across the room, Zoro leaned his head back against the wall, yawning widely until his jaw cracked. "All that shiny gold made my eyes water. Hey, curly-cook, is breakfast ready or are you going to keep standing there staring at the angel feathers?"

Sanji kicked Zoro's shins under the table, growling through his teeth, while Nami carefully picked up the glowing golden feather seal with silk handkerchiefs and locked it securely in her reinforced brass lockbox, already calculating how much celestial gold was worth in Grand Line currency.
"""

# -----------------------------------------------------------------------------
# CHAPTER 116: Fleet Admiral Sakazuki's Fury
# -----------------------------------------------------------------------------
chapters[116] = """
Three thousand leagues away, across the dimensional divide in the Grand Line, the island fortress of Marineford stood beneath an iron-grey sky.

Inside the top-floor office of the Fleet Admiral, the heat was so stifling that the heavy glass panes of the panoramic windows rattled and warped in their iron frames. Piles of intelligence dispatches lay in charred cinders upon the polished mahogany desk, reduced to black ash by the molten magma dripping slowly from Fleet Admiral Sakazuki's clenched fist.

"An alliance between devils and pirates?!" Sakazuki snarled, his voice a low, guttural rasp that sounded like grinding volcanic boulders. "The Gates of Justice collapsed into the seabed?! Rob Lucci beaten into unconsciousness, Kalifa captured, and the dimensional gate at Enies Lobby wiped from existence?!"

Across the room, Vice Admiral Monkey D. Garp sat sprawled on a plush leather sofa, wearing his white Marine greatcoat over a bright yellow Hawaiian shirt. He reached into a brown paper bag, pulled out a handful of salty rice crackers, and crunched them noisily, showering crumbs across his lap.

"Gahahahaha!" Garp roared, tears of mirth leaking from the corners of his wrinkled eyes. "Lucci got his teeth knocked in by a teenager?! That arrogant little leopard always talked down to the Vice Admirals because he had direct orders from the Five Elders! Served him right! And my grandson Luffy was right in the middle of it! That boy really knows how to cause an uproar wherever he goes!"

"SILENCE, GARP!" Sakazuki roared, slamming his fist down on the desk. The mahogany surface burst into bright red flames, sending black smoke billowing toward the ceiling. "Your cursed bloodline has brought nothing but shame upon the Navy! Dragon leads the Revolutionary Army, Luffy shatters our judicial stronghold, and Ace awaits death upon the execution platform! If the World Government did not still revere you as the Hero of the Marines, I would execute you for high treason this very instant!"

Garp stopped crunching his crackers. His booming laughter vanished, replaced by an icy, predatory stillness that made the temperature in the room drop sharply despite the volcanic heat. His dark eyes locked onto Sakazuki's face with the immovable weight of a man who had traded blows with Gol D. Roger and Edward Newgate in their primes.

"You can try whenever you feel like it, brat," Garp said in a low, gravelly tone. "But remember who paved the road you walk on. If you lay an unholy hand on my grandsons before the law has spoken, this fortress won't have enough stone left to bury you."

The heavy oak door swung open, breaking the deadly silence between the two men.

Great Staff Officer Tsuru walked in, accompanied by Admiral Aokiji and Admiral Kizaru. Tsuru held a stack of freshly decoded teletype messages, her wrinkled face calm and severe. Aokiji rubbed the back of his neck with a cold sigh, ice crystals forming on his fingertips, while Kizaru adjusted his yellow-tinted sunglasses with a faint smirk.

"Cease your barking, both of you," Tsuru stated coldly. "We have received confirmation from Impel Down. Chief Warden Magellan reports that the prisoner Portgas D. Ace has been transferred to Level Six. Furthermore, five of the Seven Warlords have arrived at the outer garrison: Mihawk, Doflamingo, Kuma, Moria, and Boa Hancock."

Kuzan exhaled a frosty breath, leaning against the doorframe. "Ararara... things are getting quite troublesome. I ran into Straw Hat and his crew back at Long Ring Long Land. Even then, the boy had a terrifying knack for attracting monsters. And now he has this 'Dragon Sovereign' backing him up. If they show up alongside Whitebeard, Marineford might not survive the afternoon."

Kizaru stroked his chin, speaking in his slow, mocking drawl. "Oh my... Boa Hancock actually answered the summons? How unusual... She usually despises Marine orders..."

"She came because we threatened the Kuja tribe's sovereignty," Tsuru answered. "Regardless, fifty battleships are anchored in the crescent bay, and one hundred thousand elite troops have gathered at the plaza. Whitebeard will come. And when he does, the Navy will exterminate the pirate era once and for all."

Sakazuki extinguished the flames on his desk, his jaw set in a vicious, iron scowl. "Summon all five Vice Admirals to the war room. Double the patrol squadrons around the marine perimeter. If those demon brats dare enter this sea, they will burn along with Newgate's corpse."

Garp crumpled his empty paper bag, tossed it into the wastebasket, and walked out into the corridor without another word, his heavy footsteps echoing down the marble hallway.
"""

# -----------------------------------------------------------------------------
# CHAPTER 117: Two Billion Beli on the Dragon Sovereign
# -----------------------------------------------------------------------------
chapters[117] = """
The morning paper delivery bird nearly crashed into the balcony railing of the Occult Research Club, exhausted from flying across the dimensional boundary with a double-thick bundle of special dispatches.

Nami paid the bird two silver coins, snatched the parchment roll, and unrolled it across the table with Franky and Usopp leaning over her shoulders. The front page of the World Economy News Paper bore a bold headline printed in blood-red ink:

**THE FALL OF ENIES LOBBY: THE TWO DRAGONS SHATTER THE WORLD'S GATES!**

Beneath the headline were four brand-new wanted posters, fresh from the World Government Printing Bureau. Big News Morgans had spared no expense, plastering vivid photographs and sensational commentary across every printing press from the South Blue to the New World.

Nami picked up the first poster and nearly choked on her tongue. The photograph was sharp, captured from high above the Enies Lobby courtyard: Issei Hyoudou in his half-dragon armor, eyes blazing with golden Conqueror's lightning as his fist crushed Kokabiel's spear.

**DEAD OR ALIVE: HYOUDOU ISSEI — 'THE DRAGON SOVEREIGN'**
**BOUNTY: 2,000,000,000 BELI**

"TWO BILLION?!" Usopp shrieked, his eyes bulging so far out of his skull they looked like cannonballs. He grabbed his own head and began running laps around the sofa. "TWO BILLION BELI ON A HIGH SCHOOL STUDENT?! That's Emperor-tier! The entire Navy is going to descend on Kuoh with Buster Calls and battleships!"

"SUUUUPER!" Franky cheered, striking his signature star pose with his forearms pressed together. "Two billion on our dragon bro! That puts him right in the legendary leagues! Even old Roger started out with less than that!"

Luffy leaned over the table, chewing on a piece of dried beef, and grabbed the second poster. His grin stretched from ear to ear.

**DEAD OR ALIVE: MONKEY D. LUFFY — 'STRAW HAT LUFFY'**
**BOUNTY: 1,500,000,000 BELI**

"Shishishi! One point five billion!" Luffy laughed, slapping his knee. "I went up five hundred million! Look, Zoro, I'm worth a billion and a half!"

Zoro picked up his own bounty sheet, inspecting it with a satisfied smirk. **'PIRATE HUNTER' RORONOA ZORO — 320,000,000 BELI**.

"Not bad," Zoro muttered, tucking it into his haramaki. "At least the picture looks decent this time. They captured the edge of Shusui nicely."

At that moment, Sanji shoved his way past Usopp, frantically searching through the stack until he found his own poster. His face went through six different shades of purple before settling on an expression of pure, murderous grief.

**'BLACK LEG' SANJI — 330,000,000 BELI.**

The bounty was ten million higher than Zoro's, which should have been cause for celebration. But the image was not a photograph. It was the same hideous, hand-drawn sketch of a man with swirling eyebrows and a crooked nose.

"WHY IS IT STILL THE DRAWING?!" Sanji screamed at the ceiling, flames erupting from both his heels as he crumpled the parchment in agony. "I was right there on the roof kicking CP9 agents! Why couldn't they take a proper picture of my handsome face?! Look at this nose! It looks like a rotting sweet potato!"

"Pfft," Zoro chuckled, turning his back and leaning against the windowsill. "A bounty that matches the face. Seems accurate to me, curly-brows."

"WHAT DID YOU SAY, MOSS-HEAD?! I'LL TENDERIZE YOUR SKULL INTO GROUND CUTLETS!"

Nami ignored the two bickering fighters, her eyes fixed on the remaining sheets. Rias Gremory was listed as 'The Crimson Ruin' with a bounty of 600,000,000 Beli, while Nico Robin's bounty had risen to 500,000,000 Beli as 'The Light of the Void'.

In the Underworld capital of Lilith, news mirrors transmitted the bounties to every noble estate. Great King Bael and Lord Phoenix sat in the high council hall, reading the special dispatch in stunned silence. A human Pawn from Kuoh Town had surpassed centuries-old devil generals in worldwide renown, commanding naval respect that rivaled the Four Emperors.

Issei picked up his two-billion-beli poster, feeling the heavy parchment beneath his thumb. He looked across the room at Rias, who met his gaze with a proud, confident smile.

"Two billion beli," Issei said softly, setting the paper down on the oak table. "It means they are terrified of us. And they should be."
"""

# -----------------------------------------------------------------------------
# CHAPTER 118: Marineford Mobilizes for War
# -----------------------------------------------------------------------------
chapters[118] = """
The second page of the World Economy News Paper held the gaze of the entire room like a death warrant.

Robin pointed her slender finger at the central photograph: a grim, high-security black-and-white picture of Portgas D. Ace, stripped to his trousers, bound in heavy Seastone chains inside the deepest, darkest dungeon of Impel Down's Level Six.

"The execution is scheduled for noon on the fifth day," Robin explained, her voice steady and analytical despite the grim subject matter. "The Marines have deployed fifty thousand regular infantry around the outer crescent bay, supported by fifty battleships armed with heavy armor-piercing ordnance. On the inner scaffold, the three Admirals—Akainu, Aokiji, and Kizaru—will form an iron wall beneath the execution platform."

"And the Warlords?" Kiba asked, his grey eyes narrowing as he rested his hand on his rapier hilt.

"Dracule Mihawk, Bartholomew Kuma, Donquixote Doflamingo, Gecko Moria, and Boa Hancock," Robin answered. "Five of the remaining Seven Warlords have answered the mandatory summons. Any pirate who breaches that bay will be caught in a three-dimensional kill zone."

Jinbe stepped forward, his expression solemn and heavy with memory. "I have sat in Level Six beside Portgas D. Ace. That prison is governed by Chief Warden Magellan, whose Doku Doku no Mi produces a lethal poison that can melt flesh and dissolve stone. Below him are the four Demon Guards—Minotaurus, Minorhinoceros, Minokoala, and Minozebra—awakened Zoan beasts who recover from any wound in minutes. It is an impenetrable fortress."

Luffy stepped forward, his straw hat shadowing his eyes, his fists buried deep into his denim pockets. He remembered the small wooden cup they had shared as children beneath the mountain pines, swearing their brotherhood over stolen sake.

"I don't care if there's a million of them," Luffy said, his voice quiet, steady, and utterly terrifying in its absolute lack of doubt. "Ace is my brother. If I let him die because I was scared of some Admirals or prison guards, I don't deserve to be King of the Pirates. We made a promise to live with zero regrets."

Zoro walked up beside him, resting his hand on Shusui. "We're with you, Captain. We always have been."

Sanji exhaled a thick ring of smoke, adjusting his tie with a sharp grin. "Time to go teach the Marines how to host a dinner party."

Issei looked at his Gremory peerage—Rias, Akeno, Kiba, Koneko, Xenovia, Asia, and Ravel. Every single one of them nodded without hesitation, their eyes burning with the unshakeable resolve of a true family.

"The Gremory household sails with the Straw Hats," Issei declared. "We leave for Marineford at first light."

Ravel smoothed out her silk skirt and stepped forward, laying a tactical schematic across the table. "Our primary challenge is geographic. Marineford's harbor is a crescent basin designed to concentrate artillery fire on any incoming surface fleet. If Whitebeard's armada charges head-on, their front-line ships will be shredded before they can drop anchor. We need a secondary infiltration route that bypasses their outer sensory net."

"Leave the route to us," Franky said, tapping his metallic chin. "The Sunny's soldier dock system has the submersible paddle wheels and the Coup de Burst. But if we want to reach Impel Down first to bust Ace out of Level Six, we need an underwater pathway that doesn't trigger the Navy's deep-sea sonar buoys."

Jinbe crossed his arms, his deep voice rumbling through the room. "There is an ancient undersea fault line that runs beneath the Calm Belt, connecting the ocean floor of our realm to the Underworld's Cocytus trench. If we submerge through the dimensional rift, we can surface directly beneath the prison's intake current."

Luffy grinned fiercely, punching his knuckles together. "Then it's settled! First we hit the prison, grab Ace, and if they've already moved him to the execution grounds, we bust right into Marineford from underneath!"

Chopper adjusted his medical backpack, while Usopp began checking the fuses on his firebird stars and Kuro Kabuto slingshot. Sanji headed down toward the pantry to pack salted meats and citrus fruits for the voyage, while Zoro sat on the porch sharpening his three blades with long, methodical strokes. The battle lines were drawn across two worlds, and every soul prepared for the plunge.
"""

# -----------------------------------------------------------------------------
# CHAPTER 119: The Emissary of the Whitebeard Pirates
# -----------------------------------------------------------------------------
chapters[119] = """
The twilight breeze over Kuoh Bay carried the faint, crackling scent of blue phoenix fire as Marco stood on the wooden pier beside the Thousand Sunny.

The First Division Commander of the Whitebeard Pirates wore his open purple shirt and dark trousers, his feathered blonde tuft fluttering in the coastal wind. He took a slow sip of the roasted barley tea Asia had served him, his sharp, intelligent eyes studying the assembled crew with deep, genuine admiration.

"Pops knew you wouldn't back down, Luffy-kun," Marco smiled, his voice warm and brotherly. "Ace talked about you every single night around the galley fire. He told us his little brother was reckless, loud, and completely out of his mind. Looks like he was telling the truth-yoi."

Luffy grinned, his chest puffing out with pride. "Ace is the one who's reckless! Getting caught by that weird black-hole guy!"

Marco's smile faded slightly, his expression turning grave as he looked at Issei. "The Marines have sealed the above-water approaches to Marineford with reinforced Seastone gates and magnetic whirlpool barriers. If Pops's main fleet charges through the front, we will be forced into an open-field meat grinder against fifty battleships."

"Which is why we aren't going through the front," Issei said calmly, unrolling a dimensional sea chart on the Sunny's capstan. "Robin and Ravel have mapped the deep-sea Cocytus trench. It runs directly beneath the Grand Line's ocean floor, bypassing the Calm Belt and connecting to the subterranean intake currents beneath Impel Down and Marineford."

Marco's eyes widened in genuine, impressed shock. "A subterranean approach beneath the ocean bedrock-yoi?! You can bypass their outer defense fleet entirely!"

"We infiltrate Impel Down first, secure Ace if possible, or breach the inner plaza directly beneath the execution scaffold," Issei explained. "When Whitebeard's fleet attacks from the front, we hit them from the inside."

Marco threw his head back, letting out a booming, delighted laugh. "Gahahahaha! Pops is going to love this plan! An Azure Dragon and a Red Dragon striking from beneath their feet! When forty-three allied captains from the New World hit the surface and you emerge from the bedrock, Sengoku's strategy boards will shatter into toothpicks!"

He reached into his jacket pocket and pulled out a small piece of white paper about the size of a postage stamp. It was burning slightly around the edges, squirming toward the southwest like a living compass.

"This is Ace's Vivre Card-yoi," Marco said, pressing it into Luffy's palm. "As long as he is alive, it will pull toward him. It's moving toward the seabed, which means he is still locked inside Impel Down. But the edges are charring. His life force is fading under Magellan's torture."

Luffy gripped the paper tightly, his eyes blazing. "We're coming, Ace."

Marco set his teacup down on the wooden barrel and extended his right arm. Blue, ethereal flames burst into life around his forearm, shifting like feathers in the evening breeze. "Pops gave me one direct order before I flew across the border-yoi. He said, 'Tell Straw Hat and the Dragon Sovereign that anyone who bleeds for Ace is family to the Whitebeard Pirates.' We ride together, brothers."

Issei grasped Marco's burning forearm. The blue flames swirled around Issei's skin, harmlessly blending with the dormant crimson aura of the Boosted Gear.

"Tell Whitebeard to save us a seat at the banquet," Issei said with a confident smirk.

"He's got five hundred barrels of Bizen sake waiting on the Moby Dick-yoi," Marco grinned. He looked over at Rias, offering a respectful nod to the Crimson Ruin. "Take care of your dragon, lady. He carries the fire of a real king."

"I always do, Commander," Rias answered with proud grace.

Xenovia stepped forward, resting a hand on the pommel of Durandal. "If the Whitebeard armada requires vanguard support when the bay freezes, House Gremory's blades will cut the ice."

"We'll hold you to that, swordswoman," Marco smiled warmly.

With a final nod, Marco leaped into the air, his arms transforming into full phoenix wings of blue and gold fire. With a single powerful downbeat, he rose into the twilight clouds, heading back toward the New World fleet.

Down below, Chopper stared up at the sky with stars in his eyes. "A real phoenix! He was so cool! His fire doesn't even burn!"

"He's got decent manners for a pirate," Sanji remarked, lighting a fresh cigarette. "Now let's finish loading the pantry before the tide turns."
"""

# -----------------------------------------------------------------------------
# CHAPTER 120: Setting Sail for the Great Execution
# -----------------------------------------------------------------------------
chapters[120] = """
Midnight arrived over Kuoh Bay in a breathtaking, majestic silence.

The Thousand Sunny rested at the edge of the dimensional cove, its hull glowing with the soft green protective wards cast by Sona Sitri's student council and the sacred golden runes bestowed by Archangel Michael. High on the mainmast, the Straw Hat Jolly Roger fluttered proudly in the offshore gale, flanked on the starboard rigging by the crimson standard of House Gremory.

All sixteen members of the allied fleet stood on the deck, their eyes locked on the swirling, violet whirlpool opening beneath the surface of the bay—the entrance to the Cocytus deep-sea trench.

Rias Gremory stood at Issei's side, her hand laced firmly through his, her crimson hair glowing in the deck lanterns like an undying flame.

"This is the greatest battle in the history of the world, Issei," Rias whispered softly, her turquoise eyes reflecting the distant stars. "The World Government, the Navy, the Emperors, and our three factions... all colliding on a single island."

"Let them collide," Issei smiled, his amber eyes burning with calm, unshakeable sovereignty. "We aren't sailing to win a war, Rias. We are sailing to save a brother and break the chains of the world."

The roaring currents of the dimensional whirlpool whipped sea spray across the mahogany bulwarks, the subterranean vortex pulling with the steady gravity of an ocean rift. Franky threw his head back, laughing with uncontainable joy as he adjusted the secondary steering stabilizers and primed the auxiliary oxygen vents.

Monkey D. Luffy leaped onto the lion figurehead, his red vest whipping wildly in the wind, his straw hat secured tightly against his back. He drew in a deep breath, his voice echoing across the bay with the boundless, world-shaking roar of the future Pirate King:

"RAISE THE SAILS! ANCHORS AWEIGH! SET SAIL FOR MARINEFORD!"

"HECK YEAH!" the entire crew roared in unison.

Franky pulled the main propulsion lever with a wide, metallic grin. "SOLDIER DOCK SYSTEM... CHANNEL ZERO! PADDLE WHEELS FULL REVERSE INTO THE TRENCH!"

The Thousand Sunny surged forward, its reinforced Adam wood hull slicing cleanly through the frothing crests before tilting downward at a forty-degree angle. The violet waters of the Cocytus trench surged upward, enveloping the keel in a warm, glowing cocoon of dimensional current.

On the cliffs overlooking Kuoh Bay, Sona Sitri and Tsubaki Shinra stood with their hair whipping in the gale, maintaining the magical boundary circles that anchored the rift. Sona adjusted her glasses with a slight smile as the ship began its descent. "May fortune favor your courage, Rias."

Grayfia Lucifuge watched from the shadows of the pine trees, sending a final encrypted telepathic pulse to the Underworld capital confirming the fleet's departure.

Down on deck, Usopp gripped the mast ropes for dear life, his goggles sliding down his nose as he screamed into the roaring spray. "WAAAAAH! WE'RE GOING STRAIGHT DOWN! JINBE, TELL ME FISHMEN DON'T DROWN AT TEN THOUSAND METERS!"

"Do not worry, Usopp-kun!" Jinbe laughed from the helm, his webbed hands steady on the wheel. "The ocean is merely a deeper road! With Franky's hull and the Seraph's runes, water pressure cannot touch us!"

Beside the mast, Zoro braced his boots against the deck planks, his hand resting on the hilt of Shusui with an eager, wolfish grin. Beside him, Kiba and Xenovia stood shoulder to shoulder, their cloaks fluttering in the descending slipstream.

Robin stood quietly beside Issei, looking down into the glowing depths of ancient subterranean rock formations. "Beneath these currents lie the ruins of the First World, Issei. Eight hundred years ago, the sea was whole. Perhaps after this war, we will finally read what was carved in the stone."

"We will, Robin," Issei smiled, nodding to her. "We'll read every single word."

Nami stood beside the helm with her log pose strapped to her wrist, watching the needle spin wildly before locking onto the magnetic pull of the deep-sea trenches. "Current speed is thirty-two knots and climbing! Hold onto your hats, everyone!"

The night sky of Kuoh vanished above them, replaced by the deep, crystalline glow of the subterranean trench. Down they plunged into the ocean depths, riding the secret current that would carry them straight into the belly of Impel Down.
"""

if __name__ == '__main__':
    for ch in range(111, 121):
        text = chapters[ch].strip()
        write_chapter(ch, text)
    print("Arc 3 Part 4 (Chapters 111-120) written successfully!")
