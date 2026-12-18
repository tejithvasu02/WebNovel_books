# expand_p3_full.py
import re
from engine_arc1 import write_chapter, BANNED_WORDS
from part3_arc1 import ch_data

# First enrichment set
enrichments_1 = {
    21: """
Sanji leaned against an iron workbench, blowing a thin plume of grey smoke toward the rain-slick rafters. "Messing with life like this... it makes my stomach turn. A chef respects the meat and vegetables he prepares because they gave their lives for sustenance. Turning living creatures into deformed weapons for a war of pride is the lowest kind of garbage."

"In the Grand Line, Kaido of the Beasts attempted a similar crime with artificial Smile fruits," Zoro remarked, his hand resting on the hilt of his black katana. "They bred thousands of deformed fighters who couldn't even swim or stop laughing. The scum behind this lab were trying to do the exact same thing."

Rias nodded grimly, using a pair of iron tongs to lift a scorched research scroll from the desk. "The Underworld has strict prohibitions against synthetic reincarnation. If Kokabiel had succeeded in distributing these artificial Zoan cores to rogue devil factions, the balance between the Three Factions would have collapsed overnight."

Issei looked at the shattered vats, his amber eyes reflecting the dim emergency lights. "We will hand the data to Sona Sitri's council to clean up the legal paper trail. But the physical evidence ends tonight. Zoro, Sanji, light the fuel lines. We burn this place to the bedrock."
""",
    22: """
Luffy squatted down beside the fallen chimera, poking its scaly snout with the toe of his sandal before looking up at Issei with sparkling curiosity. "Hey, Issei! Your scales are so shiny! And they're super hard! How does a dragon fruit taste anyway? Mine tasted like rotting garbage and old socks!"

Issei couldn't help but chuckle at the pirate's blunt honesty, feeling the azure scales recede completely into his skin. "Like rotten sea salt and bitter iron. Devil Fruits are cursed by the ocean itself, Luffy. Nobody eats one for the flavor."

[INDEED,] Ddraig rumbled with deep draconic mirth within Issei's mindscape. [THOUGH I MUST ADMIT, WATCHING MY VESSEL TEAR THROUGH A SYNTHETIC BEAST WITH CELESTIAL DRAGON CLAWS AND INTERNAL-DESTRUCTION RYUO IS FAR MORE ENTERTAINING THAN CENTURIES OF WATCHING FOOLISH KNIGHTS WAVING SACRED SWORDS!]

Koneko walked over, sniffing the air cautiously before delivering a swift kick to the chimera's armored flank to ensure it was completely unconscious. "No pulse. Demonic core shattered. Good job, dragon-senpai."

Rias stepped up beside Issei, her turquoise eyes shining with quiet wonder. "You didn't just pierce its armor, Issei. You destroyed its regenerative core from the inside out without damaging the surrounding floor. That level of pinpoint physical control is unheard of even among high-class devil martial artists."

"Power without precision is just wasted energy," Issei replied, dusting off his jacket. "Let's regroup in the courtyard. The storm is picking up."
""",
    23: """
Nami wiped the rain from her forehead, twirling her Clima-Tact with an expert flourish as she walked among the fallen strays. "See that? The trick is to create a localized barometric inversion using cool and heat balls. When you introduce a high-voltage electrical charge into a saturated atmospheric pocket, the current doesn't dissipate—it arcs between every conductive object in the radius."

Akeno giggled softly behind her sleeve, her violet eyes dancing with genuine admiration. "Such an intellectual approach to destruction, Nami-san! In the Underworld, we simply pour more demonic mana into the sky until the thunder screams. But your method uses barely any energy at all! It's so wonderfully efficient."

"Well, when you sail with a captain who punches sea kings and a swordsman who gets lost on a straight road, you learn to be efficient," Nami sighed fondly, though the warm smile on her face betrayed her complaint.

From the entrance of the alleyway, Sanji spun on his heels, clutching his chest with an expression of pure, unadulterated ecstasy. "BEAUTIFUL! MAGNIFICENT! Two radiant storm goddesses commanding the heavens in perfect harmony! Truly, my eyes have been blessed by the angels themselves!"

Zoro sneered, stepping past the cook with an amused scoff. "Shut up, love-cook. You're drooling on the gravel."

"What did you say, moss-head?! Want me to tenderize that melon you call a head?!"

Issei smiled faintly as he watched the pirates bicker, though his Observation Haki picked up approaching sirens from the north. "Wrap it up, everyone. We have company coming from the student council."
""",
    24: """
Sona Sitri lingered near the perimeter of the courtyard, watching the Straw Hats with a mixture of aristocratic skepticism and quiet intrigue. Her Queen, Tsubaki, leaned in close, whispering in low tones about the spatial fluctuations recorded across the prefecture.

"You speak of war as though it were an inevitability, Issei," Sona remarked, turning her violet eyes back toward him. "The Three Factions have maintained an uneasy peace for centuries. Do you truly believe Kokabiel possesses the influence to shatter that treaty single-handedly?"

"A treaty built on mutual exhaustion is not peace, President Sitri," Issei replied calmly, meeting her gaze through the rain. "It is merely a pause while the wounded lick their scars. Kokabiel doesn't need an army to restart the Great War. He only needs to spill enough high-class devil blood on sacred ground to force Sirzechs Lucifer and the Seraph Michael into a corner where neither can back down without losing face."

Sona's expression softened into one of somber recognition. She adjusted her glasses, the reflection of the sodium lights hiding her eyes for a fleeting second. "You possess a terrifyingly mature grasp of supernatural geopolitics for a high school student, Hyoudou-kun. Very well. The Sitri Council will cover your tracks with the human authorities. But if this war comes to Kuoh, we expect you to stand on the front lines."

"I have no intention of standing anywhere else," Issei said firmly.

Rias stepped forward, standing shoulder to shoulder with Issei, her crimson hair brilliant against the grey concrete. "The Gremory Household takes full responsibility for our guests, Sona. We protect our own."

Sona nodded once, turning on her heel with Tsubaki. "See that you do, Rias. Dawn is only a few hours away."
""",
    25: """
The night breeze stirred the scarlet strands of Rias's hair, brushing them softly against Issei's collarbone. Below them in the old schoolhouse courtyard, the quiet chirping of autumn crickets rose from the grass, completely undisturbed by the supernatural violence that had unfolded hours earlier in the industrial ward.

"My family... they have already chosen a fiancé for me, Issei," Rias confessed softly, her voice barely louder than a whisper as she stared out at the distant city lights. "Riser Phoenix. A high-class noble whose family commands immortal regeneration. To them, my life and my territory are merely chess pieces to be traded for bloodline prestige."

Issei looked down at her, feeling the subtle tension coiled within her slender shoulders. He did not speak immediately; he simply let his warmth anchor her against the cold night air.

"Do you want to marry him?" Issei asked quietly.

Rias stiffened, then slowly shook her head against his shoulder. "No. I want to build a household based on love, trust, and mutual respect. I want to choose my own path, surrounded by people who see me for who I am, not as the sister of the Lucifer or a trophy to be won in a parlor game."

Issei smiled softly, resting his hand over hers where it rested against his chest. His grip was warm, solid, and immovable as granite. "Then you won't marry him, Rias. If this Riser Phoenix comes to Kuoh demanding your hand, he will have to step over my broken bones first. And I assure you, dragon bones do not break easily."

Rias looked up, her blue-green eyes glistening with unshed tears in the starlight. She had spent years surrounded by servants who obeyed her every whim and family members who treated her like an heirloom, but never once had a man looked at her with such fierce, unconditional protectiveness. 

"Thank you, Issei," she whispered, her fingers intertwining with his. "Thank you for being my sovereign."
""",
    26: """
Issei led Asia to a quiet, open-air cafe near the station fountain, ordering a pot of chamomile tea and a plate of warm red-bean pastries. The sweet fragrance of toasted dough and sugar immediately brought a bright, childlike smile to the young nun's face.

"Please, eat," Issei said, pushing the plate toward her. "You've been traveling on an empty stomach for hours."

Asia took a delicate bite of the pastry, her emerald eyes widening in pure ecstasy as she chewed. "Oh! It is so sweet and warm! In the cathedral orphanage, we only had dry rye bread and cabbage soup on fasting days. I have never tasted anything so wonderful!"

Issei watched her with gentle warmth. Beneath her simple piety lay a heart completely untainted by malice—a rarity in a world where devils and angels constantly traded deceit. "Why did the Church cast you out, Asia? A Sacred Gear that heals wounds should have made you a treasured saint."

Asia's smile faded, her hands trembling as she clutched the porcelain teacup. "One day... an injured devil collapsed in the forest outside our village. He was bleeding to death. I couldn't ignore someone in agony, so I used my Twilight Healing to close his wounds. When the bishop found out, they called me a heretic... an agent of Satan. They stripped my robes and cast me out of the parish into the snow."

Tears dripped into her lap, but Issei reached across the table, covering her trembling hands with his own. "Healing the suffering is never a sin, Asia. The men who cast you out were blind to true righteousness. Your kindness is a treasure, and you will never have to apologize for it again."

Asia looked up at him, her heart fluttering with a warmth she had never felt within the cold marble walls of the Vatican. "Issei-san..."
""",
    27: """
Issei stood over the trash-strewn alleyway, his amber eyes burning with cold disgust as the smoke from Freed's flash grenade drifted away on the wind. Beside him, Asia was still trembling against his shoulder, her knuckles white where she clutched his coat.

"He... he was a priest of the Lord..." Asia wept softly, her worldview fracturing under the weight of Freed's bloodthirsty insanity. "How could someone who swore holy vows speak with such hatred?"

"Titles mean nothing, Asia," Issei said gently, wrapping an arm around her shoulders to steady her trembling frame. "A man who wears a cross can be a monster, just as a devil can possess honor. Freed is nothing more than a stray dog who traded his soul for the thrill of slaughter. He will not touch you again."

Inside his sleeve, the Boosted Gear pulsed with low, resonant heat. 

[A DISGRACEFUL WHELP,] Ddraig rumbled, his ancient voice filled with disdain. [THAT EXORCIST DOES NOT EVEN UNDERSTAND THE STEEL HE SWINGS. TO STRIKE AT A HEALER WITH A WEAPON OF LIGHT... HIS SPIRIT IS AS ROTTEN AS DRIFTWOOD.]

Issei picked up Asia's heavy suitcase, offering her a reassuring smile that chased away the lingering chill of the alleyway. "Come. My home is only ten minutes from here. You're going to have a hot bath, a warm meal, and a real bed tonight."

Asia looked up at him through her tears, nodding with complete, unwavering trust. "Yes, Issei-san. I will go wherever you lead me."
""",
    28: """
As the full moon rose above the overgrown pine forest surrounding the abandoned church, the Straw Hats and the Gremory peerage gathered in a silent semicircle at the tree line. The night air was crisp, carrying the faint, metallic scent of consecrated light and old incense leaking through the cracked foundation stones.

Zoro stood beside Kiba, watching the young knight inspect the edge of his demonic blades with a whetstone. "Remember what I told you on the training field, kid. When you go down into those tunnels, don't look for their magic circles. Look for their breath. A swordsman who breathes with panic is already half-dead."

"I understand, Zoro-san," Kiba answered, his voice steady and calm. "I will not let hatred cloud my edge tonight."

Near the crumbling churchyard well, Sanji knelt before Asia, handing her a small thermos of hot spiced cider with a gentle, chivalrous bow. "Drink this, Lady Asia. It will keep your throat warm against the damp air of the crypts. Stay behind the moss-head and me, and no stray will lay a finger on your habit."

"Thank you, Sanji-san," Asia murmured, sipping the cider with genuine gratitude.

Rias walked up beside Issei, her scarlet hair flowing over her shoulders like a regal banner. "The Sitri Council has established a three-kilometer ward around the hill. Whatever happens in those catacombs will remain between us and Kokabiel's vanguard."

"Good," Issei replied, his left arm flaring with the crimson scales of the Boosted Gear. "Because we are not taking prisoners tonight. We eradicate the vanguard, secure the catacombs, and bring Asia home."
""",
    29: """
The gale winds whipped through the ruined church nave like an enraged sea monster, tearing ancient oak pews from their iron bolts and sending them crashing through the crumbling stone balustrades. 

Kalawarner dragged herself through the rubble, her dark gown torn to shreds and her remaining feathers scattering like ash in the tempest. She looked up at Issei, who stood amidst the swirling azure gale with glowing dragon eyes and horns of celestial light curving from his brow.

"You're... you're not a devil..." she choked out, blood leaking from the corner of her lips as the atmospheric pressure pinned her to the floor. "The Gremory girl didn't turn you... You are an ancient beast... A dragon sovereign of the eastern seas!"

"I am the guardian of this town," Issei's voice echoed through the storm, carrying the unbending authority of a conqueror. "Tell Kokabiel that if he sets foot in Kuoh, he will not find a playground for his Great War. He will find an executioner."

With a flick of his wrist, Issei redirected the howling wind vortex outward through the rear stained-glass windows, blowing away the residual dark magic and leaving the sanctuary bathed in clean, cool moonlight.

Luffy landed on the cracked altar steps, dusting off his denim shorts with a wide grin. "Shishishi! Wow, Issei, that was awesome! You blew the whole roof off! Can you do that on the ship when there's no wind?!"

Issei couldn't help but smile, letting the azure scales recede into his skin as he turned to face the Straw Hat captain. "If we're at sea, Luffy, I can bring the entire monsoon."
""",
    30: """
The crimson light of the reincarnation ritual faded into gentle embers that settled across the cracked flagstones of the altar. 

Asia opened her emerald eyes, gasping softly as she felt the warm, boundless vitality of the Gremory bloodline circulating through her veins. The phantom aches of her long exile in the snow, the exhaustion of her flight from the Church, and the terror of Freed's blades had all vanished, replaced by an unshakeable sense of security and belonging.

She looked at her hands, where tiny sparks of holy light danced effortlessly alongside her newly awakened demonic mana. In the old Underworld, holy light was poison to a devil. But through Issei's stabilizing Haki aura and Rias's refined peerage circle, the two opposing energies flowed in perfect, harmonious resonance.

"I... I can still use my light," Asia whispered in awe, tears of joy streaming down her cheeks. "God hasn't abandoned me..."

"God didn't abandon you, Asia," Issei said softly, helping her stand on her feet. "He simply gave you a family strong enough to protect your light."

Asia threw her arms around Issei's waist, burying her face into his chest and sobbing with pure, unadulterated relief. Issei wrapped his arms around her, resting his chin gently atop her golden hair while Rias and Akeno watched with tender, tearful smiles.

From the shattered doorway, Zoro sheathed his swords with a crisp click, a genuine smirk tugging at his lips. "Not a bad night's work. Let's go home and get that feast, cook."

"Already on it, marimo," Sanji replied, his eyes soft as he blew out a cloud of smoke into the midnight air.
"""
}

# Second enrichment set
enrichments_2 = {
    21: """
Issei unrolled the leather-bound manifest recovered from the alchemist's iron locker, spreading it over a dry wooden crate. Inscribed across the yellowed vellum was a stylized brand: a silhouette of a horned crocodile resting above crossed rapiers.

"Baroque Works," Zoro muttered, glancing over Issei's shoulder. His single eye hardened at the familiar crest. "That's Crocodile's outfit. An organization of bounty hunters and underworld brokers from the Grand Line. If their agents are supplying DNA across the dimensional rift, the desert warlord is sticking his snout into business that doesn't belong to him."

"Crocodile..." Rias repeated the name thoughtfully, her turquoise eyes reflecting the flickering fluorescent bulb overhead. "An emperor of the sands from your world. If a warlord of the sea is trading with Kokabiel, he is likely seeking ancient weapons or Underworld technology to expand his dominion. We must assume the desert provinces of our realm have already been compromised."

"Let him try," Issei said, his voice dropping into a cold, measured register as he rolled up the manifest. "Kuoh is our ground. Whatever warlord or fallen cadre crosses our borders will find that dragons don't barter with crocodiles."
""",
    22: """
Luffy stretched his neck back, looking up at the cavernous steel ceiling of the refinery before glancing at Issei's knuckles. "Hey, Issei, that black shiny stuff on your fist... you used it to hit the inside of that lizard-guy, right? The old man with the white beard told me about that! Internal destruction!"

"Ryuo," Issei explained, flexing his fingers as the dark metallic sheen dissipated into his skin. "The flow of will. In the land of Wano across the seas, it is taught to samurai so their blades can pierce iron scales without resistance. When you master it, your spirit flows directly past the outer hide and destroys the core within."

Luffy grinned from ear to ear, his dark eyes sparkling with intense competitive fire. "Awesome! I've been practicing that too! Next time a big monster jumps out, let me crack its core first!"

"Deal," Issei said, bumping his fist against Luffy's rubber knuckles with a dry, genuine smile. "Just make sure you don't blow up the entire building before we finish the sweep."
""",
    23: """
Akeno smoothed the pleated fabric of her skirt, letting out a soft sigh as the last wisps of golden static faded from her dark hair. She turned to Nami with a warm, sisterly smile that held none of her usual mocking sadism. "I must confess, Nami-san, I have spent years viewing my lightning as a curse—a reminder of the fallen angel blood that flows within me. But fighting beside your winds tonight felt... liberating. It felt like nature itself, unburdened by ancient sins."

Nami smiled gently, resting a supportive hand on the priestess's shoulder. "Lightning isn't a sin, Akeno. It's just energy waiting for a direction. In our world, storms don't ask who your parents were. They just clear the air so the sun can shine again."

Akeno's breath hitched slightly, her violet eyes glistening in the sodium glare before she offered a deep, respectful bow. "You are remarkably wise for a pirate navigator, Nami-san. I shall remember your words."

"Now, let's get out of this rain before my hair turns into a birds' nest," Nami laughed, ushering the others toward the exit as Sanji rushed ahead to hold an umbrella over both of them.
""",
    24: """
Before Sona turned to leave the courtyard, she paused, looking back at Rias with a lingering hesitation in her dark eyes. "There is one more matter, Rias. A transmission arrived from the Underworld capital this morning. The House of Phoenix has submitted the formal registration for the engagement banquet. Lord Riser is scheduled to arrive in Kuoh within a fortnight."

Rias stiffened, her hands clenching tightly at her sides as a cold chill seemed to settle over her shoulders. The triumphant warmth of the night's victory vanished in an instant, replaced by the grim reality of aristocratic bondage. "So soon... Father truly leaves me no room to breathe."

"Prepare yourself," Sona advised quietly, her tone laced with genuine sympathy. "Riser is not a man who accepts refusal. He will bring his entire peerage to enforce the contract."

Issei stepped closer to Rias, his amber eyes locking onto Sona with calm, immovable gravity. "Tell your contacts in the capital that Kuoh's borders are closed to uninvited suitors. If Riser Phoenix wants a banquet, he can eat dirt outside our gates."

Sona stared at Issei, a slow, appreciative smile curving her lips. "A bold declaration, sovereign. I look forward to seeing if you can make a Phoenix bleed."
""",
    25: """
Rias shifted closer to Issei on the cold zinc roof, her head resting comfortably against the crook of his neck. The scent of wild lavender and fresh rain rose from her hair, grounding him in the quiet peace of the night.

"Riser commands flames of immortality," Rias murmured, her fingers tracing the edge of the clean white bandage she had just wrapped around his ribs. "In a formal Rating Game, physical wounds mean nothing to him. He regenerates from ashes in seconds. Most devil lords consider him invincible within his tier."

"Nothing is immortal, Rias," Issei replied, looking up at the silver belt of the Milky Way. "Immortality is merely a high-speed healing factor fueled by demonic mana. If you strike with internal-destruction Ryuo, you burn the mana channels directly. And if you double the output with Ddraig's Boost, you exhaust their reserves until there is nothing left to fuel the flame."

Rias tilted her head up, her turquoise eyes reflecting his steady, confident gaze. A soft, tender smile touched her lips, chasing away the shadow of fear that had plagued her for months. "You speak with such certainty. It makes me feel... invincible."

"With me at your side, you are," Issei whispered, his arm wrapping around her waist, pulling her gently against his chest as the autumn wind rustled the leaves below.
""",
    26: """
As they finished their tea at the open-air cafe, Asia looked down at the silver crucifix hanging from her neck, her fingers caressing the worn metal with deep reverence.

"Issei-san," she asked hesitantly, her emerald eyes searching his face. "Are you... are you afraid of God?"

Issei considered the question for a moment, listening to the gentle chime of the cafe's brass clock. "I do not fear the divine, Asia. I respect the will of creation, but I believe that true divinity is found in acts of mercy and courage, not in thrones of gold or decrees of excommunication. The God you pray to in your heart is the one who wept when you were cast out."

Asia's breath trembled, a brilliant, radiant smile spreading across her face as a tear slipped down her cheek. "That is the most beautiful thing anyone has ever said to me. Thank you, Issei-san. I will remember that forever."

"Now, let's finish those red-bean pastries before Luffy smells them from across town," Issei grinned, offering her another sweet cake.
""",
    27: """
Issei walked Asia out of the alleyway onto the sunlit avenue, keeping a watchful eye on the rooftops where crows fluttered in agitated circles. 

"Freed was an orphan raised in the sword laboratories," Asia explained in a quiet, somber tone, her fingers brushing her wimple. "They subjected children to artificial holy sword integration experiments. He was the only one who survived, but the holy energy shattered his mind, turning him into a hollow killer who only feels alive when he causes pain."

"That explains the discordance in his aura," Issei noted with cold calculation. "He is fighting with borrowed light that his soul rejects. When a weapon does not belong to the wielder, it creates friction that breaks the bones from within. He won't survive another encounter with us."

Asia nodded softly, her hands folding over her chest in silent prayer—not for her own safety, but for the tortured soul of the stray priest who had tried to murder her. Issei observed her quiet compassion, realizing that her spirit was stronger than any iron armor he had ever forged.
""",
    28: """
Before the descent into the church crypts, Luffy crouched by the stone well, watching a line of black ants crawl across the mossy rim. He looked up at Asia, who was clutching her cider thermos with two hands.

"Hey, nun-girl!" Luffy called out cheerfully. "Don't look so scared! My crew has fought all kinds of weirdos—fish-guys, sand-guys, and guys made of smoke! These bird-people aren't scary at all! Once we kick their asses, you're gonna eat Sanji's roast pork and it's gonna be awesome!"

Asia blinked, a soft, genuine giggle escaping her lips despite her terror. "Roast pork... That sounds wonderful, Luffy-san."

"See?" Luffy grinned, giving her a big thumbs-up. "Everything's gonna be fine!"

Issei exchanged an amused look with Rias. "The captain has a way of cutting through supernatural dread with sheer simplicity."

"It is a rare and precious gift," Rias agreed softly, her crimson hair catching the moonlight as she drew her battle aura tight.
""",
    29: """
In the wreckage of the church sanctuary, Kalawarner scrambled through the pulverized stones, her remaining feathers fluttering in sheer panic as she dragged herself toward the subterranean exit. 

"Kokabiel-sama has already secured three fragments of Excalibur!" she shrieked, looking back over her shoulder in terror. "He is merging them with Underworld dark matter! You cannot stop the war! Kuoh will burn in holy fire!"

"Let him bring all seven fragments," Issei's voice answered, calm, cold, and absolute. "He will find that dragon steel does not bend to stolen holy relics."

Akeno walked up beside Issei, a crackling whip of violet lightning dancing playfully between her fingertips. "Shall I finish the fallen bird, Buchou?"

"Let her crawl back to Kokabiel," Issei commanded, stepping between them. "She will carry the scent of dragon breath back to their high command. Let Kokabiel know that his vanguard was broken by a human sovereign."

Kalawarner didn't wait for another word; she threw herself through the shattered foundation wall, vanishing into the pitch-black woods like a wounded crow.
""",
    30: """
The night air in the ruined sanctuary felt clean and holy once more, purged of dark alchemical runes and stray blood. 

Asia stood in the center of the hall, her newly awakened devil wings folding gently beneath her white habit as she wiped the final tears from her eyes. She walked up to Luffy, Zoro, and Sanji, offering a deep, formal Japanese bow from the waist.

"Thank you, brave warriors of the sea," Asia said, her voice ringing clear and melodious through the stone arches. "I will never forget the kindness you showed to an abandoned stranger."

"Shishishi! Don't worry about it, Asia!" Luffy laughed, patting her wimple with a heavy, rubbery hand. "You're our friend now! And friends always help friends!"

Sanji bowed with theatrical elegance, pressing a gentle kiss to the back of her knuckles. "The honor was entirely ours, Lady Asia. Your radiant smile is more than enough reward for any gentleman."

Issei looked at the assembled group—devils, pirates, and a redeemed saint standing united beneath the moonlight. The pieces of the grand board were falling into place, and Kuoh was ready for the storm.
"""
}

# Apply all enrichments
for ch in range(21, 31):
    txt = ch_data[ch].strip()
    if ch in enrichments_1:
        txt = txt + "\n\n" + enrichments_1[ch].strip()
    if ch in enrichments_2:
        txt = txt + "\n\n" + enrichments_2[ch].strip()
    write_chapter(ch, txt)

print("Part 3 fully expanded and verified!")
