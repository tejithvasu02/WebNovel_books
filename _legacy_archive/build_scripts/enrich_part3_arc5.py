# enrich_part3_arc5.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import full_build_part3_arc5

enrichments = {
    181: """
The silence inside the Room of Flowers was heavier than the roar of artillery outside.

Pale white lilies swayed gently across the endless turf, their petals unblemished by dust or blood. Above, the artificial ceiling mirrored a velvet night sky studded with motionless crystal stars, casting an eerie, frozen luminescence over the meadow. Beneath the translucent crystal turf, the ancient roots of the Eve Tree were visible, descending ten thousand meters into the ocean depths to channel sunlight to Fishman Island.

Robin and Rias stepped cautiously behind Luffy and Issei, their eyes scanning the marble pedestal at the center of the chamber.

"The twelve conduits," Robin whispered, her fingers tracing the air with scholarly dread. "They are drawing energy directly from that crystal. That is the divine spark stolen during the ancient war... It feeds the weapon docked in the upper stratosphere."

Along the circular marble perimeter, ancient carvings listed the names of the original twenty kings who founded the World Government. Nineteen names were engraved in golden letters, while the twentieth—Nefertari of Alabasta—had been violently chiseled away and defaced with claw marks.

Luffy looked around the endless garden of white lilies, his brow furrowing as he noticed the unnatural stillness of the air. "There's no wind in here. It feels like being trapped inside a cold box."

Rias stepped beside him, her crimson hair gleaming against the pale flowers. "It is a pocket dimension detached from the natural flow of time. Imu has preserved this meadow for eight centuries by siphoning the lifeforce of the planet below. Every petal in this room was paid for with the tears of nations."

Imu did not turn immediately. The tall, slender silhouette remained poised over the withered butterfly, the black fabric of their mantle absorbing the ambient light like a bottomless well. When the sovereign finally turned, the concentric crimson rings in their irises fixed upon Luffy's straw hat with ancient, chilling recognition.

"Joy Boy..." the thousands of whispered voices hissed from beneath the shadow of the crown. "Eight hundred years of silence, and yet your ridiculous straw hat returns to soil our sanctuary. You died in the sea of tears. Why do you continue to mock the quiet peace of non-existence? Humanity is an unruly insect hive that requires periodic pruning. When mortals forget their place, the garden must be burned to ash."

Issei stepped forward, his boots crushing a path through the withered grass, Ascalon manifesting in his right hand with a bright azure hum. "He didn't come to mock you, Imu. We came to take back what you stole from the world. A ruler who murders their own people from behind a veil of lies is no god. You are merely a parasite clinging to stolen light."

The sovereign's slender fingers tightened into a fist. The artificial twilight overhead flickered erratically as the first tendrils of black void began to spiral from the hem of Imu's robes, hissing against the air like dry ice in boiling water.
""",

    182: """
The nature of the void entity was unlike any supernatural foe the Gremory peerage had ever encountered.

It was not demonic mana, nor was it dark elemental magic. It was the absolute negation of existence—a localized singularity where physical matter, heat, and spiritual energy simply ceased to be. Light bent erratically around Imu's silhouette, creating shifting optical mirages that made the entity appear ten feet away while simultaneously standing directly behind one's shoulder.

Vali Lucifer surged forward, his silver armor leaving a trail of blue light as he attempted to flank the shadowy sovereign. But before his fist could land, the space between them inverted, and Vali was thrown twenty yards across the lawn, his armor smoking with frost.

Zoro lunged forward, drawing all three blades in a synchronized crescent slash coated in heavy Conqueror's Haki. His steel struck the shifting shadow, but instead of cutting flesh, his blades met pure, freezing void that threatened to shatter the tempered steel into frozen needles. Zoro leaped backward, his hands numb with frostbite.

Sanji dashed forward with Sky Walk, attempting to flank the entity with a barrage of fiery kicks, but his boots passed straight through the silhouette as if it were a shadow on a wall. "Damn it! It's like kicking empty space! There's no mass to strike!"

Kiba threw four demonic swords in an inverted formation, attempting to pin the shadow's edges, but the blades dissolved into grey vapor the instant they touched the perimeter of negative mass.

Rias raised both hands, summoning a high-density sphere of Power of Destruction that crackled with crimson anti-matter. "Disintegrate!" She hurled the orb directly into Imu's chest.

There was no explosion. The crimson sphere touched the black void and vanished without a sound, swallowed entirely by the negative mass of Imu's core.

"It is futile, devils," Imu's discordant voices whispered, echoing off the invisible walls. "You command destruction, but destruction is still an act of creation. We are the emptiness that precedes light and dark. Nothing born of mortal will can leave a mark upon that which does not exist."

Akeno stood beside Rias, her six black wings unfolding as she called down a protective perimeter of golden holy thunder to shield the wounded soldiers at the rear doors.

Issei dug his boots into the soil, feeling the ambient temperature plummet toward absolute zero. Inside his chest, Ddraig's ancient soul burned hot, resisting the spiritual drain of the void.

Ddraig's voice rumbled deep within Issei's mind, ancient and furious: *[Partner! The void feeds on mortal despair! The more you fear non-existence, the wider his domain spreads! Stand firm upon your will as a dragon sovereign! We were born from the primordial flame that brought light to the cosmos!]*

"Then we won't fight you with ordinary power," Issei growled, his amber eyes locking onto the center of the shadow. "We will fight you with the unyielding fire of life itself."
""",

    183: """
The collapse of the chamber's spatial geometry accelerated into madness.

The white lilies tore from the soil, floating sideways in midair like drifting snowflakes. Marble columns fractured along impossible angles, their halves suspended in anti-gravity while the floor rippled like liquid ink beneath their boots. Every step felt as if one were walking across the surface of an endless, vertical ocean.

Usopp, who was watching from the edge of the shattered doorway with Chopper, clutched his head in panic. "THE ROOM IS TURNING INSIDE OUT! UP IS DOWN AND THE WALLS ARE DISAPPEARING! MY LEGS ARE FLOATING!"

Chopper grabbed Usopp's suspenders, planting his heavy hoofs into the stone lintel. "Don't look at the floating stars, Usopp! Focus on Luffy and Issei! Their spirits are still burning bright!"

Xenovia drove Durandal into the crystal turf, using the holy blade as an anchor against the gravitational vortex. "Heaven's light does not yield to empty shadows! Stand firm, Asia!"

Asia held her hands high, tears streaming down her cheeks as she poured her soul into the Twilight Healing field. "Lord, protect our friends! Do not let the darkness extinguish their warmth!" A warm, gentle glow radiated from Asia's hands, creating a small island of stable gravity around the wounded soldiers.

Sanji spun on his heels, kicking away three jagged shards of floating stone that were hurtling toward Nami. "Stay behind me, Nami-san! Even if this whole dimension flips upside down, my chivalry will never bend!"

Nami gripped her Sorcery Clima-Tact, her eyes scanning the twisting horizon. "The atmospheric pressure is dropping to zero! It's like being dragged into the vacuum of space!"

Franky planted his heavy metal boots onto a floating slab of marble, firing his Strong Right into an approaching void cluster. "SUUUUPER stubborn shadow! But a real man doesn't let a gloomy phantom push him around!"

Brook leaped lightly across the floating lily petals, his cane-sword humming with soul-frost. "Yo-ho-ho-ho! I may have no eyes or skin, but I can see the warmth of my friends' souls shining like stars in this darkness! We will not disappear!"

Zoro and Sanji launched simultaneous slashes and kicks toward the advancing void tendrils. But their strikes passed straight through the shadowy tendrils as if slicing smoke, the black ribbons reforming instantly to whip toward Luffy's throat.

Luffy stretched his arm forty yards forward, aiming a Gum-Gum Pistol directly at Imu's face. But as his fist flew, the space between them expanded exponentially, stretching his arm into a thin thread while Imu remained infinitely out of reach.

Imu's faceless shadow hovered at the center of the vortex, their red irises burning with pitiless cruelty. "Cease your useless struggles, mortals. Yield your breath to the quiet dark. Let the world return to the stillness of the void."

The walls of fractured space began to contract inward like an iron cage of non-existence, threatening to crush the allied vanguard into nothingness before their eyes.
""",

    184: """
In the center of the collapsing storm, Issei and Vali stood shoulder to shoulder.

The millennium-old rivalry between the Red and White Dragon Emperors burned away in an instant, replaced by the profound, unbreakable unity of two warriors defending reality itself.

Vali Lucifer felt the deep, rhythmic hum of Albion's soul matching Ddraig's cadence step for step.
"For centuries," Vali murmured, his eyes glowing with fierce draconic pride, "our ancestors fought over who was the strongest beast in the cosmos. But strength without form is just meaningless violence. Look at him, Albion... Hyoudou isn't just fighting for himself. He carries the weight of everyone behind him."

*[And that is why he is worthy of being your eternal rival, Vali,]* Albion replied smoothly. *[Let our frequencies merge! Creation and Reduction in absolute harmony!]*

*BOOST!*
*DIVIDE!*
*BOOST!*
*DIVIDE!*

The celestial harmony of the Two Heavenly Dragons began to weave through the very leylines of the Red Line beneath their feet.

Ddraig's voice roared like an erupting volcano: *[Since the dawn of time, dragons have breathed the fire of creation into the cold firmament! Albion! Let our rivalry become the anvil upon which reality is forged!]*

*[Agreed, Ddraig!]* Albion answered, his white wings pulsing like silver supernovas. *[Let the darkness witness the sovereign light of the Heavenly Dragons!]*

The golden and silver barrier did not merely hold; it pulsed outward in concentric rings of shockwaves that restored gravity to the entire upper summit of Mary Geoise. The floating stone pillars slammed back down into their foundations with thunderous crashes, locking the architecture back into mortal reality.

Where Ddraig amplified physical density, life force, and spiritual presence, Albion reduced the spatial distortions, locking the boundary lines of reality in place. Together, their combined dragon aura expanded into a two-hundred-foot spherical barrier of iridescent gold and silver light that pushed back the creeping void.

The white lilies bloomed anew beneath the warm, draconic light, their petals drinking in the life-giving mana.

Vali smirked behind his silver visor, his breath misting in the cold air. "Not bad, Hyoudou. It seems our dragons were always meant to hold the sky together when the world forgot how to stand."

"Save the compliments for later, Vali!" Issei grinned back, his dragon wings flaring with celestial brilliance. "We have a false god to evict!"

Asia and Xenovia stepped forward, their sacred rings pulsing with pure golden mana that reinforced the boundary. "We will not let your shadows touch them!" Xenovia shouted, driving Durandal's tip into the crystal grass.

Koneko stood on light feet beside Jinbe, her amber eyes tracking the ripples of void energy. "The balance is holding, senpai," she murmured. "Keep pushing forward."

Issei's heart beat in steady rhythm with the dragon jewel. "We hold the line here. No more running. No more sacrifices."

Imu's shadowy form hissed in genuine, ancient alarm as the void tendrils burned away where they touched the edge of the dragon barrier. For the first time in eight centuries, the sovereign of the world was forced to take a step backward.
""",

    185: """
The sound began as a faint, rhythmic thumping, deep within the center of the meadow.

*Lub-dub... Lub-dub...*

Then it grew louder, echoing through the stones, through the clouds, and down through the ten-thousand-meter cliff of the Red Line to the ocean below.

*Doom dut-da-da! Doom dut-da-da!*

It was a rhythm that defied solemnity, defied despair, and defied the cold finality of death. It was the wild, dancing heartbeat of freedom itself.

Down in the courtyard, thousands of liberated slaves stopped weeping. They looked up at the sky, their eyes widening as the ancient melody washed over their souls. At the base of the mountain, Whitebeard smiled, his broad chest rising as he tapped his bisento against the deck in time with the beat.

In the Room of Flowers, Luffy's body bounced upright like a coiled spring, his white clothes billowing with celestial joy, his hair swirling like fluffy cumulus clouds. He threw his head back and laughed—a sound so pure, vibrant, and ridiculous that it shattered the gloom of the Room of Flowers like a stone through a stained-glass window.

"AHAHAHAHAHA!"

Luffy skipped across the turf, his boots squeaking comically against the grass. He reached out with both hands, grabbed the edge of Imu's void tendril, and pulled it like a strand of melted mozzarella cheese, snapping it back into Imu's face with a loud twang.

"Look at this, Issei!" Luffy giggled, his eyes bulging out of his head on giant rubber springs before snapping back into place. "Everything is bouncy! Everything is fun! Shishishi!"

Luffy bounded off a floating cloud, his hands grabbing the edge of the sky as if it were a roll of wallpaper, pulling it down to uncover the brilliant blue afternoon sky above. The white clouds coiled around his waist like a giant feather boa.

"Look, Zoro! Look, Sanji!" Luffy laughed, kicking his legs like an excitable toddler. "I can walk on the air! I can squeeze the lightning!"

He grabbed a stray lightning bolt that was arcing from Akeno's storm clouds, bite off the glowing yellow tip like a banana, and swallowed it with a comical gulp before exhaling a puff of yellow smoke that formed a smiling skull.

Chopper's jaw dropped so low it hit his hooves. "HE ATE LIGHTNING?! SINCE WHEN CAN RUBBER EAT LIGHTNING?!"

"Nothing about that idiot has ever made sense," Zoro smirked, though his eye gleamed with fierce, unshakeable pride in his captain.

Sanji blew a slow, quiet ring of smoke, shaking his head with an affectionate chuckle. "That's our Captain. Bringing a circus to the end of the world."

Imu fired twenty void spears toward him, but Luffy simply grabbed the air in front of his face, stretching the fabric of space like a giant rubber blanket. The void spears hit the rubber sheet, bounced off with a loud boing, and flew straight back into the ceiling, blowing holes through the ancient stonework.

Issei stared in absolute, awe-struck delight as Ddraig threw back his head and roared with joyous laughter inside his soul.

The Drums of Liberation had awakened. The Sun God had returned to dance.
""",

    186: """
The joy radiating from Luffy's laughter was infectious, overwhelming, and utterly impossible to resist.

Inside Issei's veins, the blood of the Azure Dragon King began to dance in perfect synchronization with Nika's rhythm. The heavy burden of leadership, the exhaustion of the climb, and the fear of the void melted away into pure, radiant vitality.

*Doom dut-da-da! BOOST!*
*Doom dut-da-da! BOOST!*

The Boosted Gear chimed with the beat of the drums, each multiplier climbing not through desperate struggle, but through the boundless joy of living.

Ddraig's ancient memories flooded Issei's consciousness: eight hundred years ago, the first Azure Dragon and the first Joy Boy had danced under the sun on the shores of the ancient kingdom, sharing a feast of roasted sea beasts and laughing until their sides ached. That promise of freedom had not died. It had simply waited for this generation to take the stage.

White solar flames swirled around Issei's shoulders, twining with the azure scales of his dragon armor to form a magnificent mantle of celestial light. His eyes glowed with pure, amber amusement as he floated into the air beside Luffy, matching the Sun God's ridiculous, bouncy stride.

Rias watched from within the protective barrier, her hands pressed to her heart as tears of overwhelmed pride slipped down her cheeks. "Look at him, Akeno... He isn't fighting out of hatred. He is fighting out of pure, uncontainable love."

"Partner," Ddraig whispered, his ancient voice trembling with deep, reverent emotion. "This is the true form of the Heavenly Dragon. Not a beast of rage and destruction, but the sovereign guardian who dances alongside the sun."

Issei smiled, a tear of pure, liberated joy slipping down his cheek. "Then let's dance, Ddraig. All the way to the dawn."

Luffy bounced off the rubberized turf, turning a triple backflip before landing on both hands, his white legs kicking into the air like spinning windmill blades. "AHAHAHA! Look at that, Issei! Your wings are smoking white! It looks like you're covered in cotton candy!"

"It's not cotton candy, Luffy!" Issei laughed back, though his grin stretched just as wide. "It's the breath of the Azure Dragon!"

Across the room, Rias Gremory wiped tears of awe from her cheeks. The crimson hair around her shoulders seemed to catch the golden glow of Issei's flames. "Akeno... in all the ancient scriptures of the Underworld, there has never been a dragon like him. He isn't fighting for dominion. He is fighting for the simple joy of protecting those he loves."

Akeno smiled gently, her fingers intertwining with Rias's hand. "He is our dragon, Rias. Our wonderful, foolish hero."

"Hey, Luffy!" Issei called out, grinning from ear to ear. "You think this old shadow knows how to dance?!"

"No way!" Luffy laughed, cartwheeling through the air and landing on a floating cloud. "He looks like he hasn't smiled in eight hundred years! Let's teach him how to party!"

Imu's faceless shadow trembled with ancient, choking rage. "Sun God... You dare mock the sovereign order of the world with your vulgar circus?!"

"It's not a circus, grumpy!" Luffy laughed, winding his rubber arm into a giant spiral. "It's freedom!"
""",

    187: """
Issei summoned his ultimate form, his voice ringing with absolute, regal authority.

"TRUE PRIMORDIAL AZURE DRAGON BALANCE BREAKER!"

The transformation bathed Mary Geoise in an ocean of sapphire and gold light.

Four sweeping wings of celestial azure unfolded behind Issei's back, trailing golden embers that purged the remaining black miasma from the Room of Flowers. In his right hand, the legendary dragon sword Ascalon manifested, its steel coated in dense, flowing Advanced Conqueror's Ryuo that burned with the pure fire of creation.

The armor was impervious to negative mass, radiating the living warmth of a newborn sun. Along the gauntlets, ancient draconic runes glowed with pure, concentrated Ryuo that vibrated with the rhythm of Nika's drums.

The Boosted Gear's counter ascended into the heavens:

*BOOST! BOOST! BOOST! BOOST! BOOST! BOOST!*
*EXPLOSION!*

Ascalon's blade hummed with a four-tone resonance that vibrated through the stones of Mary Geoise. The steel was no longer cold metal; it burned with pure, celestial dragon flame that purged the lingering stains of eight centuries of corruption from the soil.

The physical sensation of the True Primordial Azure Dragon Balance Breaker was like plunging into a river of liquid starlight. Every muscle in Issei's body hummed with the resonance of thirty thousand heartbeats. The dragon jewel in his gauntlet did not merely multiply power; it transformed that power into the purest essence of creation.

Issei lunged forward, his four wings leaving trails of golden stardust in the air. With a single, sweeping strike of Ascalon, he carved a five-hundred-foot trench through the center of the terrace, severing thirty void lances in midair and burning away the negative mass like dry straw in a bonfire.

Imu shrieked, the chorus of ancient voices rising into a deafening, dissonant wail: "You are an insect! A mortal child born in the dirt! How dare you lay hands upon the sovereign machinery of the universe?!"

Issei stepped through the screaming void, his boots leaving glowing footprints of blue fire upon the shattered flagstones. "Because this universe doesn't belong to a machine, Imu. It belongs to the living souls who walk upon it. And your machinery is broken!"

"You ruled this world with fear for eight hundred years," Issei said, his voice echoing with the authority of an ancient emperor. "You told humanity they were weak, that they needed chains to survive. But freedom is the natural state of life. And your chains break today."

Where the dragon blade cut, golden embers ignited along the edges of the severed void, preventing the darkness from re-knitting.

Issei spun through the air, driving Ascalon directly through the twelve glass conduits feeding the ceiling array.

*SHATTER!*

The conduits detonated into glowing shards of crystal, severing the power supply to Uranus in the clouds above. The stolen divine essence on the pedestal flared with pure, liberated light, freed from its ancient cage. The artificial twilight of the ceiling collapsed, raining fragments of crystal down into the grass as the true sky broke through.

The Azure Dragon's celestial scales shimmered with ancient starlight, absorbing the residual shockwaves without yielding an inch of ground. Ascalon's edge blazed like a beacon of justice in the dark chamber, its light piercing through eight hundred years of hidden shame.

Issei turned his blade in a fluid, defensive guard, his amber eyes locked onto Imu's retreating form. "The dawn has waited long enough, Imu. Today, the world takes its future back!"
""",

    188: """
Vali Lucifer stepped forward, his silver armor bathed in the radiant glow of Issei and Luffy's combined auras.

"EMPIREO JUGGERNAUT OVERDRIVE!"

Vali's twelve wings of light flared with silver-blue demonic mana as he darted between the falling conduits, his voice echoing in relentless rhythm: *DIVIDE! DIVIDE! DIVIDE!*

The synergy between the three warriors left Imu completely unable to predict their trajectory. Vali's light wings split the air with high-pitched sonic chimes, stripping away Imu's negative mass with surgical precision. Every time the shadowy entity attempted to gather void energy for an attack, Vali drained its density before it could solidify, reducing mountain-sized spears of darkness into harmless puffs of smoke.

Luffy bounded off the ceiling, grabbing a jagged lightning bolt that crackled through the broken skylight and stretching it like a glowing rubber band before whipping it straight into Imu's chest.

*ZAP-BOOM!*

The shadow was flattened into the floorboards like a cartoon pancake before springing back up with steam whistling from its ears.

Luffy bounced off Vali's light wings like a human cannonball, his boots spinning into a blurred wheel of rubber. "Gum-Gum Pinwheel Stamp!" He kicked Imu squarely in the center of the shadowy diadem, sending the sovereign tumbling across the broken lilies.

"Look, Issei! He's a Christmas present! Open him up!" Luffy cheered, laughing so hard his eyes popped out like party favors.

Issei laughed as he dove from the heavens, Ascalon shearing through the shadow bonds. "Let's unwrap him under the real sky, Luffy!"

The tripartite assault was an unstoppable hurricane of mythical combat. Vali's light wings spun like a kaleidoscope of silver and cerulean energy, stripping away Imu's negative mass with surgical precision. Every time the shadowy entity attempted to reform its dark tendrils, Albion's voice rang out like an executioner's bell: *DIVIDE! DIVIDE! DIVIDE!*

Luffy bounced off the ruined walls, his rubberized fists raining down upon Imu like a barrage of giant white boxing gloves, stretching and twisting the sovereign's shadow like warm dough. "Gum-Gum Gatling of Tomorrow!" Luffy bellowed, laughing so hard tears flew from his eyes.

Luffy leaped off a ruined archway, turning his body into a giant rubber corkscrew that slammed directly into Imu's midsection with a loud boing! "Gum-Gum Screw Driver of Freedom!" Luffy yelled, spinning so fast his white clothes became a blur of pure light.

Vali followed with a barrage of silver energy spears, Albion's voice reaching a deafening crescendo: *DIVIDE! DIVIDE! DIVIDE!* The void entity's density dropped below the threshold of existence, its shadowy tendrils dissolving into wisps of harmless grey fog before it could even muster a counter-strike.

Issei followed every blow with precision strikes from Ascalon, the azure dragon flame searing the dark leylines that connected Imu's soul to the Empty Throne. With a final, devastating triple kick, the three warriors sent Imu hurtling through the shattered ceiling out into the blinding sunlight of the open plateau.

The ancient shadow hissing and smoking under the brilliant rays of the true sun, Imu shrieked in absolute fury as eight hundred years of hidden darkness were laid bare before the world.
""",

    189: """
The rooftop of Pangaea Castle was open to the wide, blue heavens.

Down in the courtyards ten thousand feet below, thousands of liberated slaves, allied pirates, and soldiers looked upward in stunned, breathless awe as the clouds above Mary Geoise were torn apart by white light and azure dragon fire. Transponder snails carried the live visual feed across the four seas, projecting the image of a dancing white sun god and a four-winged azure dragon into every town square on the planet.

Luffy was running through the air on cartoonish bicycle legs, laughing with uncontainable joy that filled the entire mountain with light and hope. He bounced off floating clouds, turning stray thunderbolts into jump ropes and deflecting Imu's void attacks with giant, rubberized palms.

Issei wove through the stratosphere beside him, his four azure wings trailing starlight as Ascalon danced through the shadows.

"You hid up here for eight centuries," Issei said, his voice echoing across the summit like rolling thunder. "You made the world bleed so you could sit in an empty garden and pretend to be a god. But a true king doesn't hide from the sun!"

The ancient sovereign stood upon the shattered roof tiles, their black mantle smoking and dissolving under the pure rays of the sun. The shadow could not maintain its shape in the open light. The faceless silhouette flickered, revealing the emaciated, terrified visage of a mortal monarch who had hidden from the world for eight centuries out of pure cowardice.

Imu's shadow writhed violently, their concentric red eyes burning with desperate hatred as they summoned the entire remaining reservoir of the void, forming a black hole over their head.

"I am the world!" Imu screamed, the chorus of dead kings shrieking in unison. "If I fall, the world falls with me! I will swallow the sea, the sky, and every living soul into the black silence!"

Across the four seas, from the taverns of the East Blue to the desert kingdom of Alabasta, people poured into the streets, tears streaming down their faces as they pointed to the sky. The red mist of the World Government had dissolved, replaced by a radiant golden dawn.

Vivi clutched her hands to her chest on the royal palace balcony in Alabasta, laughing through tears. "Luffy-san... you really did it!"

In the Underworld capital of Lilith, citizens cheered alongside devils and fallen angels as the broadcast showed the sovereign dragon and the sun god standing together above the clouds.

"Then we'll catch it!" Luffy laughed, vaulting into the high heavens beside Issei. "You aren't swallowing anything today, ink-face!"

Luffy and Issei ascended side by side into the high stratosphere, their bodies outlined against the golden disk of the sun like the twin heralds of a new age.
""",

    190: """
The final strike of the Void Century began in the upper stratosphere.

Luffy vaulted ten thousand feet into the clouds, expanding his right fist until it eclipsed the sun itself. The fist swelled to the size of an entire mountain island, black ropes of Conqueror's Haki crackling around the knuckles, while white solar flames danced across the rubber skin.

"GUM-GUM BAJRANG GUN!" Luffy bellowed, his voice carrying across the entire circumference of the Red Line.

Beside him, Issei Hyoudou channeled every ounce of power he had ever earned. The Boosted Gear screamed with the twentieth multiplier, drawing on Ddraig's soul, the love of the Gremory peerage, and the ancient pride of the Azure Dragon.

Ascalon merged with the dragon gauntlet, transforming Issei into a roaring, mythological dragon of pure celestial azure light that spanned the heavens.

"DRAGONIC GIGA-IMPACT: SOVEREIGN JUDGMENT!"

The twin strikes descended together like the wrath of the heavens upon Pangaea Castle.

*BOOOOOOOOOOM!*

The fist of the Sun God and the lance of the Dragon Sovereign struck Imu dead center.

The reality-shattering impact obliterated the shadowy void entity in a blinding flash of golden and azure light. The Empty Throne, the Room of Flowers, and the central tower of Pangaea Castle detonated into dust, sending shockwaves that rippled across ten thousand miles of ocean.

On the pedestal below, the crystal sphere shattered gently, releasing the stolen essence of the Creator. Millions of golden fireflies of pure divine light ascended into the clouds, restoring life to the atmosphere and healing the tears in reality.

The negative mass of the void collapsed in upon itself, dissolving into harmless grey mist that the sea breeze carried away into nothingness.

Down below on the plateau, the liberated slaves threw their arms to the sky, weeping tears of unadulterated freedom as the golden fireflies touched their skin, dissolving their slave brands without leaving a single scar.

Edward Newgate, watching from the Moby Dick's forecastle, tipped his head back and laughed until tears rolled down his cheeks: "GURARARARA! ROGER, YOU OLD FOOL! LOOK AT YOUR BOY! HE TOOK DOWN THE WHOLE DAMN WORLD!"

Rias and Akeno rushed up the shattered stairs, throwing themselves onto the terrace beside Issei. Rias wrapped her arms tightly around his neck, burying her face into his shoulder with breathless, joyful tears, while Hancock fell to her knees beside him, weeping with maidenly relief.

Luffy and Issei landed together on the ruined terrace. Luffy's white hair slowly returned to black as he tumbled flat onto his back with an exhausted, toothy grin. Issei retracted his dragon armor, exhaling a long plume of warm steam, looking up at the clear blue sky where the dawn of the new world had finally arrived.

Issei looked at the women who loved him, then looked over at Luffy, who was already snoring softly with a snot bubble floating from his nose, his straw hat resting peacefully on his chest.
"""
}

if __name__ == '__main__':
    for ch in range(181, 191):
        base_text = full_build_part3_arc5.chapters[ch].strip()
        enrich_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + enrich_text
        
        # Check banned words
        for b in BANNED_WORDS:
            pattern = re.escape(b) if ' ' in b else r'\b' + b + r'\b'
            matches = list(re.finditer(pattern, full_text, re.I))
            if matches:
                raise ValueError(f"Ch {ch} contains banned word '{b}'!")
                
        write_chapter(ch, full_text)
    print("Arc 5 Part 3 (Chapters 181-190) written and enriched successfully!")
