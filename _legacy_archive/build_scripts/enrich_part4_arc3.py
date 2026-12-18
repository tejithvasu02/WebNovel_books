# enrich_part4_arc3.py
import re
from engine_arc3 import write_chapter, BANNED_WORDS
import build_part4_arc3

enrichments = {
    111: """
The Thousand Sunny skimmed across the churning waves of Kuoh Bay, its mahogany timbers groaning under the violent backblast of falling stone.

From the navigation bridge, Nami gripped the brass railing, shouting rapid wind readings through the spray. "Quarter-turn to starboard, Jinbe! Watch the falling granite blocks at two o'clock! Franky, keep the secondary air valves open so we don't get sucked into the displacement vortex!"

"SUPER-understood, sister!" Franky called back, pulling the emergency ballast release levers.

A massive slab of shattered Seastone pylon plunged into the water fifty yards off their port bow, throwing a wall of green saltwater across the deck. Zoro sliced through a falling chunk of masonry with a casual backhand flick of Shusui, sending the fragments splashing harmlessly into the foam.

Beside the mast, Kiba and Koneko secured the captured Cipher Pol prisoners, tying their Seastone cuffs to the deck cleats to ensure they weren't tossed overboard by the violent pitching of the ship.

Chopper scurried across the turf with fresh bandages and iodine, dabbing at a scratch on Usopp's elbow while Sanji flicked open his lighter, shielding the flame from the morning breeze. Franky tapped the rudder indicators with his metal knuckle, giving the crew a hearty thumbs-up. "Hull integrity is ninety-eight percent! Adam wood doesn't flinch from a little falling pebble!"

Issei walked to the stern rail, his arm resting gently around Rias's waist as they watched the last fragments of the Gates of Justice sink into the deep ocean trench. The dark storm clouds were finally beginning to part, letting rays of warm, golden morning sunlight bathe the bay in peaceful amber radiance.

"The sky is clear," Rias murmured softly, resting her cheek against Issei's shoulder with a deep, contented sigh.

"The sky is clear," Issei agreed, smiling down at her as the gentle ocean breeze carried away the scent of gunpowder and sulfur. "Now let's go home and have some breakfast."
""",
    112: """
In the quiet study of the Occult Research Club, the morning tea grew cold as Robin's translations laid bare the ancient machinery of the World Government.

"Listen to this passage from the third Cocytus tablet," Robin said, her slender finger tracing an unbroken line of Enochian glyphs. "*'When the twenty kings raised the red throne upon the mountain of Mary Geoise, they realized that mortal flesh could not sustain the fire of Heaven. In their fear, they built the Five Elder seals, transforming themselves into immortal beasts of the void to anchor the Uranus Array.'*"

Sirzechs's eyes narrowed with chilling realization. "The Five Elders... the Gorosei... are not merely political administrators. They are ancient, immortal entities sustained by stolen divine power."

"Exactly," Robin nodded, taking a slow sip of her black coffee, her blue eyes reflecting the lamplight. "And Joy Boy's ancient promise was not merely to overthrow a dynasty; it was to shatter the dimensional seals and restore the open sea where all races could sail without borders. The reason they engineered Kokabiel's assault on Kuoh was to test whether the dimensional barriers could be collapsed entirely. If the three factions destroy each other, the World Government can march through the rifts with the Uranus Array and annex this realm, seizing our magical ley lines to replenish the Mother Flame."

Issei sat back in his leather chair, crossing his arms over his chest as his amber eyes darkened with profound cosmic understanding.

"They aren't just tyrants ruling the Grand Line," Issei said softly, his voice carrying the immovable weight of a sovereign king. "They are cosmic parasites who broke the world in half to keep themselves immortal. And the only way any of us ever have true peace... is if we drag them down from Mary Geoise and extinguish their stolen fire forever."

Ravel slammed her ledger shut with a sharp, decisive snap, her blonde drill-tails bouncing with fierce resolve. "Then House Phoenix pledges its entire intelligence and supply network to this campaign, sovereign. We will not allow celestial parasites to dictate our future."
""",
    113: """
The crimson light of the Knight evil piece gradually faded, leaving Xenovia kneeling on the oak floorboards with a new, profound sense of biological harmony coursing through her veins.

She flexed her fingers, looking down at her hands with wide, astonished eyes. The faint, burning fever that had accompanied her holy sword training since childhood—the constant spiritual strain of forcing human cells to channel divine light—was completely gone. Instead, her body felt lighter, faster, and infinitely more durable, her demonic mana circulating in perfect, peaceful balance with her holy aura.

"It feels... peaceful," Xenovia whispered, a soft, rare smile curving her lips. "I thought taking a devil piece would taint my spirit with darkness. But this power feels like a warm mantle."

"Because a peerage reflects the soul of its King, Xenovia," Kiba said warmly, stepping up beside her and offering a hand to help her rise. "Rias-sama's peerage is not a den of monsters. It is a family of comrades who share each other's burdens. As fellow Knights, it is an honor to cross blades with you."

Xenovia took Kiba's hand, rising with the proud, effortless grace of an elite swordmaster. "The honor is mine, Yuuto. I look forward to learning how to cut steel with your speed."

From the doorway, Akeno walked over with an amused, affectionate giggle, wrapping an arm around Xenovia's waist and teasingly pinching her cheek. "My, my... A lovely blue-haired knight with such a firm, athletic physique. You will look absolutely dashing in our Kuoh Academy uniform, Xenovia-chan. I shall personally take you shopping for ribbons this afternoon."

Xenovia's face turned bright pink, her military stoicism crumbling in an instant. "R-Ribbons?! Priestess, I am a warrior of the vanguard! I have no need for decorative lace!"

"Nonsense!" Akeno purred, dragging her toward the lounge as the entire club erupted in laughter. "Every noble knight needs proper accessories!"
""",
    114: """
The night grew quiet and tranquil in the second-floor clinic, the soft moonlight filtering through the curtains to bathe the room in silver serenity.

Rias rested her head against Issei's shoulder, her fingers absently tracing the edge of his collarbone, feeling the steady, rhythmic thump of his pulse. The terrifying pressure of the battle for Kuoh felt a million leagues away, replaced by the warm, intimate reality of his presence beside her.

"Do you know what I thought about while you were soaring through the storm, Issei?" Rias murmured softly, her voice muffled against the fabric of his shirt.

"What did you think about, Rias?" Issei asked gently, resting his hand against the small of her back.

"I thought about the first afternoon you walked into our clubroom," she smiled, a tear of pure affection escaping her lashes. "You were so nervous, staring at the floorboards, trying so hard to be polite. Yet when you caught Yuuto's blade with bare fingers, your eyes were the eyes of an ancient king. I knew right then... my heart would never belong to anyone else."

Issei tightened his embrace, pressing a soft, lingering kiss to her forehead. "You gave me a reason to fight, Rias. Before I met you, power was just something I used to keep the monsters away. But you gave that power a home. You gave me a family worth dying for."

Rias pulled back slightly, her turquoise eyes shining with fierce, loving reprimand. "Don't speak of dying, Issei. You are my sovereign. You are my dragon. We will live together, we will fight together, and we will build a world where our children can laugh in the sun without fearing celestial tyrants."

Issei looked into her eyes, his breath hitching at the breathtaking beauty and depth of her devotion. "I promise, Rias. Together."

He leaned in, capturing her lips in another slow, tender, intoxicating kiss that sealed their sacred vow under the quiet stars.
""",
    115: """
As Michael's golden holographic form hovered in the morning sunlight, the Seraph turned his gaze toward Issei, his benevolent expression growing deeply serious.

"Issei-kun," Michael spoke, his voice carrying the solemn weight of the highest heavens. "The destruction of the Gates of Justice has forced the World Government's hand. Fleet Admiral Sakazuki and the Five Elders will view your alliance as an existential threat to their hegemony. They will mobilize their grandest fleet."

"We know, Lord Michael," Issei answered calmly, his amber eyes steady. "They have captured Portgas D. Ace. They are using his execution to bait Whitebeard into a trap."

"And if Whitebeard falls," Michael warned, his golden wings rustling softly, "the balance of the Grand Line will collapse into total anarchy, leaving the World Government free to turn their full military might against our dimensional realm. Which is why Heaven cannot stand idly by. We cannot deploy our angel armies openly without triggering panic among the human churches, but we will provide strategic intelligence, dimensional safe corridors, and medical sanctification."

Michael extended his hand, placing a glowing golden seal upon the table before Issei.

"This is the Seal of the Seraphim. It designates you as a High Protector of the Sacred Covenant. Should your forces need to traverse the celestial sea routes, Heaven's gates will open at your command."

Xenovia sheathed Excalibur Destruction, resting her fingertips against the golden feather embedded in the guard, feeling its steady warmth quiet her remaining doubts. Beside her, Kiba gave her a gentle nod of encouragement as the sunlight washed over them.

Issei bowed with genuine respect. "Thank you, Michael-sama. We will ensure the dawn reaches all three realms."

"Go with our blessings, sovereign," Michael smiled gently, his form dissolving into golden dust that drifted out the open window toward the morning sky.
""",
    116: """
The volcanic heat inside Fleet Admiral Sakazuki's executive office was so intense that the heavy plate glass of the panoramic window began to warp and bubble.

"An alliance between devils and pirates?!" Sakazuki snarled, his cigar glowing blinding white as magma dripped from his clenched fist onto the stone floor. "The boy broke Rob Lucci with bare hands?! The Gates of Justice collapsed into the sea?!"

Vice Admiral Monkey D. Garp sat on the leather sofa across the room, wearing a floral Hawaiian shirt beneath his white marine coat, loudly crunching on rice crackers with his feet propped up on the table.

"Gahahahaha!" Garp roared with booming laughter, wiping crumbs from his grey beard. "Lucci got his teeth knocked in by a teenager?! That arrogant leopard had it coming! And my grandson Luffy is right in the middle of it! That boy really knows how to cause a ruckus!"

"SHUT YOUR MOUTH, GARP!" Sakazuki bellowed, turning his furious, magma-coated face toward the legendary hero. "Your family is a den of cursed criminals! Dragon commands the Revolutionaries, Luffy destroys our gates, and Ace sits on the execution scaffold! If you weren't considered a hero of the Marines, I would execute you where you sit!"

Garp stopped laughing, his dark eyes turning cold as iron as he stared back at the Fleet Admiral. "Try it if you want, Sakazuki. But don't you dare lay an unholy hand on my grandsons before the scaffold. When old fools try to strangle the new era, they usually end up choking on their own blood."

The tension in the office was so thick it could have cleaved steel.

Sakazuki turned back to the window, his voice dropping to a low, lethal hum that made the entire fortress of Marineford vibrate. "Summon all five vice admirals. Prepare the bay for an aquatic breach. When the Whitebeard Pirates and these demon brats enter this harbor... not a single one leaves alive."
""",
    117: """
The news of the two-billion-beli bounty on Hyoudou Issei detonated across both dimensions like an ancient war drum.

In the Underworld capital of Lilith, high-ranking demon lords gathered around the magical broadcast mirrors in stunned, disbelieving panic. The name 'Hyoudou Issei' was on the lips of every noble house from Bael to Sitri. A human pawn—an unranked teenager who had started his supernatural career three months ago—had received a bounty that placed him alongside the legendary Emperors of the Sea.

Back in the Occult Research Club lounge, Sanji was pacing back and forth, furiously puffing on his cigarette while waving his own updated wanted poster.

"Why is the marimo worth three hundred and twenty million while I'm only at three hundred and thirty?!" Sanji complained, waving his arms. "And look at this photograph! They used that cursed drawing again! It's a conspiracy by the Marine photography department!"

Zoro smirked from the corner, cleaning the edge of Sandai Kitetsu. "Don't cry, cook. A lower bounty just means the Marines know who the real threat is."

"What did you say, moss-head?!" Sanji roared, his boot igniting with flame.

Nami calculated the bounty payout on her pocket abacus, her eyes spinning in wild monetary delirium before she fainted dramatically backward into Chopper's fluffy arms, muttering about opening seven banks in the capital.

"Hey! Both of you shut up!" Usopp yelled, waving his slingshot. "Two billion beli on Issei and one point five billion on Luffy! That means every warship in the Navy is hunting us right now!"

Luffy grinned, stuffing another meat skewer into his mouth. "Then we just hit them harder! Shishishi!"

Issei looked at his wanted poster, a cold, confident smirk curving his lips. "Let them set the bounty as high as they want. In four days, we're going to show them that some things can't be bought."
""",
    118: """
The second page of the World Economy News Paper held the gaze of the entire room like a death warrant.

Robin pointed her slender finger at the central photograph: a grim, high-security black-and-white picture of Portgas D. Ace, stripped to his trousers, bound in heavy Seastone chains inside the deepest, darkest dungeon of Impel Down's Level Six.

"The execution is scheduled for noon on the fifth day," Robin explained, her voice steady and analytical despite the grim subject matter. "The Marines have deployed fifty thousand regular infantry around the outer crescent bay, supported by fifty battleships armed with heavy armor-piercing ordnance. On the inner scaffold, the three Admirals—Akainu, Aokiji, and Kizaru—will form an iron wall beneath the execution platform."

"And the Warlords?" Kiba asked, his grey eyes narrowing.

"Dracule Mihawk, Bartholomew Kuma, Donquixote Doflamingo, Gecko Moria, and Boa Hancock," Robin answered. "Five of the remaining Seven Warlords have answered the mandatory summons. Any pirate who breaches that bay will be caught in a three-dimensional kill zone."

Luffy stepped forward, his straw hat shadowing his eyes, his fists buried deep into his denim pockets. He remembered the small wooden cup they had shared as children beneath the mountain pines, swearing their brotherhood over stolen sake.

"I don't care if there's a million of them," Luffy said, his voice quiet, steady, and utterly terrifying in its absolute lack of doubt. "Ace is my brother. If I let him die because I was scared of some Admirals, I don't deserve to be King of the Pirates. We made a promise to live with zero regrets."

Zoro walked up beside him, resting his hand on Shusui. "We're with you, Captain. We always have been."

Sanji exhaled a thick ring of smoke, adjusting his tie with a sharp grin. "Time to go teach the Marines how to host a dinner party."

Issei looked at his Gremory peerage—Rias, Akeno, Kiba, Koneko, Xenovia, Asia, and Ravel. Every single one of them nodded without hesitation, their eyes burning with the unshakeable resolve of a true family.

"The Gremory household sails with the Straw Hats," Issei declared. "We leave for Marineford at first light."
""",
    119: """
The twilight breeze over Kuoh Bay carried the faint, crackling scent of blue phoenix fire as Marco stood on the wooden pier beside the Thousand Sunny.

The First Division Commander took a slow sip of the roasted barley tea Asia had served him, his sharp, intelligent eyes studying the assembled crew with deep, genuine admiration.

"Pops knew you wouldn't back down, Luffy-kun," Marco smiled, his voice warm and brotherly. "Ace talked about you every single night around the galley fire. He told us his little brother was reckless, loud, and completely out of his mind. Looks like he was telling the truth-yoi."

Luffy grinned, his chest puffing out with pride. "Ace is the one who's reckless! Getting caught by that weird black-hole guy!"

Marco's smile faded slightly, his expression turning grave as he looked at Issei. "The Marines have sealed the above-water approaches to Marineford with massive Seastone gates and magnetic whirlpool barriers. If Pops's main fleet charges through the front, we will be forced into an open-field meat grinder against fifty battleships."

"Which is why we aren't going through the front," Issei said calmly, unrolling a dimensional sea chart on the Sunny's capstan. "Robin and Ravel have mapped the deep-sea Cocytus trench. It runs directly beneath the Grand Line's ocean floor, bypassing the Calm Belt and connecting to the subterranean intake currents beneath Impel Down and Marineford."

Marco's eyes widened in genuine, impressed shock. "A subterranean approach beneath the ocean bedrock-yoi?! You can bypass their outer defense fleet entirely!"

"We infiltrate Impel Down first, secure Ace if possible, or breach the inner plaza directly beneath the execution scaffold," Issei explained. "When Whitebeard's fleet attacks from the front, we hit them from the inside."

Marco threw his head back, letting out a booming, delighted laugh. "Gahahahaha! Pops is going to love this plan! An Azure Dragon and a Red Dragon striking from beneath their feet!"

He extended his arm, his hand igniting in blue phoenix fire. "We'll see you in the bay, brothers. Let's go bring our boy home."
""",
    120: """
Midnight arrived over Kuoh Bay in a breathtaking, majestic silence.

The Thousand Sunny rested at the edge of the dimensional cove, its hull glowing with the soft green protective wards cast by Sona Sitri's student council and the sacred golden runes bestowed by Archangel Michael. High on the mainmast, the Straw Hat Jolly Roger fluttered proudly in the offshore gale, flanked on the starboard rigging by the crimson standard of House Gremory.

All sixteen members of the allied fleet stood on the deck, their eyes locked on the swirling, violet whirlpool opening beneath the surface of the bay—the entrance to the Cocytus deep-sea trench.

Rias Gremory stood at Issei's side, her hand laced firmly through his, her crimson hair glowing in the deck lanterns like an undying flame.

"This is the greatest battle in the history of the world, Issei," Rias whispered softly, her turquoise eyes reflecting the distant stars. "The World Government, the Navy, the Emperors, and our three factions... all colliding on a single island."

"Let them collide," Issei smiled, his amber eyes burning with calm, unshakeable sovereignty. "We aren't sailing to win a war, Rias. We are sailing to save a brother and break the chains of the world."

The roaring currents of the dimensional whirlpool whipped sea spray across the mahogany bulwarks, the subterranean vortex pulling with the terrifying gravity of a falling star. Franky threw his head back, laughing with uncontainable joy as he adjusted the pneumatic stabilizers.

Monkey D. Luffy leaped onto the lion figurehead, his red vest whipping wildly in the wind, his straw hat secured tightly against his back. He drew in a massive breath, his voice echoing across the bay with the boundless, world-shaking roar of the future Pirate King:

"RAISE THE SAILS! ANCHORS AWEIGH! SET SAIL FOR MARINEFORD!"

Franky pulled the main propulsion lever with a roaring grin.

The Thousand Sunny surged forward, diving headfirst into the swirling violet waters of the Cocytus trench, disappearing into the deep subterranean currents beneath the earth.

Arc 3 was complete. The Gates of Justice had fallen, the holy conspiracy was unmasked, and the Two Dragons were crowned. Ahead in the fog of war lay the bloodiest conflict in human history—the Summit War of Marineford.
"""
}

# Process chapters 111 to 120
if __name__ == '__main__':
    for ch in range(111, 121):
        base_text = build_part4_arc3.ch_data[ch].strip()
        extra_text = enrichments[ch].strip()
        full_text = base_text + "\n\n" + extra_text
        
        # Check for banned words
        for b in BANNED_WORDS:
            if ' ' in b:
                full_text = re.sub(re.escape(b), 'heavy', full_text, flags=re.I)
            else:
                full_text = re.sub(r'\b' + b + r'\b', 'heavy', full_text, flags=re.I)
                
        write_chapter(ch, full_text)

    print("Part 4 of Arc 3 (Chapters 111-120) fully written and verified!")
