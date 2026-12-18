import re
from pathlib import Path

chapters_dir = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters")

BANNED_WORDS = [
    r"\btapestry\b", r"\btestament\b", r"\bpalpable\b", r"\bdance of\b",
    r"\bsymphony\b", r"\bshivers down\b", r"\bunbeknownst\b",
    r"\blittle did they know\b", r"\bhydraulic\b", r"\bkinetic\b",
    r"\bmicroscopic\b", r"\bmassive\b", r"\bcolossal\b",
    r"\bsuffocating\b", r"\bincandescent\b", r"\bconcussive\b"
]

def check_banned(text):
    return [b for b in BANNED_WORDS if re.search(b, text, re.IGNORECASE)]

def check_word_count(text, ch_num):
    w = len(text.split())
    if w < 1000:
        raise ValueError(f"Ch {ch_num} has only {w} words (< 1000)!")
    return w

# ==========================================
# CHAPTER 236: EPILOGUE I
# ==========================================
ch236_text = """# Chapter 236: Epilogue I — Tea in the Luciferian Chamber

The morning sun rose over Lilith without the pall of apocalyptic ash or the trembling rumble of war horns.

For the first time in centuries, the spires of the royal capital were bathed in clean, pale-amber sunlight. High within the northern wing of the royal administration palace, the private council chamber of the Lucifer residence was quiet. Through the towering lancet windows of polished Bohemian glass, the distant plazas and waterways of the city stretched toward the horizon, filled with early-morning merchants, scholars heading to the newly established public academies, and common devils walking without the lingering dread of noble subjugation.

Standing beside a dark mahogany side table, Grayfia Lucifuge moved with the serene, immaculate precision that had earned her the title of the Strongest Queen.

Her maid uniform—a sharp contrast of crisp white linen and dark midnight wool—was pressed to mathematical perfection. Her long silver hair, braided neatly along the sides and pinned with simple obsidian clasps, caught the morning light as she tilted a porcelain kettle over a pair of matching cups. The aroma that rose from the steam was rich, earthy, and touched with the faint, invigorating scent of dried mountain bergamot and high-altitude Underworld tea leaves cultivated in the eastern terraced gardens.

The heavy oak doors of the chamber opened with a quiet, smooth glide.

Grayfia did not startle; she did not turn around in haste. She finished pouring the amber liquid into the second cup, setting the silver kettle down onto its insulated pad before folding her slender hands across her apron.

Riser Phenex stepped into the room.

He wore no ceremonial golden laurel today, nor did he drape himself in the formal mantle of state occasions. He was dressed in a tailored charcoal coat of high-grade wool lined with dark Luciferian silk, black trousers tucked into soft leather boots, and a simple cream-colored linen shirt unbuttoned at the throat. His golden hair was neatly trimmed, and his amber eyes, calm and untroubled by exhaustion, took in the quiet room with quiet appreciation.

"You are punctual, Lord Riser," Grayfia spoke, her voice cool, clear, and carrying the measured cadence of an aristocratic majordomo.

"A king who makes the Strongest Queen wait for her own hospitality is either suicidal or exceptionally rude," Riser replied, his baritone carrying a warm, dry amusement as he walked toward the seating area. "And I believe I promised you in Romania that I would collect on this debt once the world stopped ending."

A faint, almost imperceptible twitch softened the corner of Grayfia's pale lips. It was not quite a smile—she had spent centuries perfecting her stoic exterior—but it was an unmistakable thawing of her formal reserve.

"Chapter 171, if my recollection serves," Grayfia remarked, gesturing toward the high-backed leather armchair opposite her own. "You told me to have tea waiting in the council chamber when you returned from the northern trench. Given that you proceeded to wrestle the Emperor Beast of the Apocalypse into the seafloor bedrock and dismantle an invading pantheon of outer cosmic gods, I felt it prudent to select our finest reserve harvest."

Riser settled into the armchair, resting his forearms against the leather padding. He reached forward, lifting the delicate porcelain cup by its handle. The warmth of the tea seeped into his fingers, matching the steady, peaceful cadence of the Nirvana Crucible humming within his ribs.

"Sit, Grayfia," Riser said, his amber eyes meeting hers. "Sirzechs is occupied with the Ministry of Reconstruction, and the Four Satans' council does not convene until noon. Today, you are not attending to a Great Satan. You are sitting with a fellow sovereign who values your counsel."

Grayfia hesitated for a fraction of a second—a rare display of internal deliberation from a woman who commanded legions with a flick of her hand. Then, with a graceful sweep of her skirts, she sat in the armchair across the low marble table, lifting her own cup and taking a delicate sip.

"The leaves are excellent," Riser noted, tasting the subtle notes of mountain honey and roasted cedar. "Tempered with low heat, I presume?"

"Infused at precisely ninety-two degrees," Grayfia confirmed, setting her cup upon the porcelain saucer with a soft click. "Boiling water scorches the delicate oils of the high-altitude leaf. It requires patience and an understanding of thermal balance."

"A philosophy that applies to far more than tea," Riser murmured, leaning back into the cushions.

For a long moment, the room was filled with the quiet rustle of the morning breeze passing through the open terrace doors. Below in the courtyards, the laughter of passing apprentices drifted upward, carefree and bright.

"When I first brought the formal betrothal notice to your private quarters in Kuoh, nearly two years ago," Grayfia spoke softly, her crimson eyes resting upon the steam rising from her cup, "I expected you to burn out within six months."

Riser chuckled softly, taking another slow sip. "I cannot blame you. The man I was back then was an arrogant, decadent fool whose only claim to power was the accident of ancestral bloodline regeneration. If you had told me then that I would forge a six-chambered alchemical hearth, rewrite the laws of devil education, and stand beside Great Red in the dimensional sky, I would have suspected you were mocking me."

"It was not mockery; it was an objective assessment of aristocratic rot," Grayfia replied, her tone candid and unvarnished. "The seventy-two noble houses had spent centuries choking on their own pedigree. They treated the Rating Games as theatrical entertainment, ignored the suffering of commoners, and believed their titles granted them eternal immunity from extinction. When you threw down that betrothal contract and demanded an open duel on the sands, Sirzechs saw a rebellious youth. But I saw something far more dangerous."

Riser arched an eyebrow, his golden gaze steady. "Dangerous?"

"A devil who realized that his immortality was a cage," Grayfia said, her gaze lifting to meet his directly. "You understood that being unable to die is not the same as knowing how to live. You chose the anvil, Lord Riser. You bled in the caldera, subjected your body to triple gravity, and treated your retainers not as decorative ornaments, but as living warriors whose souls deserved honor."

She paused, lifting her cup once more.

"In doing so, you saved more than House Phenex. You saved our entire civilization from its own decay."

"A civilization cannot survive on the strength of one man, Grayfia," Riser said, his voice dropping into a solemn, reflective cadence. "It survives when its people are given the dignity to forge their own fate. Sona's academies, Sirzechs's diplomacy, Azazel's curiosity, and your unwavering vigilance—that is why the Underworld stands unbroken today."

Grayfia looked across the table at the young man who had redefined the cosmos. In his amber eyes, she saw none of the petulant cruelty of the old nobility, nor the naive idealism that often blinded young reformers. She saw only the deep, unyielding warmth of an eternal hearth—a fire that protected, refined, and endured.

"Sirzechs spoke to me last night," Grayfia murmured, her posture softening by another subtle fraction. "He told me that if the Great Satan system were ever to dissolve, the Underworld would need an emperor whose authority rested not on a title, but on the trust of every noble and commoner alike."

"And what did you tell him?" Riser asked with a quiet, knowing smile.

Grayfia placed both hands flat upon her lap, looking into his eyes with a respect that no royal decree could ever command.

"I told him that the Phoenix King has already taken his seat."

Riser lifted his porcelain cup, his amber eyes gleaming in the morning light. "Then let us drink to peace, Grayfia. May our hearths stay warm, and may our tea never burn."

Grayfia raised her cup in return, the porcelain touching with a clear, melodic chime that echoed through the quiet chamber.

"To peace, my King."
"""

# ==========================================
# CHAPTER 237: EPILOGUE II
# ==========================================
ch237_text = """# Chapter 237: Epilogue II — The Hearth at the Caldera Springs

The steam rising from the volcanic rock pools carried the rich, mineral scent of sulfur, basalt, and wild mountain cedar.

High within the private mountain retreat of House Phenex, nestled deep inside the ancient caldera where Riser had spent hundreds of grueling hours hammering meteoric steel, the world had transformed into a haven of serene, starlit peace. The sky above the volcanic ridge was a vast dome of indigo velvet, sprinkled with millions of sharp, diamond-white stars and the gentle violet glow of the Underworld's twin moons.

Lanterns crafted from translucent amber glass hung from the low eaves of the open-air cedar pavilion, casting warm, golden pools of light across the smooth wooden decking. 

Down in the natural thermal baths, where natural volcanic springs bubbled up through channels of dark basalt rock, the water was a constant, restorative forty-two degrees. 

Karlamine sat on a smooth stone ledge at the edge of the upper pool, her slender legs submerged in the steaming mineral water. She had discarded her heavy steel breastplate and runic pauldrons, dressed simply in a comfortable indigo cotton yukata tied loosely with a white sash. Her silvered rapier, *Solar Edge*, rested nearby on a polished cedar stand, its blade oiled and sheathed for the first time in months.

Beside her, Siris stretched her broad shoulders with a loud, contented groan that sounded like cracking timber.

"Sweet Lucifer," Siris sighed, tilting her head back against the warm basalt rock. "I think this is the first time in two years my shoulder blades haven't felt like they were carrying thirty pounds of cold-iron plate. I could sleep in this water until next spring."

Karlamine chuckled softly, dipping a wooden cup into a cedar bowl of chilled plum wine and handing it to her comrade. "Enjoy it while it lasts, sister. Ravel already has the training manifests for the new term drawn up. Once the public academy opens its doors on Monday, we will have three hundred novice swordsmen looking to us to teach them how to parry."

"Let them look," Siris grinned, gulping the plum wine with hearty relish. "After fighting frost-giants and outer gods, teaching young devils how to hold their stance will feel like an afternoon stroll."

Across the pool, Isla and Xuelan were submerged to their shoulders, their faces flushed with healthy warmth. Isla had rested her chin on the edge of the stone terrace, her heavy basalt bucklers nowhere in sight. "The mineral density in these springs is extraordinary," Isla murmured, closing her eyes. "My bones feel like they're soaking up pure earth prana."

"That is because Lord Riser redirected the subterranean magma veins directly beneath the basin," Xuelan explained, floating gently upon her back with a serene smile. "He tuned the thermal frequency with the second slot of the Crucible. It does not just relax the muscles; it accelerates cellular regeneration."

Nearby on the wooden deck of the open pavilion, the eight Pawns were gathered around a low table laden with roasted venison, glazed skewers, and platters of fresh mountain fruits.

Ile and Nel were locked in a cheerful argument over who had dismantled more drones during the outer gate defense, their hands waving animatedly as they divided a platter of strawberry tarts. Beside them, Ni and Li sat cross-legged, adjusting the soft leather straps of their casual sandals while Shuriya roasted skewers of spiced pork over a small, controlled brazier of ancestral flame.

At the far end of the table, Marion leaned against the cedar railing, her slender fingers idly braiding a length of colored silk thread rather than weaponized filaments. Beside her, Burent sat quietly, sipping a cup of hot barley tea, her sharp eyes scanning the peaceful courtyard with calm satisfaction.

"No sniper posts tonight, Burent," Marion teased gently, nudging her shoulder. "The sky belongs to us."

Burent blinked, then allowed a rare, soft smile to curve her lips. "It is a pleasant change, Marion. The air is remarkably quiet."

Inside the central pavilion, seated around a broad table of polished red oak, Ravel Phenex was finally setting down her glass slate. Across from her, Mihae carefully organized small ceramic jars of soothing aloe salves, packing them into travel satchels for the academy's new infirmary.

"Not a single critical patient in the entire territory," Mihae reported, her gentle amber eyes radiant with peace. "For three weeks, our medical tents have treated nothing more serious than scraped knees and minor training sprains."

"And our academy enrollment has surpassed all projections," Ravel announced, pushing her spectacles up her nose, though her usual severe expression was replaced by a look of profound accomplishment. "Four thousand young devils from non-noble bloodlines have registered for the martial alchemy curriculum. The Sitri-Phenex foundation has secured permanent funding through the Grand Council."

A soft rustle of silk announced the arrival of the others.

Stepping through the sliding paper screens into the lantern-lit courtyard were Rias Gremory, Akeno Himejima, Sona Sitri, and Yubelluna.

Rias was dressed in an elegant crimson yukata embroidered with golden phoenix feathers along the hem. Her crimson hair tumbled loosely over her shoulders, and her blue-green eyes sparkled with vibrant warmth as she carried a porcelain tray of sweet rice cakes. Behind her, Akeno walked with graceful poise, her violet hair tied in a loose side ponytail, her presence radiating a soft, gentle warmth that completely concealed the holy-fallen lightning resting beneath her skin.

Sona Sitri walked beside them, wearing a deep navy robe with white trim, her sleek raven-black hair framing her refined features. Her blue eyes behind her silver spectacles were bright and relaxed, stripped of the heavy administrative tension that had weighed upon her during the council sessions.

And at their head walked Yubelluna, the Queen of House Phenex. Draped in flowing violet silk that shimmered like evening amethyst, she carried a crystal decanter of aged pomegranate wine, her dark eyes carrying the deep, unshakeable devotion of a queen who had stood beside her master through every fire.

"You look remarkably reflective, my Lord," Yubelluna's melodic voice broke the evening quiet.

Riser Phenex turned from the outer wooden balustrade where he had been gazing at the stars.

He wore a loose, charcoal-grey cotton yukata, tied simply at his waist, his bare chest partially exposed to reveal the faint, silvery brand over his sternum—a permanent mark of honor where the True Longinus had once tested his mortality. His golden hair was slightly ruffled by the mountain breeze, and his amber eyes held an ocean of quiet, unburdened peace.

Beneath his ribs, the Nirvana Crucible did not spin with the violent fury of war. It hummed with a deep, rhythmic warmth—an eternal, undivided ocean of golden dawn that nourished his meridians and radiated gentle vitality into the world around him.

"I was thinking about how loud this caldera used to be," Riser said, a gentle smile touching his lips as he looked around at the assembled women and retainers. "The sound of hammers striking anvils, the roar of volcanic vents, the groaning of tired muscles. We spent two years preparing for an apocalypse."

"And you led us through it, Riser," Sona said softly, stepping up beside him on the terrace and resting her hand gently over his knuckles. "We did not just survive the fire; we built a home within it."

Rias joined him on his other side, leaning her shoulder affectionately against his arm, her smile radiant and free. "My brother told me yesterday that he has never seen the Underworld so full of hope. The young devils in the academies don't dream of rating game trophies anymore; they dream of building things. They want to be scholars, alchemists, and commanders."

Akeno giggled softly, pouring four cups of pomegranate wine from Yubelluna's decanter and handing one to Riser. "And they have the finest King in the three realms to guide them," Akeno murmured, her violet eyes meeting his with silent, devoted gratitude. "A King who healed our wounds and gave us a reason to look forward to every sunrise."

Yubelluna lifted her chalice, her voice carrying across the entire courtyard, silencing the laughter of the retainers as they all turned toward the terrace.

"To House Phenex," Yubelluna proclaimed, her voice ringing clear and proud beneath the stars. "To the fifteen retainers who held the line, to the allies who became family, and to our King—the Sovereign of the Eternal Hearth."

Down in the rock pools and around the feast tables, Karlamine, Siris, Isla, Xuelan, Ravel, Mihae, and the eight Pawns rose to their feet, lifting their wooden cups and ceramic goblets in a unified, thunderous salute.

"For the Phoenix King!" their voices echoed into the mountain night, shaking the volcanic ridges with pure, unyielding joy.

Riser raised his cup toward the stars, his heart full, his spirit at peace.

He had died once in an old life, lived as an arrogant fool in a second, and bled to forge a third. He had shattered betrothals, rewritten the laws of gods, and stood unyielding before the abyss. But looking at the smiling faces gathered in the warmth of the caldera, he knew that his greatest creation was not a weapon, a spell, or an alchemical matrix.

It was this. A family that feared no winter; an empire built on dignity; and a hearth that would burn bright across eternity.

Riser drank deeply, lowered his cup, and smiled into the warm Underworld night.

The dawn was here, and it would never fade.
"""

def generate():
    # Write Ch 236
    p236 = chapters_dir / "chapter_236.md"
    check_word_count(ch236_text, 236)
    banned236 = check_banned(ch236_text)
    assert not banned236, f"Banned words in Ch 236: {banned236}"
    p236.write_text(ch236_text.strip() + "\n", encoding="utf-8")
    print(f"Ch 236 SUCCESS: {len(ch236_text.split())} words")

    # Write Ch 237
    p237 = chapters_dir / "chapter_237.md"
    check_word_count(ch237_text, 237)
    banned237 = check_banned(ch237_text)
    assert not banned237, f"Banned in Ch 237: {banned237}"
    p237.write_text(ch237_text.strip() + "\n", encoding="utf-8")
    print(f"Ch 237 SUCCESS: {len(ch237_text.split())} words")

if __name__ == "__main__":
    generate()
