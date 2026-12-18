import os
import re

CHAPTERS_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_Iron_Will\chapters"

TITLES_108_200 = {
    108: "Black Lightning and the King of Rusukaina",
    109: "Swallowed Pride on Kuraigana and Walking the Sky",
    110: "Revolution, Medicine, and the Soul King's Blade",
    111: "Winds, Pop Greens, Wapometal, and Nerve Ryuo",
    112: "Return to Sabaody and the Gathering of Wolves",
    113: "The Imposter in Grove 46 and the Science Unit",
    114: "One-Punch Pacifista and the Farewell to Rayleigh",
    115: "Submerging into the Deep and Taming the Kraken",
    116: "Sunlight Under the Sea and the Hard-Shell Tower",
    117: "The Sea Forest and the Inherited Grudge",
    118: "An Empty Ghost on the Scaffold",
    119: "Bursting from Megalo and Fifty Thousand Fallen",
    120: "The Swimmer Without a Fruit",
    121: "Red Hawk Iron Dragon and the Fall of Noah",
    122: "Crimson Tide and the Helmsman's Vow",
    123: "Declaring War on Big Mom and Rising to the New World",
    124: "The Island of Ice and Fire and the Dragon's Tail",
    125: "Surgical Ryuo and the Emperor Alliance",
    126: "Vacuum of Death and the Iron-Lunged Brawler",
    127: "Severing the Iron Mask and the SAD Vats",
    128: "Battleship Grizzly and the Fall of the Gas Titan",
    129: "The Heavenly Yaksha and the Wandering Ice",
    130: "The Ultimatum to Joker and the Morning Headline",
    131: "The Country of Toys and Ace's Legacy",
    132: "Block C and the Hammer King's Grudge",
    133: "Three Cups of Sake and the Flame Passed On",
    134: "The Forgotten Tragedy of Dressrosa",
    135: "God Usopp's Agony and the Falling Birdcage",
    136: "Sanzen Sekai, Trueno Bastardo, and the Severed Arm",
    137: "Radio Knife and the Turns of Corazon",
    138: "Hard as Bone and Battleship Hawk Rifle",
    139: "A Sea of White Silk and the Sovereign's Stand",
    140: "Battleship Overheat King and the Unraveled Cage",
    141: "The Blind Admiral's Bow",
    142: "Fifty-Six Hundred Blades and the Sake of Freedom",
    143: "Only Alive and the Thousand-Year Elephant",
    144: "Climbing Zunesha and the Scarred Dukedom",
    145: '"Raizo is Safe!"',
    146: "The Blood-Red Stones and the Crossroad to Laugh Tale",
    147: "The Third Prince of Germa and the Baratie Hostage",
    148: "The Voice of the Kouzuki and the Sweeping Trunk",
    149: "Splitting the Alliance and the Two-Mile Leap",
    150: "Cacao Island and the Two-Faced Bride",
    151: "The Seducing Woods and the Biscuit Commander",
    152: "Eleven Hours of Biscuit and Battleship Cannonball",
    153: "The Royal Carriage and the Starving Vow",
    154: "Rain on the Highway and the Enraged Army",
    155: '"Why Should I Fear a Mere Emperor?"',
    156: "The Unlit Lighter in the Rain",
    157: "Mud, Cold Rice, and the Real Wish",
    158: "The Iron Balloon and the Five-Second Flaw",
    159: '"What a Truly Beautiful Eye" and the Shattered Frame',
    160: "The Soul Shriek, Failed Assassination, and Big Father",
    161: "The Falling Chateau and Locking the Mirror World",
    162: "Five Seconds Ahead in the Crystalline Maze",
    163: "The Scarred Maw and the Code of Equals",
    164: "Iron Will Meteor Flash and the Fedora of Dignity",
    165: "Jinbe's Rearguard and the Fifth Emperor",
    166: "Climbing the Waterfall and O-Tama's Birthday Rice",
    167: "Twenty Years Forward and the Dragon's Boro Breath",
    168: "Battleship Elephant Gatling vs. Thunder Bagua",
    169: "Seastone Bracelets and the Flowing Sakura of Wano",
    170: "The Flowing Sakura and Shattering the Guillotine Collars",
    171: "Embracing the Fever and the Fall of Udon",
    172: "Splitting Iron Slag and the Hannya-Masked Warrior",
    173: "The Journal of Oden and Ace's Ashes",
    174: "Breaking Twenty Years of Explosive Chains",
    175: "The Storm at Port Tokage and the Helmsman's Arrival",
    176: "Spilled Red Bean Soup on the Live Floor",
    177: "Tire Tracks Across an Emperor and the Phalanx of Will",
    178: "The Name of Kouzuki and Togen Totsuka",
    179: "Walking Past Two Emperors on the Skull Dome Roof",
    180: "Red Hawk Iron Roc and Surpassing the Emperors",
    181: "Ocean Sovereignty and Two Seconds of Iron",
    182: "Ashura: Dead Man's Game",
    183: "Splitting the Heavens on the Skull Dome Roof",
    184: "K-Room, Silence, and Damned Punk",
    185: "Ifrit Jambe and the King of Hell",
    186: "The Vanguard's Line and the Pink Dragon's Return",
    187: "Battleship World-Ender vs. Rising Dragon Flame Bagua",
    188: "Guiding the Island Down and the Dawn of Wano",
    189: "The Ninth Straw Hat and Three Billion Beli",
    190: "Drowned Wano, Sleeping Pluton, and Setting Sail for Elbaf",
    191: "Auroras, Sparring on Deck, and the World Tree Yggdrasil",
    192: "The Warrior Nation's Toast and Prince Loki's Respect",
    193: "The Books of Ohara and the Man Marked by Flames",
    194: "Four Crimson Coordinates and the Crossroad of the Sea",
    195: "Hakoku Sovereignty and Piercing the Wall of Mists",
    196: "The Rio Poneglyph and Joy Boy's Laughter",
    197: "The Saber of Xebec and Clash on the Emerald Sands",
    198: "Darkness Cannot Nullify Biological Iron",
    199: "Shattering the Red Line and the Birth of the All Blue",
    200: "The Borderless Sea and the King of the Pirates",
}

TITLES_27_107 = {
    27: "Midnight at Whiskey Peak and the Sliced Shotgun",
    28: "The Princess of Alabasta and the Decoy Flame",
    29: "The Ancient Island and the Wax Sculptor",
    30: "Hundred-Year Honor and the Poisoned Ale",
    31: "Shattering the Wax Service and the Island Eater",
    32: "Five-Day Sickness and the Tin-Plate Pirate",
    33: "The White Blizzard and the Avalanche of Lapins",
    34: "Climbing the Drum Rockies with Bleeding Hands",
    35: "The Surgeon of Death on Drum Castle",
    36: "Defending the Skull Flag and the Surgeon's Oath",
    37: "The Flame Fist in the Desert Port",
    38: "The Great Sand Sea and the Desert Camel",
    39: "The Ghost Oasis of Yuba and Old Man Toto",
    40: "Rain Dinners Casino and the Sand Crocodile",
    41: "First Blood in the Desert and the Quicksand Grave",
    42: "The March on Alubarna and the Water Drum",
    43: "Cutting Steel and the Ballet of the Swan",
    44: "The Falcon's Flight and the Clock Tower Cannon",
    45: "Bloody Fists Beneath the Palace and the Sand King's Fall",
    46: "Rain Over Alubarna and the Silent Vow",
    47: "The Falling Galleon and the Sky Island Map",
    48: "The Tavern in Mock Town and the Dreams of Men",
    49: "The Half-Castle Diver and the Stolen Gold",
    50: "One Punch in the Midnight Dust",
    51: "Riding the Knock Up Stream to the White Sea",
    52: "The White-White Sea and the Judgment of God",
    53: "The Soil of Upper Yard and the Four Ordeals",
    54: "The Golden City of Shandora and the Golden Shackle",
    55: "Ringing the Golden Bell and the Descent from Heaven",
    56: "The City of Water and the Stolen Beli",
    57: "The Fall of the Franky House and the Broken Keel",
    58: "Duel Under the Stars and the Burden of Captaincy",
    59: "The Masks of CP9 and the Betrayal at Galley-La",
    60: "Aqua Laguna and the Departing Sea Train",
    61: "The Flying Sea Train and the Man from the Island of Snipers",
    62: "Breaching the Gates of Enies Lobby",
    63: "Steaming Blood and the Fall of the Iron Door",
    64: 'Burning the World Flag and "I Want to Live!"',
    65: "The Iron Soap and the Mirage Tempo",
    66: "Scalpel Against Hair and the Flame of the Black Leg",
    67: "Nine-Sword Demon Ashura and the Giraffe's Defeat",
    68: "The Leopard's Roar and the Iron Will Gatling",
    69: "The Miracle of the Merry and the Sea of Falling Snow",
    70: "The Lion of Adam and the Cyborg's Vow",
    71: "The Ghost Island of the Florian Triangle",
    72: "The Shadow Thief and the Continent Puller",
    73: "The Power of Absolute Negativity",
    74: "The Blade of Ryuma and the Roar of Oars",
    75: "Bringing Down the Mountain of Bone",
    76: "The Hundred Shadows of Nightmare Luffy",
    77: "Shadows Asgard and the First Rays of Dawn",
    78: "The Paw of Kuma and the Ursus Shock",
    79: '"Nothing at All Happened"',
    80: "Binks' Sake and the Promise to Laboon",
    81: "The Celestial Dragon and the World-Shattering Punch",
    82: "The Dark King Steps Forth and the Yellow Monkey",
    83: "The Scattering of the Straw Hat Pirates",
    84: "The Empress of the Kuja and the Mark of Slavery",
    85: "The Empress's Secret and the Voyage to Hell",
    86: "The Underwater Monolith and the Crimson Woods",
    87: "The Beast Hell and the Reunited Friends",
    88: "The Blazing Hell and the Venom Dragon",
    89: "The Freezing Blizzard and the Miracle of Newkama Land",
    90: "The Eternal Hell and the Unshackled Warlords",
    91: "The Great Prison Break and the Champion's Wax",
    92: "The Swan's Sacrifice and the Gates of Justice",
    93: "Across the Tarai Current to the Scaffold",
    94: "The Crescent Bay and the Quake of Whitebeard",
    95: "Falling from the Clouds and the Clash of Wills",
    96: "Breaking the Lines of Marineford",
    97: "The Path of Blood and the Giant's Last Stand",
    98: "Standing Before Three Admirals and a Grandfather's Fist",
    99: "The Shackles Shattered and the Twin Dragons of Flame and Iron",
    100: "The Retaliation of Magma and the Emperor's Order",
    101: "The Shield of Flame and Ace's Dying Smile",
    102: "The Wrath of Whitebeard and the Legend Who Died Standing",
    103: "The Flight Across the Ice and the Yellow Submarine",
    104: "A Moment of Courage and the Red Hair That Ended the War",
    105: '"What Do You Still Have Left?" and the Vow of Two Years',
    106: "The Forty-Eight Seasons of Rusukaina and the Breath of Intent",
    107: "The Flowing Sakura and Internal Destruction",
}

def clean_encoding(text):
    text = text.replace("â€™", "'").replace("â€œ", '"').replace("â€", '"').replace("â€”", "—").replace("â€¦", "...")
    return text

def apply_specific_edits(chapter_num, text):
    # 85: yesterday -> a few days ago
    if chapter_num == 85:
        text = text.replace("I punched one of them in the face at Sabaody yesterday.", "I punched one of them in the face at Sabaody a few days ago.")
    
    # 87: M-Straw Hat?! -> Straw Hat?!
    if chapter_num == 87:
        text = text.replace('"M-Straw Hat?!"', '"Straw Hat?!"')
    
    # 89: devours -> devoured
    if chapter_num == 89:
        text = text.replace("While Luffy devours", "While Luffy devoured")
    
    # 90: Inazuma snipping
    if chapter_num == 90:
        text = text.replace("snipping the Seastone locks of both cells with two swift clicks of his giant shears", 
                            "snipping the stone wall mounts anchoring their Seastone chains with two swift clicks of his giant shears")
    
    # 91: 3 sentences transition at end
    if chapter_num == 91:
        old_end = '"Ten seconds," Luffy grinned, his eyes burning with an unshakeable, terrifying fire, "is more than enough time to punch his face in!"'
        new_end = old_end + "\n\nMr. 3 unleashed a torrent of boiling wax, encasing Luffy's fists in spiked gauntlets hard as tempered naval steel. Luffy launched himself straight into the skull-faced maw of the Venom Demon, slamming an internal-destruction shockwave directly into Magellan's jaw that shattered stone and venom alike. The brutal impact bought the precious minutes Jinbe and Crocodile needed out on the waves to storm and commandeer the Marine battleship."
        if old_end in text and "commandeer the Marine battleship" not in text:
            text = text.replace(old_end, new_end)
    
    # 100: Hissatsu: Hiken! -> Hiken!
    if chapter_num == 100:
        text = text.replace('"*Hissatsu: Hiken!*"', '"*Hiken!*"')
    
    # 103: Law calling Luffy his captain + Bepo Polar Tang
    if chapter_num == 103:
        target = '"He may be an obstinate fool, but he’s my crew\'s sworn ally," Law replied coldly, though his eyes darted to Luffy\'s motionless form with unmistakable urgency. "And as a doctor, I refuse to let an interesting patient die on my watch. Move! Get him into the operating bay before his heart stops completely!"'
        target_alt = '"He may be an obstinate fool, but he\'s my crew\'s sworn ally," Law replied coldly, though his eyes darted to Luffy\'s motionless form with unmistakable urgency. "And as a doctor, I refuse to let an interesting patient die on my watch. Move! Get him into the operating bay before his heart stops completely!"'
        replacement = '"He may be an obstinate fool, but he\'s my captain," Law replied coldly, though his eyes darted to Luffy\'s motionless form with unmistakable urgency. Following Kuma\'s scattering of their crew on Sabaody, Law had rendezvoused with Bepo, Penguin, and Shachi at their hidden submarine berth, navigating the Polar Tang through the deep subterranean currents to intercept the war. "And as a doctor, I refuse to let an interesting patient die on my watch. Move! Get him into the operating bay before his heart stops completely!"'
        if target in text:
            text = text.replace(target, replacement)
        elif target_alt in text:
            text = text.replace(target_alt, replacement)
        else:
            # fallback pattern match
            text = re.sub(r'"He may be an obstinate fool, but he[\'’]s my crew[\'’]s sworn ally," Law replied coldly, though his eyes darted to Luffy[\'’]s motionless form with unmistakable urgency\.\s*"And as a doctor',
                          '"He may be an obstinate fool, but he\'s my captain," Law replied coldly, though his eyes darted to Luffy\'s motionless form with unmistakable urgency. Following Kuma\'s scattering of their crew on Sabaody, Law had rendezvoused with Bepo, Penguin, and Shachi at their hidden submarine berth, navigating the Polar Tang through the deep subterranean currents to intercept the war. "And as a doctor',
                          text)
    
    # 104: remove weathered straw hat from Shanks
    if chapter_num == 104:
        text = text.replace("Crimson hair drifted in the smoke, a weathered straw hat dangling from his hip, and three jagged scars crossed his left eye.",
                            "Crimson hair drifted in the smoke, and three jagged scars crossed his left eye.")
    
    # 105: Add Chopper, Robin, Brook to finger count
    if chapter_num == 105:
        old_count = '"Zoro..." Luffy whispered, his voice trembling like a frightened child\'s.\n\nHe counted a finger down.\n\n"Nami..."\n\nAnother finger folded.\n\n"Usopp..."\n\n"Sanji..."\n\n"Law..."\n\n"Franky..."'
        new_count = '"Zoro..." Luffy whispered, his voice trembling like a frightened child\'s.\n\nHe counted a finger down.\n\n"Nami..."\n\nAnother finger folded.\n\n"Usopp..."\n\n"Sanji..."\n\n"Chopper..."\n\n"Robin..."\n\n"Franky..."\n\n"Brook..."\n\n"Law..."'
        if old_count in text:
            text = text.replace(old_count, new_count)
        else:
            # try with alternate quotes/spacing
            text = re.sub(r'"Zoro\.\.\."\s*Luffy whispered[^\n]*\n+He counted a finger down\.\n+"Nami\.\.\."\n+Another finger folded\.\n+"Usopp\.\.\."\n+"Sanji\.\.\."\n+"Law\.\.\."\n+"Franky\.\.\."',
                          new_count, text)
    
    # 106: his Vivre Card fragment -> Rayleigh's Vivre Card fragment
    if chapter_num == 106:
        text = text.replace("placing his Vivre Card fragment beneath the brim", "placing Rayleigh's Vivre Card fragment beneath the brim")
    
    # 112: Grove 17 -> Grove 42, Shakky tally includes Robin, Chopper, Brook
    if chapter_num == 112:
        text = text.replace("Grove 17", "Grove 42")
        old_shakky = '"All seven of them have arrived on the archipelago," Shakky said, checking a handwritten tally sheet on the wood. "Trafalgar Law’s submarine docked at Grove 44 this morning, and the fishman knight Jinbe sent word that he is awaiting them beneath the ocean surface near the reef gates."'
        old_shakky_alt = '"All seven of them have arrived on the archipelago," Shakky said, checking a handwritten tally sheet on the wood. "Trafalgar Law\'s submarine docked at Grove 44 this morning, and the fishman knight Jinbe sent word that he is awaiting them beneath the ocean surface near the reef gates."'
        new_shakky = '"All ten of them have arrived on the archipelago," Shakky said, checking a handwritten tally sheet on the wood. "Nico Robin slipped past the government spies, little Chopper arrived from the South Blue, and the singing skeleton Brook just concluded his final concert in Grove 33. Trafalgar Law\'s submarine docked at Grove 44 this morning, and the fishman knight Jinbe sent word that he is awaiting them beneath the ocean surface near the reef gates."'
        if old_shakky in text:
            text = text.replace(old_shakky, new_shakky)
        elif old_shakky_alt in text:
            text = text.replace(old_shakky_alt, new_shakky)
    
    # 114: rubber-brain -> iron-skull
    if chapter_num == 114:
        text = text.replace("Out of the way, rubber-brain!", "Out of the way, iron-skull!")
    
    # 115: Robin, Chopper, Brook on deck
    if chapter_num == 115:
        text = text.replace("Standing along the rail with wide, tearful grins were Nami, Usopp, and Franky.",
                            "Standing along the rail with wide, tearful grins were Nami, Usopp, Chopper, Robin, Franky, and Brook.")
    
    # 120: plant his bare feet -> planted his bare feet
    if chapter_num == 120:
        text = text.replace("Luffy plant his bare feet", "Luffy planted his bare feet")
    
    # 125: Law Warlord SAD infiltration sentence
    if chapter_num == 125:
        old_p = '"Then we have a shared objective," Law said. "I have developed a plan to pull down one of the Four Emperors. If we dismantle their criminal supply line here on Punk Hazard, we will trigger a chain reaction that will shatter the New World underground."'
        new_p = old_p + ' During the two-year timeskip, Law had secured the Warlord title specifically to gain unfettered access to Caesar Clown\'s research and infiltrate Doflamingo\'s SAD manufacturing network for their joint New World campaign.'
        if old_p in text and "infiltrate Doflamingo's SAD" not in text:
            text = text.replace(old_p, new_p)
    
    # 136: GET YOUR FILTHY BOOT OFF MY ALLY! -> CREWMATE!
    if chapter_num == 136:
        text = text.replace("GET YOUR FILTHY BOOT OFF MY ALLY!", "GET YOUR FILTHY BOOT OFF MY CREWMATE!")
    
    # 149: Chopper and Brook on Zunesha cliff and leap
    if chapter_num == 149:
        text = text.replace("Luffy, Nami, and Usopp stood on the cliffside beside Pekoms",
                            "Luffy, Nami, Usopp, Chopper, and Brook stood on the cliffside beside Pekoms")
        text = text.replace("wrapping his arms around Nami, Usopp, Carrot, and Pekoms in a single, unyielding brawler's bear hug.",
                            "wrapping his arms around Nami, Usopp, Chopper, Brook, Carrot, and Pekoms in a single, unyielding brawler's bear hug.")
    
    # 152: ever dared attempted -> ever dared attempt
    if chapter_num == 152:
        text = text.replace("ever dared attempted", "ever dared attempt")
    
    # 161: Brook and Pedro returning with Poneglyph rubbings
    if chapter_num == 161:
        target = "On the southern shore of Whole Cake Island, the Thousand Sunny was already unfurling its main sails."
        addition = "Brook leaped aboard the Sunny with his violin case slung over his back, safely delivering the crisp rubbings of Big Mom's Road Poneglyph he had stolen from the treasure vault. Beside him, Pedro stood vigil at the railing with a quiet, resolute nod, ready to pay whatever price necessary so the dawn of the world could sail forward.\n\n" + target
        if target in text and "stolen from the treasure vault" not in text:
            text = text.replace(target, addition)
    
    # 165: Honoring Pedro's sacrifice
    if chapter_num == 165:
        target = "Franky pulled the master lever on the steering console."
        pedro_honor = "Carrot and Nami wept bitter tears into the wind, honoring Pedro's selfless sacrifice—the noble jaguar mink having detonated his own dynamite to shatter Perospero's candy trap and ensure the crew's flight from Cacao Island. Jinbe stood resolute on the rear guard alongside the Sun Pirates to buy them time, his vow echoing over the waves: 'I will survive! We shall meet again in the land of Wano!'\n\n" + target
        if target in text and "honoring Pedro's selfless sacrifice" not in text:
            text = text.replace(target, pedro_honor)
    
    # 167: Robin, Chopper, Brook in campfire reunion
    if chapter_num == 167:
        text = text.replace("Reunited around a small campfire beneath a pine canopy were Luffy, Zoro, Nami, Sanji, Franky, Trafalgar Law, Kin'emon, and Kanjuro.",
                            "Reunited around a small campfire beneath a pine canopy were Luffy, Zoro, Nami, Usopp, Sanji, Chopper, Robin, Franky, Brook, Trafalgar Law, Kin'emon, and Kanjuro.")
    
    # 175: Full crew roster at Port Tokage
    if chapter_num == 175:
        old_lineup = "Standing along the gunwale, weapons drawn, smiling through the gale, were the Straw Hat Pirates: Zoro with his three blades, Sanji with his cigarette lit under a cupped hand, Nami twirling her Sorcery Clima-Tact, Usopp locking his goggles into place, Franky flexing his armored forearms, and Trafalgar Law leaning casually against Kikoku."
        new_lineup = "Standing along the gunwale, weapons drawn, smiling through the gale, were the Straw Hat Pirates: Zoro with his three blades, Sanji with his cigarette lit under a cupped hand, Nami twirling her Sorcery Clima-Tact, Usopp locking his goggles into place, Chopper holding his rumble sphere, Robin crossing her arms, Franky flexing his armored forearms, Brook drawing his soul-cane sword, and Trafalgar Law leaning casually against Kikoku."
        if old_lineup in text:
            text = text.replace(old_lineup, new_lineup)
        
        old_nine = "On the deck of the Thousand Sunny, all nine Straw Hats stood assembled in their final, unbreakable glory:\n\nLuffy, Zoro, Nami, Usopp, Sanji, Law, Franky, Jinbe, and Yamato.\n\nNine warriors. Zero Devil Fruits. A crew forged purely of biological iron, unyielding Haki, and unbreakable human willpower."
        new_assembled = "On the deck of the Thousand Sunny, the Straw Hats stood assembled in their full, unbreakable glory:\n\nLuffy, Zoro, Nami, Usopp, Sanji, Chopper, Robin, Franky, Brook, Law, Jinbe, and Yamato.\n\nA crew bound by sovereign willpower, biological iron, unyielding Haki, and unbreakable human dreams."
        if old_nine in text:
            text = text.replace(old_nine, new_assembled)
        else:
            text = re.sub(r'On the deck of the Thousand Sunny, all nine Straw Hats stood assembled[^\n]*\n+Luffy, Zoro[^\n]*\n+Nine warriors\. Zero Devil Fruits[^\n]*',
                          new_assembled, text)
    
    # 176: Zoro drew Shusui -> Enma
    if chapter_num == 176:
        text = text.replace("Zoro drew Shusui", "Zoro drew Enma")
    
    # 177: Live floor phalanx with Robin, Chopper, Brook
    if chapter_num == 177:
        old_phalanx = "Jinbe settled into his low Fishman Karate stance; Franky flexed his iron chrome forearms; Trafalgar Law rested Kikoku against his shoulder with a cold smirk; Nami charged her weather staff with golden sparks; and Usopp pulled back the band of his Kuro Kabuto with steady, unblinking sniper focus.\n\nNine warriors. Zero Devil Fruits. An armada of human will forged in ten years of iron conditioning."
        new_phalanx = "Chopper lowered his medical pack and stood ready in Heavy Point; Robin crossed her arms in silent concentration; Brook drew his freezing Soul Solid; Jinbe settled into his low Fishman Karate stance; Franky flexed his iron chrome forearms; Trafalgar Law rested Kikoku against his shoulder with a cold smirk; Nami charged her weather staff with golden sparks; and Usopp pulled back the band of his Kuro Kabuto with steady, unblinking sniper focus.\n\nThe Straw Hat Pirates stood united, an impenetrable phalanx of sovereign willpower and unyielding Haki ready to conquer the Onigashima raid."
        if old_phalanx in text:
            text = text.replace(old_phalanx, new_phalanx)
    
    # 180: Zoro smirks -> Zoro smirked
    if chapter_num == 180:
        text = text.replace("Zoro smirks", "Zoro smirked")
    
    # 181: and the black blade Shusui -> and the cursed blade Enma
    if chapter_num == 181:
        text = text.replace("and the black blade Shusui", "and the cursed blade Enma")
    
    # 189: Wano banquet
    if chapter_num == 189:
        text = text.replace('"TO THE NINE STRAW HATS!"', '"TO OUR NEW CREWMATE!"')
        # add Robin, Chopper, Brook celebrating
        old_toast = 'Yamato’s amber eyes filled with joyful tears. She threw her head back, draining the wooden mug in a single, roaring draught, and clinked cups with Zoro and Sanji.'
        old_toast_alt = 'Yamato\'s amber eyes filled with joyful tears. She threw her head back, draining the wooden mug in a single, roaring draught, and clinked cups with Zoro and Sanji.'
        new_toast = 'Yamato\'s amber eyes filled with joyful tears. She threw her head back, draining the wooden mug in a single, roaring draught, and clinked cups with Zoro, Sanji, Chopper, Robin, and Brook as music echoed through the palace.'
        if old_toast in text:
            text = text.replace(old_toast, new_toast)
        elif old_toast_alt in text:
            text = text.replace(old_toast_alt, new_toast)
    
    # 191: with Enma and Shusui -> with Enma and Wado Ichimonji
    if chapter_num == 191:
        text = text.replace("with Enma and Shusui", "with Enma and Wado Ichimonji")
    
    # 193: circular dias -> circular dais
    if chapter_num == 193:
        text = text.replace("circular dias", "circular dais")
    
    # 197: and drew Shusui -> and drew Enma
    if chapter_num == 197:
        text = text.replace("and drew Shusui", "and drew Enma")
    
    # 199: Storming Mariejois + full crew
    if chapter_num == 199:
        old_intro = "The ancient crimes of the World Government had been brought into the light of day.\n\nThe Empty Throne of Mariejois had fallen, its false gods stripped of their crowns by the united will of a liberated world."
        new_intro = "The ancient crimes of the World Government had been brought into the light of day. In the weeks following the fall of Marshall D. Teach upon the shores of Laugh Tale, the united alliance had marched upon the holy land of Mariejois. Alongside Monkey D. Dragon, Sabo, and the Revolutionary army, they breached the Pangaea Castle, toppled the Empty Throne, and cast down the shadow of the Five Elders into the dust of history. Now, the final hour had arrived beneath the red stone ridge."
        if old_intro in text:
            text = text.replace(old_intro, new_intro)
        
        text = text.replace("He looked at Zoro, at Nami, at Usopp, at Sanji, at Law, at Franky, at Jinbe, and at Yamato.",
                            "He looked at Zoro, at Nami, at Usopp, at Sanji, at Chopper, at Robin, at Franky, at Brook, at Law, at Jinbe, and at Yamato.")
    
    # 200: Shanks cup from Red Force + full crew
    if chapter_num == 200:
        old_crew_lawn = "Law nodded with quiet respect; Franky struck his chrome pose; Jinbe laughed warmly from the helm; and Yamato swung her kanabo with a joyous cry.\n\nNine souls. Zero Devil Fruits. One shared, immortal dream."
        new_crew_lawn = "Chopper cheered from the doctor's clinic; Robin smiled as she cataloged the true history; Brook played a sweeping victory chord on his violin; Law nodded with quiet respect; Franky struck his chrome pose; Jinbe laughed warmly from the helm; and Yamato swung her kanabo with a joyous cry.\n\nTwelve souls. One shared, immortal dream."
        if old_crew_lawn in text:
            text = text.replace(old_crew_lawn, new_crew_lawn)
        else:
            text = re.sub(r'Law nodded with quiet respect; Franky struck his chrome pose; Jinbe laughed[^\n]*\n+Nine souls\. Zero Devil Fruits\. One shared, immortal dream\.',
                          new_crew_lawn, text)
        
        # Shanks sentence
        shanks_sentence = "Across the turquoise swells of the newborn All Blue, Red-Haired Shanks stood at the forecastle of the Red Force, raising a heavy lacquer cup of sake across the water with a broad, knowing smile—acknowledging without words that the boy from Windmill Village had truly surpassed him.\n\n"
        if "Red-Haired Shanks stood at the forecastle of the Red Force" not in text:
            target_shanks = "Monkey D. Luffy turned his face back toward the vast, uncharted horizon where the sun met the borderless sea."
            text = text.replace(target_shanks, shanks_sentence + target_shanks)

    return text

def replace_banned_words(text):
    # Context-specific replacements for "massive"
    replacements = [
        ("massive carnivorous plant", "giant carnivorous plant"),
        ("massive pirate galleon", "heavy pirate galleon"),
        ("giant’s massive blubber", "giant’s thick blubber"),
        ("giant's massive blubber", "giant's thick blubber"),
        ("lure the massive vessel away", "lure the towering vessel away"),
        ("A massive inland sea", "A broad inland sea"),
        ("a massive inland sea", "a broad inland sea"),
        ("massive sake saucers", "heavy sake saucers"),
        ("massive feline frame", "scarred feline frame"),
        ("massive sword, Pretzel", "broad greatsword, Pretzel"),
        ("massive, starving mouthfuls", "greedy, starving mouthfuls"),
        ("her massive frame", "her towering frame"),
        ("her massive hands", "her broad hands"),
        ("his massive leather gauntlet", "his scarred leather gauntlet"),
        ("massive leather gauntlet", "scarred leather gauntlet"),
        ("massive electromagnetic railgun", "towering electromagnetic railgun"),
        ("massive stone sea walls", "towering stone sea walls"),
        ("massive tankard", "barrel-sized tankard"),
        ("creature’s massive head", "creature’s giant head"),
        ("creature's massive head", "creature's giant head"),
        ("massive, black-iron spiked club", "heavy, black-iron spiked club"),
        ("massive outer stone wall", "towering outer stone wall"),
        ("shattering into massive blocks", "shattering into heavy blocks"),
        ("his massive chest strapped", "his broad chest strapped"),
        ("back of a massive, mangy white lion", "back of a giant, mangy white lion"),
        ("dropping his massive, padded frame", "dropping his heavy, padded frame"),
        ("with a massive canvas rucksack", "with a heavy canvas rucksack"),
        ("He took a massive breath", "He took a deep breath"),
        ("beneath its massive forelegs", "beneath its heavy forelegs"),
        ("In his massive webbed hands", "In his broad webbed hands"),
        ("on a massive smoke-belching motorcycle", "on a heavy smoke-belching motorcycle"),
        ("base of the massive mountain", "base of the towering mountain"),
        ("four massive, cylindrical plateaus", "four towering, cylindrical plateaus"),
        ("a massive helmet with bull horns", "a heavy helmet with bull horns"),
        ("took a massive bite out of the ship's mahogany railing", "took an enormous bite out of the ship's mahogany railing"),
        ("mother's massive paws", "mother's heavy paws"),
        ("mother’s massive paws", "mother’s heavy paws"),
        ("flattened into a massive parapet", "flattened into a broad parapet"),
        ("snapping its massive jaws", "snapping its giant jaws"),
        ("inhaling a massive mouthful of water", "inhaling a huge mouthful of water"),
        ("flexing his massive cyborg forearms", "flexing his broad cyborg forearms"),
        ("Guarding the massive arched gateway", "Guarding the towering arched gateway"),
        ("in a massive horizontal circle", "in a wide horizontal circle"),
        ("Clenched in his massive right hand", "Clenched in his broad right hand"),
        ("reached down with his massive hand", "reached down with his broad hand"),
        ("opened its massive fanged maw", "opened its giant fanged maw"),
        ("the ship's massive wooden helm", "the ship's heavy wooden helm"),
        ("the ship’s massive wooden helm", "the ship’s heavy wooden helm"),
        ("his massive bare fists", "his broad bare fists"),
        ("in his massive calloused hands", "in his broad calloused hands"),
        ("his massive hands gripped", "his broad hands gripped"),
        ("his massive fists clenched", "his heavy fists clenched"),
        ("crossed his massive fists", "crossed his heavy fists"),
        ("His massive bisento", "His heavy bisento"),
        ("his massive bisento", "his heavy bisento"),
        ("Jinbe’s massive frame", "Jinbe’s broad frame"),
        ("Jinbe's massive frame", "Jinbe's broad frame"),
        ("beneath his massive shoulder", "beneath his broad shoulder"),
        ("its massive chest", "its broad chest"),
        ("The dragon’s massive skull", "The dragon’s giant skull"),
        ("The dragon's massive skull", "The dragon's giant skull"),
        ("massive stone wall", "towering stone wall"),
        ("massive iron gates", "towering iron gates"),
        ("massive wooden gates", "heavy wooden gates"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    
    # Catch any remaining "massive"
    text = re.sub(r'\bMassive\b', 'Heavy', text)
    text = re.sub(r'\bmassive\b', 'heavy', text)

    # Catch any "colossal"
    text = re.sub(r'\bColossal\b', 'Towering', text)
    text = re.sub(r'\bcolossal\b', 'towering', text)

    return text

def ensure_header(chapter_num, text):
    lines = text.splitlines()
    # find title
    if chapter_num in TITLES_108_200:
        title = TITLES_108_200[chapter_num]
    elif chapter_num in TITLES_27_107:
        title = TITLES_27_107[chapter_num]
    else:
        # chapters 1 to 26
        # if existing line 1 has # Chapter X: Title, keep that title
        if lines and re.match(r'^# Chapter \d+:\s*(.*)', lines[0]):
            m = re.match(r'^# Chapter \d+:\s*(.*)', lines[0])
            title = m.group(1).strip()
        else:
            title = "Unknown"
    
    expected_header = f"# Chapter {chapter_num}: {title}"
    
    # If first non-empty line starts with # Chapter or CHAPTER
    # strip existing header lines
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if i == 0 and re.match(r'^(#\s*)?Chapter\s+\d+[:\s]', line, re.I):
            i += 1
            continue
        if i < 3 and re.match(r'^=+$', line):
            i += 1
            continue
        if i < 3 and re.match(r'^CHAPTER \d+$', line, re.I):
            i += 1
            continue
        new_lines.append(lines[i])
        i += 1
    
    # strip leading empty lines
    while new_lines and not new_lines[0].strip():
        new_lines.pop(0)
    
    result = expected_header + "\n\n" + "\n".join(new_lines)
    return result

def main():
    print("Beginning manuscript processing...")
    for i in range(1, 201):
        filename = f"chapter_{i:03d}.txt"
        filepath = os.path.join(CHAPTERS_DIR, filename)
        if not os.path.exists(filepath):
            print(f"ERROR: {filepath} missing!")
            continue
        
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
        
        content = clean_encoding(content)
        content = apply_specific_edits(i, content)
        content = replace_banned_words(content)
        content = ensure_header(i, content)
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
            
    print("Finished processing all 200 chapters!")

if __name__ == "__main__":
    main()
