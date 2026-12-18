from pathlib import Path

ROOT = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
CH_DIR = ROOT / "chapters"


def read_ch(n: int) -> str:
    return (CH_DIR / f"chapter_{n:03d}.md").read_text(encoding="utf-8")


def write_ch(n: int, txt: str) -> None:
    (CH_DIR / f"chapter_{n:03d}.md").write_text(txt.strip() + "\n", encoding="utf-8")


def replace_exact(n: int, old: str, new: str) -> None:
    txt = read_ch(n)
    if old not in txt:
        raise ValueError(f"Ch {n:03d}: target not found -> {old[:80]!r}")
    write_ch(n, txt.replace(old, new))


def polish_193_210():
    # Ch 193 & 194 already applied; guard against double-run
    if "As Azazel turned back to his hovering holographic displays" not in read_ch(193):
        p193 = [p.strip() for p in read_ch(193).split("\n\n") if p.strip()]
        ch193_head = "\n\n".join(p193[:19])
        ch193_tail = """As Azazel turned back to his hovering holographic displays, gesturing toward Lord Ajuka Beelzebub's box to credit the Keter Formula pocket-dimension engine, the cheering inside Lilith's dome deepened into an excited hum. Every quadrant would run in parallel inside isolated, self-repairing battlefields tailored to mythological terrain.

Up in the Phenex VIP box, Ravel swiped across her alchemical data tablet, expanding the confirmed match telemetry and verifying every registration seal from the tournament committee.

"Our official roster is locked without a single variance," Ravel reported, her blue eyes gleaming with professional pride. "King Riser Phenex, Queen Yubelluna, Knights Karlamine and Siris, Rooks Isla and Xuelan, Bishops Ravel and Mihae, and our eight Pawns. All sixteen pieces cleared biometric inspection on the first pass."

Karlamine leaned forward, a fierce smile touching her lips as she polished the crossguard of *Solar Edge*. "To think we will be crossing blades with Olympian champions, Valkyrie captains, and ancient Dragon Kings on an open stage. Every hour in the caldera foundry has led to this."

Siris laughed softly, resting one forearm across her meteoric greatsword. "Let them bring their legendary heroes and demigods. When they strike our shield line and feel our King's solar authority, they will realize House Phenex is not here to make up the numbers."

"We will not merely cross blades, Karlamine, Siris," Riser said, his baritone calm and carrying quiet sovereign certainty as the amphitheater lights shifted into quadrant projections. "We will demonstrate to every pantheon that House Phenex stands at the apex of creation—not by decree, but by proof." """
        write_ch(193, ch193_head + "\n\n" + ch193_tail.strip())

    p194 = [p.strip() for p in read_ch(194).split("\n\n") if p.strip()]
    if p194[15].startswith('"Review the terrain telemetry'):
        reordered_194 = p194[:14] + p194[17:26] + p194[14:17] + p194[26:]
        write_ch(194, "\n\n".join(reordered_194))

    # Ch 197: Fix P18 premature launch so Karlamine steps forward/draws sword once, then Spartans advance/Olympus reacts, then Karlamine charges once
    replace_exact(
        197,
        '"By your command, my King," Karlamine replied, her lips curving into a sharp, confident smile as she blurred into high-speed motion across the marble floor.',
        '"By your command, my King," Karlamine replied, a sharp smile touching her lips as she took her forward mark at the edge of the portico steps, *Solar Edge* humming softly in her grip.'
    )
    replace_exact(
        197,
        "The atmospheric temperature on the Thermopylae Basin plateau rose steadily under the bright Mediterranean sun, but within the ranks of Team Sol Phenex, there was zero restlessness.\n\nRiser stood at the center of the marble portico, his fifteen retainers fanning out into their assigned tactical crescent. Isla and Xuelan anchored the forward breach, their heavy shields and cestus resting ready; Burent and Marion climbed to the high colonnade to establish sightlines; Shuriya coiled her cinder-chains across her shoulders; while Karlamine and Siris held the left flank with predatory poise.",
        "Behind her on the raised portico, Team Sol Phenex held their assigned tactical crescent beneath the bright Mediterranean sun. Isla and Xuelan anchored the forward breach, their heavy shields and cestus resting ready; Burent and Marion climbed to the high colonnade to establish sightlines; Shuriya coiled her cinder-chains across her shoulders; while Siris stepped smoothly up to hold the left flank beside her fellow Knight."
    )

    # Ch 201: Trim tacked-on locker-room paragraph (P34-P35) and close cleanly on the staging pavilion after "For the Phoenix King!"
    p201 = [p.strip() for p in read_ch(201).split("\n\n") if p.strip()]
    # P33 is "For the Phoenix King!"..., P34 is "In the corner of the locker room...", P35 is "The afternoon sun..."
    ch201_body = "\n\n".join(p201[:-2])
    ch201_close = (
        "Beside the weapons rack, Karlamine slid *Solar Edge* smoothly back into its scabbard while Siris checked the bronze-scored flat of her greatsword, "
        "both Knights nodding toward Burent with quiet professional pride. Outside the pavilion arches, the afternoon sun dipped below the marble spires of the arena, "
        "casting long golden shadows across the stone floor as Team Sol Phenex settled in to await their second-round draw."
    )
    write_ch(201, ch201_body + "\n\n" + ch201_close)

    # Ch 204: Remove tacked-on preparation-hall Sona/Ravel/Frost-Giant block (P28-P34) which also contradicted Ch 205 (Team Tiamat)
    p204 = [p.strip() for p in read_ch(204).split("\n\n") if p.strip()]
    # Keep P0..P27 (through "The quarterfinals beckoned, and the world was beginning to understand that the fire of House Phenex was truly immortal.")
    # Add a crisp closing beat in the competitor tunnel / stadium so word count stays >= 1000 without jumping to Sona or Frost Giants
    ch204_head = "\n\n".join(p204[:28])
    ch204_close = (
        "Down the long stone archway leading toward the private recovery suites, Riser paused briefly to glance back at the sunlit desert gate before it sealed behind them. "
        "Two mythological champions—Olympian bronze and Vedic sacrificial fire—had tested their blades against his hearth and found it unyielding. "
        "Ahead waited the quarterfinal brackets, where far older beasts and rival sovereigns were already sharpening their claws. "
        "Riser stepped into the cool shadow of the tunnel, his fifteen retainers falling smoothly into stride behind him as the stadium's cheers rolled softly through the stone overhead."
    )
    write_ch(204, ch204_head + "\n\n" + ch204_close)

    # Ch 205: Fix Yubelluna's 'dark violet eyes' -> 'violet eyes'
    replace_exact(205, "Yubelluna stepped forward, her dark violet eyes glittering", "Yubelluna stepped forward, her violet eyes glittering")


def polish_wider_recaps():
    # Ch 43: Smooth P19-P20 transition so Riser doesn't contradict sitting in pavilion then walking down steps
    replace_exact(
        43,
        "They moved out in perfect tactical dispersed order, leaving Riser alone with Ravel beneath the pavilion roof, waiting for the opening bell of the Underworld.\n\n\nRiser walked down the stone stairs of the athletic pavilion, his boots clicking softly on the artificial gravel.",
        "They moved out in perfect tactical dispersed order, leaving Riser alone with Ravel beneath the pavilion roof. Restless for fresh air before the opening bell sounded, Riser rose and walked down the stone stairs of the athletic pavilion, his boots clicking softly on the artificial gravel."
    )

    # Ch 59: Move Sirzechs/Zeoticus VIP reaction (P21-P22) after Riser's final departure to Rias, removing premature first teleport (P18-P20)
    p59 = [p.strip() for p in read_ch(59).split("\n\n") if p.strip()]
    # P18="A brilliant golden magic circle...", P19="As the golden pillar...", P20="With a final flash...", P21="In the royal box...", P22="Zeoticus..."
    # P23="For two years..." -> P30="The golden light flared..."
    # Keep P0..P17, place P18 (golden circle expands beneath their boots), then P23..P30 (Rias speaks to Riser at the edge of the circle and Riser departs ONCE), then P21..P22 (Sirzechs & Zeoticus in the royal box after they vanish)!
    new_59 = p59[:19] + p59[23:31] + p59[21:23]
    write_ch(59, "\n\n".join(new_59))

    # Ch 87: Move morning veranda & Asia greenhouse (P19-P30) BEFORE Karlamine announces Rias's arrival (P14-P18)
    p87 = [p.strip() for p in read_ch(87).split("\n\n") if p.strip()]
    # P0..P13 = up to "Now we wait for the beast to step inside."
    # P14..P18 = Karlamine announces lone figure (Rias) at gate -> "Let her enter"
    # P19..P30 = Morning veranda reflection + Asia in greenhouse "Before descending to meet Rias" (actually replace "Before descending to meet Rias" with "After checking the veranda, Riser walked along...")
    veranda_asia = p87[19:31]
    veranda_asia[4] = veranda_asia[4].replace(
        "Before descending to meet Rias, Riser walked along the covered stone breezeway",
        "Following the ridge inspection, Riser walked along the covered stone breezeway"
    )
    veranda_asia[-1] = "He turned back toward the main villa, his spirit anchored by the quiet innocence he was sworn to protect—just as Karlamine stepped onto the gravel path ahead of him with an unexpected report."
    rias_arrival = p87[14:19]
    write_ch(87, "\n\n".join(p87[:14] + veranda_asia + rias_arrival))

    # Ch 89: Riser already rose in P13; fix P17 double-rising
    replace_exact(
        89,
        '"An ambitious deployment for two young peerages," Riser remarked, rising from his armchair to see her to the door.',
        '"An ambitious deployment for two young peerages," Riser remarked, stepping beside her toward the parlor door.'
    )

    # Ch 96: Merge duplicate Odin eye-lock (P17-P19 vs P29-P30) into single clean sequence
    p96 = [p.strip() for p in read_ch(96).split("\n\n") if p.strip()]
    # Keep P0..P16 (through Riser analyzing Odin's immense divine weight), then insert Odin/Rossweisse comedy (P21-P28), then Odin's eye-lock once (P17-P19 + P29-P30 merged)!
    ch96_new = p96[:17] + p96[21:29] + [
        p96[17],
        p96[18],
        p96[19],
        p96[30],
    ]
    write_ch(96, "\n\n".join(ch96_new))

    # Ch 97: Move Odin/Azazel/Rias/Akeno banter (P24-P31) BEFORE Riser detects the temperature drop (P18-P23 + P32-P36)
    p97 = [p.strip() for p in read_ch(97).split("\n\n") if p.strip()]
    # P0..P17 = up to Grayfia uncapping pen
    # P18..P23 = Riser detects temperature drop -> "Winter has arrived"
    # P24..P31 = Odin booming laughter / Azazel / Sirzechs / Rias / Akeno watching Riser
    # P32..P36 = Riser's posture rigidified -> "Look at the Allfather"
    # Reorder: P0..P17 + P24..P31 + P18..P20 (removing duplicate P32-33) + P34..P36 + P23!
    ch97_new = p97[:18] + p97[24:32] + p97[18:21] + p97[34:37] + [p97[23]]
    write_ch(97, "\n\n".join(ch97_new))

    # Ch 105: Merge duplicated War-Ember Domain / 6 obelisks / First squad engage & Execute into one linear sequence (>= 1,000 words)
    p105 = [p.strip() for p in read_ch(105).split("\n\n") if p.strip()]
    # P0..P23 = up to golems hissing inside domain
    # P24 = "First squad, engage!"
    # P26..P37 = repeats domain activation + 6 obelisks + Ravel telemetry + Sona whisper + Loki scream + "Execute."
    # Keep P0..P23, merge Ravel telemetry + Sona whisper + Loki scream cleanly, end on Karlamine's "First squad, Execute."
    ch105_head = "\n\n".join(p105[:24])
    ch105_tail = "\n\n".join([
        p105[29],  # Ravel slate lights up
        p105[30],  # Domain telemetry confirmed! 94%
        p105[31],  # Karlamine, Siris, Isla, Xuelan stances
        p105[32],  # Boots gripped floor
        p105[33],  # Sona whisper
        p105[34],  # Twelve frost-golems and three remaining wolves hesitated
        p105[35],  # Suppression field
        p105[36],  # Loki screaming
        "Karlamine leveled the tip of *Solar Edge* toward the hesitating beasts, her grey eyes cold and steady beneath the golden light.\n\n\"First squad,\" she ordered cleanly. \"Execute.\"",
    ])
    write_ch(105, ch105_head + "\n\n" + ch105_tail)

    # Ch 122: Remove duplicate canteen/parapet restart in P34-P38 (already knelt with canteen in P30)
    replace_exact(
        122,
        "Isla rested the heavy lower rim of her basalt kite shield against the bridge parapet, looking down at the dented holy steel scattered across the flagstones.",
        "Isla capped her canteen with a crisp snap and rested the lower rim of her basalt kite shield beside her boot, looking down at the dented holy steel scattered across the flagstones."
    )

    # Ch 125: Remove "The capture of Jeanne was executed with ruthless efficiency." recap stutter after capture already happened
    replace_exact(
        125,
        "The capture of Jeanne was executed with ruthless efficiency.\n\nWhile Karlamine and Xuelan secured the prisoner with cold-iron suppression cuffs, Ravel arrived from the secondary command post",
        "Moments after the iron cuffs clicked shut, Ravel arrived from the secondary command post"
    )

    # Ch 141: Remove courtyard scene-reset line P21
    replace_exact(
        141,
        "The courtyard behind the workshop was quiet save for the soft rustle of pine needles in the evening breeze.\n\nRiser walked through the center of the clearing",
        "Stepping forward through the quiet evening breeze, Riser walked across the center of the clearing"
    )

    # Ch 142: Smooth P21 terrace reset after P20
    replace_exact(
        142,
        "On the high observation terrace of the Phenex palace, the silence following Great Red's gaze was heavy with cosmic significance.\n\nRiser stood motionless, feeling the cool mountain wind dry the thin layer of sweat along his spine.",
        "Silence lingered across the high terrace, heavy with the afterimage of the crimson dragon's presence. Riser stood motionless, letting the cool mountain wind dry the thin layer of sweat along his spine."
    )

    # Ch 144: Merge P20-P24 ("Riser stood alone... Assemble the peerage") into P25-P40 cleanly without double "stood alone"
    p144 = [p.strip() for p in read_ch(144).split("\n\n") if p.strip()]
    # P0..P20 = through Vali vanishing & Riser standing alone P20, P21=five slots hummed, P22=Hero Faction moving..., P23=walked toward terrace doors, P24="Assemble the peerage, Ravel"
    # P25="The departure of the White Dragon...", P26="Riser stood alone...", P27=Hero Faction..., P28="Footsteps echoed softly...", P29..end=peerage assembles
    # Keep P0..P21, add P24 ("Assemble the peerage, Ravel"), then P28..end (peerage assembles)! Wait check word count!
    # P22, P23, P25, P26, P27 are ~95 words total; let's check if dropping those keeps Ch 144 >= 1050 (currently 1163 - 95 = ~1068, plenty!)
    ch144_new = p144[:22] + [p144[24]] + p144[28:]
    write_ch(144, "\n\n".join(ch144_new))

    # Ch 160: Smooth P33 terrace reset right after P30-P32
    replace_exact(
        160,
        "Standing upon the high observation terrace of Mount Tartarus, Riser watched the dark volcanic winds sweep across the jagged mountain passes below. Beside him, Karlamine wiped her rapier clean, her eyes fixed on the distant northern horizon.",
        "Turning back toward the stone parapet, Riser watched the dark volcanic winds sweep across the jagged mountain passes below while Karlamine wiped her rapier clean beside him, her grey eyes fixed on the distant northern horizon."
    )

    # Ch 191: Smooth P18-P19 hand-holding/night-deepened reset and P25 repeat
    replace_exact(
        191,
        "Sona's fingers intertwined with his, warm and steady in the autumn chill. Together, they sat in the quiet moonlight, watching the koi swim through the dark, silver-lit pond.\n\nIn the quiet peace of the Kuoh residence, the night deepened into cool, star-filled tranquility.\n\nSona leaned her head gently against Riser's shoulder, her fingers remaining intertwined with his as they watched the pale moonlight filter through the maple leaves.",
        "Sona leaned her head gently against Riser's shoulder, her fingers intertwining warmly with his as they watched the koi glide beneath the pale moonlight filtering through the maple leaves."
    )
    replace_exact(
        191,
        '"You did that, Sona," Riser murmured, gently resting his hand over hers.',
        '"You did that, Sona," Riser murmured, squeezing her fingers lightly.'
    )

    # Ch 232: Merge P16-P17 repeated "golden solder flowed into the seams"
    replace_exact(
        232,
        "The liquid gold fire flowed into the seams between dimensions, acting as an alchemical solder that melted the fractured spatial constants and fused them back together into an unbroken, seamless whole. The non-Euclidean tears vanished; the alien mathematical static was burned away; and the ancient barrier of creation was re-knitted with ten times its original structural density.\n\nThe golden solder flowed into every hairline seam and non-Euclidean tear, its white-hot heat fusing the dimensional constants back into their original, divinely ordained geometry.",
        "The liquid gold fire flowed into every hairline seam and non-Euclidean tear between dimensions, acting as an alchemical solder whose white-hot heat burned away the alien mathematical static and fused the fractured spatial constants back into their original, divinely ordained geometry with ten times its former structural density."
    )


if __name__ == "__main__":
    # polish_193_210() already applied on previous pass
    polish_wider_recaps()
    print("Polished wider V4 recaps successfully!")
