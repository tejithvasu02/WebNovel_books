# build_phenex_ch11_15.py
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

chapters[11] = ("A Formal Petition to Lilith", """# Chapter 11: A Formal Petition to Lilith

The morning sun broke through the sulfur-tinted clouds over the southern peaks, casting long, amber shadows across the high terrace of the Phenex estate.

In the rookery tower, the clan's courier ravens roosted along rows of iron perches. These were not ordinary mortal scavengers; bred from Underworld stock, their feathers possessed a dull, oily sheen that turned aside light rain, and their brass-shod talons could crack walnuts with casual ease. At the central dispatch perch, Master Corvus, the grizzled old aviary tender, held a heavy black bird by its leather jesses, waiting with quiet patience.

Riser stood beside the stone drafting desk, reading through the finished vellum scroll that lay unrolled before him. Ravel had spent the previous evening drafting the formal language, dipping her fine steel nib into lampblack ink that had been mixed with pulverized volcanic ash to ensure the writing would resist moisture during high-altitude flight.

"Read the operational clauses once more, Ravel," Riser said, adjusting the silver buckles of his dark velvet doublet. "I want to be certain there is not a single loophole the conservative faction can twist into an insult against the Four Great Satans."

Ravel stood on a low wooden footstool beside the table, her blonde drills bouncing lightly as she cleared her throat. She held up her personal copy of the ledger, her blue eyes sharp behind her brass-rimmed reading glasses.

"Clause One," Ravel recited with practiced clarity, "House Phenex formally acknowledges the receipt of the engagement summons delivered by the Gremory courier under the seal of Lord Zeoticus Gremory. We extend our formal respect to the ancestral lineage of the Crimson Duke and express our profound admiration for the ancient bloodline of the Great King Gremory."

"Polite flattery," Riser remarked with faint amusement. "Softens the jaw before the blow lands. Continue."

"Clause Two," she continued, turning the parchment. "Regarding the proposed fourteen-day Rating Game in the formal capital arena: House Phenex formally declines the accelerated timetable. We submit that Lady Rias Gremory has only recently assumed jurisdiction over her mortal territory in Kuoh Town, and her newly reincarnated retainers have not yet achieved tactical synchronization under the Evil Piece framework. To compel an unseasoned peerage into formal combat on two weeks' notice would reduce a noble contest of the Seventy-Two Pillars to a hollow spectacle of brute force, unworthy of our shared heritage."

Riser nodded in satisfaction. "It paints us as noble guardians of Underworld honor while pointing out that her retainers are raw recruits who barely know how to buckle their own greaves. Go on to the terms."

"Clause Three," Ravel said, her voice dropping into a firmer, deliberate cadence. "In the interest of true martial excellence and fair contest, House Phenex unilaterally grants Lady Rias Gremory a full sixty-day grace period to drill her peerage, fortify her defensive strategies, and prepare for a contest that will honor both houses before the public eye. During this interval, Lord Riser Phenex will temporarily establish residence in Kuoh Town as an accredited noble observer, attending Kuoh Academy alongside the Gremory and Sitri peerages to foster diplomatic harmony and mutual understanding between our houses."

Ravel lowered the scroll, looking over her spectacles at Riser with an appreciative tilt of her brow. "When Lord Zeoticus reads that, he will choke on his morning tea. If he rejects a sixty-day extension granted in the name of noble chivalry, he publicly admits that his daughter cannot defeat you even with an overwhelming temporal handicap. And if he accepts, he gives you legal authority to walk the same hallways as Rias every single day."

"Diplomacy is merely war conducted with vellum and wax instead of steel," Riser said calmly. "Bring the sealing wax."

Master Corvus stepped forward, presenting a bronze brazier filled with glowing charcoal. In a small copper ladle rested a thick disc of scarlet and amber sealing wax. Ravel poured the molten wax onto the folded seam of the vellum document.

Riser stepped up to the table. He did not use a simple brass stamp. He raised his right thumb, focusing a tiny, controlled bead of the Ancestral Phenex Flame into the pad of his flesh. He pressed his thumb directly into the hot wax. The flame scorched his clan crest into the center of the seal, leaving behind an iridescent gold-crimson imprint that hummed with his personal demonic mana signature.

"Roll it into the cylinder," Riser commanded.

Ravel slid the rolled scroll into a slender cylinder of dark, lacquered iron, twisting the brass cap until it locked with a crisp click. She handed the cylinder to Master Corvus, who secured the iron tube to the courier raven's leather harness with double-knotted wire.

"To the Council Hall in Lilith," Corvus told the bird, his gravelly voice carrying ancestral authority. "Deliver into the direct hands of the Gremory seneschal. Yield to no interceptor."

The old handler lifted his arm. The black raven gave a single, resonant croak, spread its broad wings, and launched into the morning air. It circled the high tower once, catching the southern thermal winds rising from the caldera, before darting north toward the distant capital at blistering speed.

Ravel watched the bird shrink into a dark speck against the sky, letting out a measured breath as she folded her hands over her waist. "The bird will reach the Gremory estate before midday. How soon do we depart for the transport gate?"

"Our luggage was loaded onto the heavy wagons an hour ago," Yubelluna's voice came from the rookery doorway.

The Queen stepped into the sunlight, dressed in a practical travel gown of dark indigo wool trimmed in silver fox fur. Her violet hair was gathered in a neat braid down her back, and at her hip hung a slender silver case containing her spellcasting foci.

"Karlamine and Siris have already formed the vanguard guard," Yubelluna reported, inclining her head to Riser. "Mihae has packed the medical trunks with enough restorative draughts to treat forty devils. The remaining retainers are assembled in the lower courtyard, awaiting your inspection."

"Then let us not keep them waiting," Riser said, taking his travel cloak from the chair and fastening the bronze phoenix clasp across his throat. "Our work in the ancestral manor is done for now. It is time to see what Kuoh Town looks like in the light of day."

They walked down the spiraling stone staircase of the rookery, their cloaks sweeping over the flagstones, ready to answer the summons of destiny.""")

chapters[12] = ("The Gremory Council's Stunned Silence", """# Chapter 12: The Gremory Council's Stunned Silence

The High Council Chamber of the Gremory ancestral palace in Lilith was normally an sanctuary of aristocratic calm, insulated from the noise of the lower city by three-foot-thick walls of polished porphyry stone.

This morning, that sacred calm was shattered by the sharp clatter of Lord Zeoticus Gremory's crystal monocle striking the surface of a polished mahogany table.

Zeoticus sat at the head of the long council board, his silver-threaded crimson hair slightly disheveled. His hands, usually steady and composed, trembled with sheer disbelief as he reread the vellum scroll bearing the blazing amber-gold thumbprint of House Phenex.

"Sixty days?" the patriarch muttered, his voice catching in his throat. "He granted us sixty days? And he had the audacity to call it noble charity?"

Around the table sat eight elderly clan councilors dressed in crimson robes embroidered with the Gremory crest. These were the conservative pillars of the clan—venerable devils who had survived the Great War and measured every political action by centuries of strict protocol. 

"This is an outright insult!" Elder Morax barked, slamming his carved ebony cane against the Persian rug. The old devil's white beard bristled with fury. "Riser Phenex mocks our bloodline! He treats the heiress of House Gremory like a struggling academy student granted extra tutoring time! He implies that our daughter's peerage is so laughably incompetent that defeating them on schedule would bring shame upon his house!"

"He doesn't merely imply it, Morax," another councilor chimed in, adjusting his spectacles with agitated fingers. "He stated it explicitly in Clause Two! Look at the wording: *'to compel an unseasoned peerage into formal combat would reduce a noble contest to a hollow spectacle of brute force.'* The young peacock is lecturing us on martial etiquette!"

"We must reject it immediately," Morax declared, looking around the table for agreement. "We demand the Rating Game proceed in fourteen days as originally scheduled. If Rias loses, the marriage proceeds. If she wins, the contract is severed. We cannot allow a third son of Phenex to dictate terms to the Great House of Gremory!"

"And what reason will you give the High Council for your refusal, Elder Morax?"

The voice was cool, smooth, and laced with quiet aristocratic authority.

The double doors of the chamber swung open, and Lady Venelana Gremory stepped across the threshold. The matriarch of the house was stunningly preserved, her long chestnut hair falling over the shoulders of a dark burgundy velvet gown that accentuated her elegant poise. Her amber eyes swept across the agitated councilors, carrying the cold weight of a woman who hailed from the ancient lineage of Bael.

Zeoticus cleared his throat, sitting up straighter in his high-backed chair. "Venelana, my dear, we were just discussing the diplomatic dispatch from the Phenex estate. It is... highly irregular."

"Irregular? It is brilliant," Venelana said, walking with graceful, measured steps to her husband's side. She rested one pale hand upon the back of his chair, glancing down at the vellum scroll. "Riser Phenex has outplayed every single elder in this room with a single stroke of his quill."

Morax scowled, his grip on his cane tightening. "Lady Venelana, with all due respect to your judgment, the boy is insulting our daughter!"

"The boy has backed you into an inescapable corner using your own pride as the rope," Venelana countered, her voice cutting through the room like a silver scalpel. "Tell me, Morax: if we formally reject this petition, what story circulates through Lilith tomorrow morning? The story will be that the Great House of Gremory was so terrified of Riser Phenex that we refused a two-month delay, desperate to force an unready girl into an arena before she could properly train her retainers."

The councilors fell silent, exchanging uneasy glances.

"And what happens if we accept?" Zeoticus asked quietly, rubbing his brow.

"If we accept," Venelana continued, "the Underworld praises House Phenex for their magnanimity and patience. Riser appears as a chivalrous, patient nobleman who refuses to bully his reluctant bride. Meanwhile, our daughter receives sixty days of valuable preparation time—time she desperately needs, considering her current Rook is a traumatized kitten and her primary Pawn is an undisciplined human boy who acquired his Sacred Gear less than two weeks ago."

She tapped the parchment with a manicured fingernail, pointing directly to the final clause.

"Furthermore, look at where he is spending those sixty days. He is not lounging in the brothels of Lilith or hosting lavish banquets in the southern valleys. He is transferring to Kuoh Academy as a visiting noble student. He will be walking the same courtyards, breathing the same air, and observing her every strength and weakness from twenty paces away."

Zeoticus leaned back, exhaling a long, weary breath. "He will be in Kuoh... in the mortal world. Alongside Sona Sitri and Rias."

"Precisely," Venelana said, a faint, intrigued smile curving her lips. "For years, Rias has complained that Riser was a loud, arrogant playboy with nothing between his ears but vanity and hair pomade. Yet this document displays the cold, patient cunning of an experienced general. I find myself wondering if our daughter truly understands the man she has been running away from."

"Then we have no grounds for appeal," Zeoticus conceded, picking up his seal stamp and looking at his councilors. "If we reject the delay, we look weak. If we contest his transfer, we infringe upon the Lucifer's jurisdiction over mortal student exchanges."

"Accept the terms, husband," Venelana advised softly. "Stamp the receipt with our clan seal, forward the visa application to the Lucifer Palace, and send a courier to Kuoh immediately. Warn Rias that her fiancé is no longer the fool she remember. If she does not take these sixty days seriously, she will lose more than a Rating Game—she will lose her pride."

Zeoticus nodded slowly. He dipped his heavy brass seal into dark crimson ink and pressed it firmly onto the bottom of the vellum.

"The petition is granted," the patriarch declared. "May the devils help my little girl."

Across the table, the conservative elders remained seated in grim, stunned silence, realizing that the game had already begun—and House Phenex held the initiative.""")

chapters[13] = ("Sirzechs Lucifer's Approval", """# Chapter 13: Sirzechs Lucifer's Approval

In the private solar of the Lucifer Palace, high above the administrative spires of Lilith, the air was warm and smelled of aged parchment and spiced cherry tobacco.

Sirzechs Lucifer stood beside the tall panoramic windows, looking out over the capital city. His crimson hair caught the soft glow of the Underworld's artificial sun, framing a handsome, youthful face that hid the crushing responsibilities of supreme ruler behind an easygoing, gentle demeanor. He wore a simple dark red tunic without formal Satanic regalia, holding a crystal tumbler of iced nectar in one hand.

Below in the capital plazas, carriages bearing the crests of the Great Houses moved between administrative ministry halls. The Underworld appeared peaceful on the surface, but Sirzechs knew the fragile truth. Since the Great War ended and the Biblical God fell, the devils had survived through delicate balance and reform. Yet conservative elders clung stubbornly to ancient bloodline pride, while extremists like the Old Satan remnants whispered in the dark.

Behind him, standing at perfect military attention, was Grayfia Lucifuge. Her silver hair was plaited into two immaculate braids that draped over the bib of her starched white maid's apron. In her gloved hands, she held the official diplomatic dossier forwarded by the Gremory High Council less than twenty minutes prior.

"Read it to me, Grayfia," Sirzechs said without turning around, his tone light and curious. "My father sent three frantic telepathic pings within the last hour, sounding as though an army of rogue devils had breached the estate gates."

"Lord Zeoticus is agitated because he has been thoroughly outmaneuvered, Sirzechs," Grayfia replied, her cool, melodic voice devoid of bias. "Lord Riser Phenex has formally declined the two-week Rating Game schedule."

Sirzechs turned around, his brow arching with genuine surprise. "Declined? Riser? That doesn't sound like him. The boy has been hounding the council for months to finalize the wedding ceremony. What reason did he give?"

"He declared that defeating an unseasoned peerage on two weeks' notice would bring dishonor upon the Seventy-Two Pillars," Grayfia stated, consulting the vellum text. "He has unilaterally granted Lady Rias a sixty-day preparation window. In addition, he has formally requested an educational visa to transfer to Kuoh Academy as an official noble guest."

Sirzechs blinked once, twice, and then a wide, delighted grin spread across his face. 

A moment later, a rich, resonant laugh burst from his chest, echoing through the high vaulted ceiling of the solar. He set his glass down on a side table and leaned against the window frame, his shoulders shaking with uninhibited amusement.

"A sixty-day delay!" Sirzechs chuckled, shaking his head. "And a student transfer to Kuoh! Oh, that is brilliant. Absolutely brilliant. Father must have turned purple when he opened that scroll."

"Lady Venelana advised acceptance," Grayfia noted, a tiny, almost imperceptible twitch of amusement touching the corner of her own lips. "She recognized that rejecting the terms would make House Gremory appear cowardly in the eyes of the public. The Gremory council ratified the petition unanimously, though with profound reluctance."

Sirzechs stopped laughing, his amber eyes settling into a sharp, analytical focus that befit the Crimson Satan. He walked over to his heavy mahogany desk and took the dossier from Grayfia's hands, scanning Riser's bold, flame-scorched signature at the bottom.

"You met with him yesterday, Grayfia," Sirzechs said quietly. "Tell me your impression. Not the rumors circulating in the noble salons, but your own assessment."

Grayfia stood straight, her silver eyes steady. "The rumors are obsolete, my lord. The Riser Phenex who met me in the solar was composed, perceptive, and remarkably disciplined. He did not boast, nor did he make crude remarks about your sister. He spoke of the Rating Game not as a forced conquest, but as a public audit of strength. He understands the political optics of our current era far better than most council elders."

"And his power?"

"His demonic aura has undergone a profound shift," Grayfia said, her tone growing serious. "It is no longer the turbulent, undisciplined pyromancy typical of young Phenex nobles. His flame felt dense and compressed. When he stood near me, his presence carried the quiet weight of someone who has mastered internal circulation. He is hiding his true depth."

Sirzechs leaned his knuckles against the desk, tapping the vellum thoughtfully.

"Ajuka created the Rating Game system so our young nobility would settle their rivalries with strategy and earned merit rather than bloody feuds," Sirzechs said, staring out toward the mountain ridges. "Yet over the centuries, it has become a playground for spoiled heirs who rely on bloodline gifts. My little sister thinks she can run away from her heritage by hiding in a mortal high school. She surrounds herself with reincarnated devils who revere her like a goddess, but she shields them from the harsh realities of the supernatural world. She believes her pride as a Gremory will carry her through any storm."

He looked up at Grayfia. "Riser is offering her a lesson she desperately needs. He isn't coming to Kuoh to drag her back by her hair like a petty tyrant. He is coming to challenge her on her own ground, under the same sky, in front of her own retainers. If she cannot overcome him with a sixty-day handicap, she has no business leading a Great House in the coming era."

"Will you attend the contest in person, Sirzechs?" Grayfia asked softly.

"Of course," Sirzechs smiled, his eyes gleaming with anticipation. "I wouldn't miss it for the world. But until then, let the young players take their positions."

He took up the grand seal of the Lucifer—a heavy stamp of pure dark gold bearing the sigil of the Morning Star—and pressed it firmly into the center of the visa scroll.

"Grant Riser Phenex full diplomatic immunity as an accredited high-noble student in Kuoh Town," Sirzechs commanded. "Inform Sona Sitri that she is to receive him with the formal protocol due the third son of a Great House. And send a quiet message to Rias."

"What message, my lord?"

Sirzechs smiled warmly. "Tell her that her fiancé has arrived on the board. And tell her to make sure her King is ready to play.""")

chapters[14] = ("The Sister's Tactical Seal", """# Chapter 14: The Sister's Tactical Seal

Back at the Phenex Manor in the southern valleys, the solar terrace had been transformed into an operational command post.

Drafting tables had been dragged into the center of the flagstones, weighed down by dozens of topographical maps, municipal blueprints of Kuoh Town, and architectural surveys of Kuoh Academy. Brass paperweights shaped like miniature anvil heads held the edges against the mountain breeze, while scrolls of requisition orders and supply invoices were neatly sorted into wicker baskets by priority.

Ravel stood before the primary map, holding a pair of brass dividers in one hand and a charcoal pencil in the other. Her reading glasses rested perched upon her nose, her twin blonde drills bobbing as she measured the distance between the western hills and the academy gates.

"The territory of Kuoh Town is subject to a dual-governance pact between the Gremory and Sitri clans," Ravel explained without looking up as Riser stepped out onto the terrace. "Sona Sitri operates from the Student Council office on campus. Unlike Rias, Sona is meticulous, methodical, and strictly adheres to Underworld administrative law. If our retainers cause property damage or alarm the mortal populace, Sona possesses the legal authority to issue formal citations directly to the Lilith ministry."

"Sona Sitri is a rational player," Riser replied, walking to the table and studying the layout of the town. "She values order and intellect above Clan sentiment. As long as we operate within the boundaries of high-noble protocol, she will remain completely neutral. She may be Rias's childhood friend, but her pride as a Sitri will prevent her from showing favoritism in public."

"Let us hope so," Ravel muttered, tapping her pencil against an isolated forest grove east of the town center. "Our scouts report an abandoned Shinto shrine and several wooded bluffs near the outskirts. The ambient spiritual leylines are stable, but there are unverified rumors of stray fallen angels operating in the shadows. The Grigori do not officially contest Kuoh, but rogue elements often scavenge for loose Sacred Gears among mortal teenagers. If you encounter them, ensure they are eliminated cleanly without leaving demonic residue for mortal authorities to discover."

"Fallen feathers make excellent forge ash," Riser remarked quietly, his mind touching upon the Nirvana Crucible's extraction principles. "What about the residence?"

"I have already finalized the acquisition through our family's commercial holding company," Ravel said, her posture stiffening with administrative pride. "A private western-style manor nestled in the forested bluffs, seven hundred meters above sea level. It has high stone walls, private gardens, and an expansive subterranean wine cellar that can easily be retrofitted into a training chamber."

"Did you ensure the heat-containment runes were installed?" Riser asked.

"Do you take me for an amateur, Brother?" Ravel huffed, adjusting her spectacles with a dramatic flick of her wrist. "Master Vulcanus sent three senior runic smiths to the mortal world last night. The entire basement has been lined with basalt ward stones and double-layered isolation barriers. You could detonate a third-tier flame burst down there and the neighbors on the hillside would not even notice their teacups rattling."

Riser smiled faintly, looking over the personnel assignments listed on her side ledger. "Who is accompanying the initial detachment?"

"Yubelluna, Karlamine, and Mihae will ride in your personal carriage convoy," Ravel answered crisply. "Yubelluna handles command security and magical surveillance; Karlamine provides vanguard escort; Mihae ensures your physical stamina and restorative needs are managed without relying on mortal medicine. The remaining retainers—Siris, Xuelan, Isla, and the eight Pawns—will follow on the heavy transport train tomorrow morning once the barracks are secured."

She glanced up at him, her eyes narrowing behind her lenses. "And one more thing, Brother. Kuoh Academy was an all-girls school until very recently. The mortal male students have an infamous reputation for juvenile lechery. If you embarrass House Phenex by associating with vulgar mortal degenerates, I will personally double your training drills in the sulfur pits."

Riser chuckled. "I have no interest in vulgar mortals, Ravel. But you haven't assigned yourself to either carriage. When do you depart?"

Ravel paused. Her fingers tightened around her charcoal pencil, her gaze dropping to the parchment map for a brief second before she looked up, her expression surprisingly vulnerable beneath her professional veneer.

"Someone has to protect your rear flank, Brother," she said, her voice softer than usual. "The conservative elders in Lilith are furious that you gave Rias sixty days. They will be looking for any procedural error in our supply lines or administrative filings to void the visa. I need to be here, in the heart of our clan territory, to ensure our legal footing remains unshakeable for the first week."

She took a small step forward, reaching into the pocket of her embroidered apron. She produced a slender bronze medallion shaped like a stylized phoenix feather, engraved with intricate micro-runes.

"Take this," she said, pressing the cold metal into his palm. "It is linked to my personal communication array. If you encounter unexpected friction with Sona Sitri or the Gremory peerage, channel a single spark of heat into the feather. I will receive your message instantly, bypassing the public telepathic channels in Lilith."

Riser closed his fingers over the medallion. The bronze felt cool against his skin, humming with Ravel's careful, orderly mana. 

In the old life, Riser had treated his little sister as an annoying accessory, dragging her to social events to show off her beauty while ignoring her extraordinary intellect. He had taken her loyalty for granted. Now, looking at the meticulous ledgers, the precise maps, and the faint dark circles beneath her blue eyes from working through the night, he felt a surge of genuine brotherly warmth.

He reached out and placed his hand gently upon her head, his fingers ruffling the soft golden curls between her combs.

Ravel stiffened, her eyes widening behind her spectacles. Her cheeks flushed a bright, flustered crimson, but she did not pull away.

"You've done magnificent work, Ravel," Riser said, his voice quiet and sincere. "House Phenex stands on solid ground because of your mind. Secure the rear lines, Sister. When you arrive in Kuoh next week, I will have the finest suite in the manor prepared for you."

Ravel cleared her throat loudly, swatting his hand away with a half-hearted flick of her parchment scroll, though her blush deepened all the way to her ears.

"Of... of course I have done magnificent work," she stammered, frantically straightening her combs. "I am a Phenex Bishop! Now stop patronizing me and go inspect the armory. Karlamine has been pacing the courtyard for forty minutes like a caged panther."

Riser chuckled, pocketing the bronze feather medallion. "As my chief strategist commands."

He turned and strode toward the armory corridors, feeling the quiet strength of family loyalty backing every step of his journey.""")

chapters[15] = ("Arms of the Phenex Vanguard", """# Chapter 15: Arms of the Phenex Vanguard

The subterranean armory of the Phenex Manor was filled with the rhythmic, metallic clatter of thirteen retainers checking their buckles, scabbards, and weapon straps.

Rows of dark oak weapon racks lined the stone walls, illuminated by the steady orange glow of sulfur torches set in iron sconces. The air smelled of fine neatsfoot oil, polished leather, and the faint, unmistakable tang of basalt-tempered steel.

At the center of the chamber, Karlamine stood inspecting her newly delivered rapier. The blonde Knight held the dark blade horizontally before her eyes, admiring the subtle crimson grain that twisted through the obsidian-like metal. She drew her thumb along the fuller, her demonic aura flaring into the grip. The steel drank the energy effortlessly, giving off a low, harmonious hum that resonated through the stone floor.

Beside her, Siris hoisted her five-foot greatsword onto her shoulder with casual ease. The broad blade was dark as volcanic glass, its edges ground to razor sharpness and reinforced with heavy impact runes along the spine. 

"Master Vulcanus outdid himself," Siris rumbled, her deep voice vibrating with satisfaction. "I struck the iron testing post in the courtyard three times at full power. The post buckled in the middle, but the blade's edge didn't show a single notch. It felt like cleaving warm wax."

"Because it is not ordinary iron, Siris," Karlamine replied, sheathing her rapier with a crisp, satisfying click. "Our King forged his own authority into the alloy. To swing this steel is to carry the heat of House Phenex into battle."

A pair of light, agile footsteps echoed from the archway as Riser strode into the armory, flanked by Yubelluna and Ravel.

Immediately, the chatter died down. Fourteen retainers snapped to attention along the length of the hall, their backs straight, their fists pressed against their left breasts in formal salutation. Even the twin chainsaw-wielding Pawns, Ile and Nel, stood rigid, their wild grins tucked away behind disciplined expressions.

"At ease," Riser said, stopping at the head of the inspection table where several newly forged items lay under velvet cloths. "Gather around."

The retainers stepped forward in an orderly semicircle. 

Riser drew back the first cloth, revealing a pair of heavy leather gauntlets reinforced with thick plates of dark volcanic basalt across the knuckles and forearms. He looked toward Xuelan, his primary Rook.

"Xuelan, step forward."

The Chinese martial artist stepped into the light, her black hair braided neatly down her spine, her almond eyes focused. "My King."

"Your combat style relies on close-quarters momentum redirection and explosive palm strikes," Riser explained, picking up the left gauntlet. "Standard devil armor disperses impact laterally, which protects your joints but dissipates your forward drive. Vulcanus and I folded basalt dust into these striking plates under compressed heat. When you land a bare-knuckle punch against an armored opponent, forty percent of the recoil shock is absorbed by the porous mineral and fed straight back into your tendon snap as striking leverage."

He handed the gauntlets to her. Xuelan slid her hands into the supple leather linings, pulling the brass buckles tight across her wrists. She stepped back half a pace and threw two blindingly fast straight punches into the empty air. 

The heavy metal cut through the air with a crisp, whistling whip-crack that stirred the torches on the walls.

"The balance is extraordinary, Lord Riser," Xuelan said, her posture bowing low in profound gratitude. "The weight doesn't drag on my elbows. It feels as though my fists have been dipped in solid stone."

Riser nodded, turning to the second cloth. He pulled it away to reveal an array of specialized equipment forged for his Pawns and support pieces.

He gestured to Mihae, his second Bishop. The quiet, gentle support caster stepped forward, her dark hair pinned loosely. Riser handed her a polished bronze sun-pendant set with a warm amber stone. "Mihae, this pendant acts as a thermal capacitor. When I release excess heat in combat, the stone stores the overflow and converts it into pure restorative mana for your healing arrays. You will not have to drain your own core during prolonged triage."

Mihae clutched the warm pendant against her chest, her dark eyes shining with deep emotion. "Thank you, Lord Riser. I will keep our vanguard whole."

Next, Riser addressed the Pawns. For Burent, a heavy recurve crossbow constructed from flexible basalt-iron laminates that could launch enchanted quarrels across five hundred yards without losing velocity. For Marion, a spool of dark, heat-treated wire that allowed her marionettes to be controlled with fireproof threads across chaotic fields. For Shuriya, a spiked cinder-flail whose hollow head could scatter burst embers to break enemy lines. For Mira, an agile glint-ash staff that enhanced footwork illusions. And for the twins, Ni and Li, reinforced ashen speed bands around their ankles to double their synchronized tandem strikes.

And finally, for the twin vanguards Ile and Nel, two pairs of compact combat blades shaped like viciously serrated saw teeth, forged from the same volcanic alloy as Siris's greatsword.

"You have all grown accustomed to relying on our clan's immortality," Riser said, his amber eyes sweeping across every face in the circle. "You charge into battle knowing that if you take a spear through the shoulder or a sword through the ribs, you will regenerate within minutes. That mindset ends today."

His voice grew quiet, firm, and unyielding.

"Immortality is a safety net; it is not a combat doctrine. When we face Rias Gremory's peerage in sixty days, they will enter the arena expecting an arrogant high noble and an entourage of careless fighters who bleed freely and laugh off injuries. Instead, they will meet a coordinated war cadre wielding superior arms, disciplined footwork, and absolute synergy."

He rested his hand upon the pommel of Karlamine's sheathed rapier.

"We do not fight to display our regeneration. We fight to win without giving our enemy a single drop of our blood. Pack your weapons, secure the transport crates, and board the carriage line. We depart for the Lilith Gatehouse within the hour."

A synchronized roar of approval echoed through the stone vaults of the armory.

"Hail House Phenex! Hail King Riser!"

The retainers moved with swift, military efficiency, gathering their arms and marching toward the courtyard. Riser stood watching them, feeling the three active concepts within his spiritual hearth rotate with calm, lethal equilibrium. 

The preparation in the Underworld was finished. The stage in the mortal realm awaited.""")

print("Writing chapters 11 to 15...")
for num, (title, content) in chapters.items():
    filepath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    words = len(content.split())
    print(f"  [✓] Chapter {num:03d}: '{title}' written ({words:,} words)")

# Audit
print("\nAuditing chapters 11 to 15...")
audit_failed = False
for num in range(11, 16):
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
    print("\nSUCCESS: All chapters 11 to 15 meet strict word count and quality requirements!")
