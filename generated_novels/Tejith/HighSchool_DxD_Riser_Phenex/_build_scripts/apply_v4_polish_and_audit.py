import os
import re
from pathlib import Path

ROOT = Path(r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex")
CH_DIR = ROOT / "chapters"


def replace_exact(ch_num: int, old: str, new: str) -> None:
    p = CH_DIR / f"chapter_{ch_num:03d}.md"
    txt = p.read_text(encoding="utf-8")
    if old not in txt:
        raise ValueError(f"Ch {ch_num:03d}: target not found -> {old[:80]!r}")
    p.write_text(txt.replace(old, new), encoding="utf-8")


def apply_chapter_fixes():
    # 1. Banned words & orbs across chapters
    replacements = [
        (55, "Each orb left a trail of vacuum in its wake", "Each sphere left a trail of vacuum in its wake"),
        (58, "would march into the abyss for her lord", "would march into the deepest pit of hell for her lord"),
        (85, "from absolute zero to solar ignition in a fraction of a second", "from absolute zero to solar ignition in the blink of an eye"),
        (101, "crossed fifty yards in a fraction of a second", "crossed fifty yards in a single heartbeat"),
        (124, "a sharp, supersonic crack that tore the dense fog open", "a sharp, whip-like crack that tore the dense fog open"),
        (125, "their shared devotion an unspoken bond forged in the same fire", "their shared devotion a silent bond forged in the same fire"),
        (145, "carrying the sharp scent of ozone and pine resin", "carrying the sharp tang of ionized air and pine resin"),
        (152, "a dark, echoing abyss filled with jagged stalactites", "a dark, echoing chasm filled with jagged stalactites"),
        (167, "a heavy, oppressive scent of ozone, boiling sulfur", "a heavy, oppressive reek of lightning-charred air, boiling sulfur"),
        (168, "Their eyes were not the expressive, intelligent orbs of dragons like Ddraig or Albion", "Their eyes were not the expressive, intelligent eyes of dragons like Ddraig or Albion"),
        (168, "accelerated his momentum to supersonic velocity", "accelerated his momentum past the speed of sound"),
        (171, "an undeniable proof of what a devil could achieve", "an unmistakable proof of what a devil could achieve"),
        (175, "to a dense, ultra-compressed orb of absolute blackness", "to a dense, ultra-compressed sphere of absolute blackness"),
        (176, "dissolved into fine ash in a fraction of a second", "dissolved into fine ash in a single heartbeat"),
        (178, "with a titanic splash that exposed the ocean floor", "with a mountainous splash that exposed the ocean floor"),
        (182, '"By the authority of the Almighty, seal the abyss!"', '"By the authority of the Almighty, seal the pit!"'),
        (182, "crashing over the granite seal in a titanic wave", "crashing over the granite seal in a towering wave"),
        (183, "Its single, star-like golden eye—an orb larger than the grand palace of Lilith", "Its single, star-like golden eye—a blazing disc larger than the grand palace of Lilith"),
        (185, "Down in the abyss two miles below", "Down in the deep trench two miles below"),
        (185, "his Ember-Sight sweeping the dark abyss two miles down", "his Ember-Sight sweeping the dark trench two miles down"),
        (186, "turned their backs upon the sealed abyss", "turned their backs upon the sealed rift"),
        (190, "In that moment, the Four Great Satans of the Underworld", "At that signal, the Four Great Satans of the Underworld"),
        (198, "superheated to three hundred degrees in a fraction of a second", "superheated to three hundred degrees in a single heartbeat"),
        (200, "carrying the undeniable truth that a new sovereign era had begun", "carrying the unmistakable truth that a new sovereign era had begun"),
        (201, "The heavy crossbow discharged with a soft, pneumatic snap.", "The heavy crossbow discharged with a crisp, mechanical snap."),
        (210, "cut through the air with a supersonic shriek", "cut through the air with a deafening shriek"),
        (230, "tumbling into the abyss below", "tumbling into the void below"),
        (230, "It was a bottomless abyss that had devoured countless stars", "It was a bottomless maw that had devoured countless stars"),
        (231, "looked into the abyss of his own past disgrace", "looked into the depths of his own past disgrace"),
        (234, "carrying an undeniable gravitas that silenced the applause", "carrying an unshakeable gravitas that silenced the applause"),
        (237, "and stood unyielding before the abyss", "and stood unyielding before the void"),
    ]
    for ch, old, new in replacements:
        replace_exact(ch, old, new)

    # 2. Reduce excess 'smirk' occurrences (keep only well-spaced ones >= 15 chapters apart: 77, 100, 121, 145(1st), 161, 186, 207, 227)
    smirk_fixes = [
        (99, "with an amused smirk, shaking his head", "with an amused grin, shaking his head"),
        (109, "watched them with an amused smirk", "watched them with an amused grin"),
        (118, "remarked with a faint smirk", "remarked with a faint dry smile"),
        (118, "A faint smirk touched Riser's lips", "A faint grin touched Riser's lips"),
        (132, "with a faint, satisfied smirk", "with a faint, satisfied smile"),
        (136, "offered a faint, dry smirk", "offered a faint, dry smile"),
        (144, "with a cold, challenging smirk", "with a cold, challenging grin"),
        (145, "his smirk twisting into a sharp, predatory snarl", "his grin twisting into a sharp, predatory snarl"),
        (151, "a cruel smirk curling his pale lips", "a cruel grin curling his pale lips"),
        (153, "a faint, genuine smirk touching his lips", "a faint, genuine smile touching his lips"),
        (156, "her lips curving into a rare, quiet smirk", "her lips curving into a rare, quiet smile"),
        (174, "a wicked smirk playing across his rugged face", "a wicked grin playing across his rugged face"),
        (176, "breaking into a rare, approving smirk", "breaking into a rare, approving smile"),
        (197, "eyeing the incoming wall of bronze with a confident smirk", "eyeing the incoming wall of bronze with a confident grin"),
        (197, "a cruel, bloodthirsty smirk spreading across his scarred face", "a cruel, bloodthirsty grin spreading across his scarred face"),
    ]
    for ch, old, new in smirk_fixes:
        # Ch 99 didn't have 'amused smirk' - let's check Ch 99 & 118 & 151 dynamically if needed
        p = CH_DIR / f"chapter_{ch:03d}.md"
        txt = p.read_text(encoding="utf-8")
        if old in txt:
            p.write_text(txt.replace(old, new), encoding="utf-8")

    # Catch any remaining smirks outside the allowed chapters [77, 100, 121, 145, 161, 186, 207, 227]
    keep_smirk = {77, 100, 121, 145, 161, 186, 207, 227}
    for ch in range(1, 238):
        p = CH_DIR / f"chapter_{ch:03d}.md"
        txt = p.read_text(encoding="utf-8")
        if ch not in keep_smirk and re.search(r"\bsmirk", txt, re.I):
            txt = re.sub(r"\bsmirked\b", "grinned", txt)
            txt = re.sub(r"\bsmirking\b", "grinning", txt)
            txt = re.sub(r"\bsmirks\b", "grins", txt)
            txt = re.sub(r"\bsmirk\b", "grin", txt)
            p.write_text(txt, encoding="utf-8")
        elif ch in keep_smirk:
            # ensure max 1 smirk in kept chapters
            matches = list(re.finditer(r"\bsmirk(s|ed|ing)?\b", txt, re.I))
            if len(matches) > 1:
                second = matches[1]
                txt = txt[:second.start()] + "grin" + txt[second.end():]
                p.write_text(txt, encoding="utf-8")

    # 3. Clean V4 mechanical, spelling, rank, timeline, and eye-color fixes
    for ch in range(1, 238):
        p = CH_DIR / f"chapter_{ch:03d}.md"
        txt = p.read_text(encoding="utf-8")
        new_txt = txt.replace("Sairorg", "Sairaorg").replace("Kuisha Abaddan", "Kuisha Abaddon")
        if new_txt != txt:
            p.write_text(new_txt, encoding="utf-8")

    v4_fixes = [
        (6, "the violet afternoon light of the Underworld fell across", "the crisp morning light of the Underworld fell across"),
        (6, '"Ravel, tell the stable masters to ready two black drakes. Siris, Karlamine, remain here and drill the Pawns on defensive rings. Tomorrow morning, we go to the western caldera."',
            '"Ravel, send word ahead to Master Vulcanus to stoke his central smelting trench. Siris, Karlamine, remain here and drill the Pawns on defensive rings. This afternoon, we head down to the western foundry."'),
        (8, "the twin chainsaw-wielding Pawns, Ile and Nel", "the energetic twin Pawns, Ile and Nel"),
        (11, "With the formal send-off banquet scheduled for tomorrow evening", "With the formal send-off banquet scheduled for tonight"),
        (14, "but I am traveling to Kuoh with you on tomorrow's gate.", "but I will cross right after your convoy once the Lilith filing receipts clear, arriving by dawn."),
        (15, "Even the twin chainsaw-wielding Pawns, Ile and Nel", "Even the wild twin Pawns, Ile and Nel"),
        (19, "A mortal maid dressed in a discreet black uniform", "A reincarnated Phenex household attendant dressed in a discreet black uniform"),
        (22, "her violet eyes peered through silver-framed glasses", "her blue eyes peered through silver-framed glasses"),
        (22, "Her violet eyes narrowed slightly behind her lenses.", "Her blue eyes narrowed slightly behind her lenses."),
        (23, "Her violet eyes narrowed.", "Her blue eyes narrowed."),
        (34, "He looked toward his Knight and Pawn.", "He looked toward his two Knights."),
        (38, "her dark violet eyes peering through her silver-rimmed spectacles", "her blue eyes peering through her silver-rimmed spectacles"),
        (40, "For three continuous hours", "For five continuous hours"),
        (40, "her blue eyes searching his calm face", "her grey eyes searching his calm face"),
        (44, "Venelana Gremory countered, her violet eyes narrowing", "Venelana Gremory countered, her amber eyes narrowing"),
        (47, "methodically dismantled by a single Phenex Pawn.", "methodically dismantled by a single Phenex Knight."),
        (49, '"Look toward the main building," Siris grunted', '"Look toward the Old Schoolhouse," Siris grunted'),
        (50, "Yubelluna whispered, her amber eyes glowing", "Yubelluna whispered, her violet eyes glowing"),
        (60, "and his sharp blue eyes watched his father", "and his sharp blue-green eyes watched his father"),
        (64, "Her amber eyes turned to look at him", "Her violet eyes turned to look at him"),
        (79, "Yubelluna murmured, her dark eyes searching his face", "Yubelluna murmured, her violet eyes searching his face"),
        (82, "her amber eyes shining with breathless exhilaration", "her dark eyes shining with breathless exhilaration"),
        (82, "Her amber eyes shone with quiet, emotional awe.", "Her dark eyes shone with quiet, emotional awe."),
        (83, "her amber eyes resting upon his face", "her violet eyes resting upon his face"),
        (83, "her amber eyes shining with fierce, pure devotion", "her violet eyes shining with fierce, pure devotion"),
        (83, "her amber eyes watching him with quiet, unshakeable devotion", "her violet eyes watching him with quiet, unshakeable devotion"),
        (85, "a dense, dense wave of Satan-class pressure", "a dense wave of Satan-class pressure"),
        (88, "and her bright blue eyes were guarded and somber.", "and her blue-green eyes were guarded and somber."),
        (92, "her amber eyes reflecting the soft glow of the patio sconces", "her violet eyes reflecting the soft glow of the patio sconces"),
        (93, "Sona's violet eyes narrowed behind her spectacles", "Sona's blue eyes narrowed behind her spectacles"),
        (107, "his blue eyes clouded with deep political concern", "his blue-green eyes clouded with deep political concern"),
        (110, "her sharp violet eyes assessing Riser's unexpected pawn move", "her sharp blue eyes assessing Riser's unexpected pawn move"),
        (110, "her violet eyes tracking the lines", "her blue eyes tracking the lines"),
        (111, "her violet eyes shining with fierce, long-cherished resolve", "her blue eyes shining with fierce, long-cherished resolve"),
        (120, 'Yubelluna pointed out, her dark eyes flashing', 'Yubelluna pointed out, her violet eyes flashing'),
        (149, "Through his visor, Vali's blue eyes widened in shock.", "Through his visor, Vali's hazel eyes widened in shock."),
        (208, "Ravel added, her violet eyes twinkling.", "Ravel added, her blue eyes twinkling."),
        (233, "Her violet eyes shone with deep tenderness and quiet tears of relief.", "Her blue eyes shone with deep tenderness and quiet tears of relief."),
    ]
    for ch, old, new in v4_fixes:
        replace_exact(ch, old, new)

    # 4. Remove duplicate paragraph in Ch 224
    p224 = CH_DIR / "chapter_224.md"
    txt224 = p224.read_text(encoding="utf-8")
    dup_para = (
        "\n\nAbove them, Burent fired cold-iron bolts that punched clean through the obsidian-alloy armor plates "
        "of the heavy gunships, while Marion's silver wires wrapped around their steering vanes, forcing two alien "
        "destroyers to collide into one another in a tremendous bloom of burning metal."
    )
    if txt224.count(dup_para) == 2:
        first_idx = txt224.find(dup_para)
        second_idx = txt224.find(dup_para, first_idx + len(dup_para))
        txt224 = txt224[:second_idx] + txt224[second_idx + len(dup_para):]
        p224.write_text(txt224, encoding="utf-8")

    # 5. Rewrite duplicated second halves of Ch 202 and Ch 203 cleanly (preserving original first halves)
    ch202_part1 = "\n\n".join((CH_DIR / "chapter_202.md").read_text(encoding="utf-8").split("\n\n")[:17])
    ch202_part2 = """A sharp brass gong sounded across the Thar Sands, its echo rolling over the crimson dunes as the Keter Formula barrier locked into full combat resonance.

At Agnihotra's signal, the eleven subordinate warriors of Team Agni did not rush forward in a disorderly mob. Instead, they fanned out in a wide crescent across the sandstone ridge, planting the butt-ends of their bronze spears and sacred censers into the drifting quartz sand. Streams of saffron fire raced from warrior to warrior along the surface of the dunes, linking them into a living, geometric altar circle three hundred paces wide.

In the VIP box high above the pocket dimension, Indra folded his arms across his chest, watching the formation lock into place with cool confidence. "A classic *Vedic Homa* perimeter," the Thunder God remarked to the neighboring Olympian and Devil delegates. "Every breath of ambient heat inside that ring is now consecrated to Agni. For a devil to set foot inside it is to step directly onto a sacrificial brazier."

Sirzechs Lucifer leaned slightly forward against the stone balustrade, his blue-green eyes narrowing as he studied the rising thermal distortions across the arena floor. "A clever counter," the Crimson Satan observed quietly. "They are not trying to match Riser's mobility. They intend to weaponize the terrain itself, stripping away his demonic regeneration the moment he enters range."

"Let's see how long their altar holds," Azazel said, tapping a finger against his chin with sharp curiosity. "They're treating Phenex fire like standard Underworld devil flame. That's a mistake people only make once."

Down on the red ridge, Ravel's fingers flew smoothly across her tactical slate, her blue eyes tracking the sudden jump in ambient thermal density. "Brother, the enemy perimeter has raised the local mana saturation by four hundred percent. Their sacred fire carries a purified conceptual frequency designed to sever demonic recovery circuits. Karlamine and Siris are ready to flank the outer spear-bearers on your order."

"Hold the ridge, Ravel," Riser replied without turning his head, his tone unhurried as he unbuttoned the top clasp of his dark crimson coat and let the warm desert wind catch its hem. "If our retainers break their altar from the outside, the Vedic pantheon will claim we feared their fire. Let them pour every spark of their devotion into that ring."

He stepped smoothly off the sandstone rise, his boots sinking half an inch into the hot quartz sand as he strolled down toward the consecrated perimeter alone. Each step was unhurried, deliberate, and completely unguarded.

At the boundary of the saffron circle, the air hissed like water hitting iron. Waves of purifying heat washed against Riser's chest, searching for demonic impurity to burn away—only to slide harmlessly off the dense, pale-gold stillness of his awakened meridians.

Agnihotra's four eyes widened behind his painted ash mantras. The twelve warriors felt the feedback through their spears at the exact same instant: the intruder had crossed into the altar, and the sacred flame had failed to draw a single drop of blood.

"Hold the chant!" Agnihotra barked, tightening all four fists around his curved brass talwars as orange fire surged up his forearms. "If the perimeter will not sear him from afar, then I shall offer his heart directly upon the blade!"

Across the dunes, the four-armed champion lowered his stance, bending the hot sand beneath his heels as he gathered the full fury of the desert sun into a single, devastating charge."""

    (CH_DIR / "chapter_202.md").write_text(ch202_part1.strip() + "\n\n" + ch202_part2.strip() + "\n", encoding="utf-8")

    ch203_part1 = "\n\n".join((CH_DIR / "chapter_203.md").read_text(encoding="utf-8").split("\n\n")[:22])
    ch203_part2 = """Agnihotra's jaw clenched beneath his white ash markings. Pride and centuries of ascetic discipline would not permit a champion of the Vedic altars to kneel after a single exchange.

"A trick of resistance!" the four-armed warrior snarled, snapping his wrists outward to reignite all four brass talwars. "Let us see your stolen flame endure the weight of steel consecrated in heaven!"

With a sharp war cry, Agnihotra closed the remaining ten paces in a blur of saffron robes. His four arms moved in independent, overlapping rhythms: the upper pair cleaved downward in a scissoring cross-slash aimed at Riser's collarbones, while the lower pair swept horizontally at his ribs and knees, leaving zero space to duck or sidestep. Simultaneously, the eleven supporting warriors along the dune ridge drove their spears downward, channeling their reserve *Homa* heat straight into their commander's blades.

Behind the Phenex line, Siris shifted her grip on her meteoric greatsword, leaning forward on the balls of her feet, while Karlamine's fingers hovered an inch from the hilt of Solar Edge. Neither moved—Yubelluna raised two fingers slightly, signaling the peerage to hold steady and trust their King.

Riser did not retreat. He stepped inward—inside the arc of the four blades.

*Slot 4: Runic Solar Matrix.*

With a faint pulse of Uruz beneath his heels, Riser planted his left boot so firmly that the loose desert quartz fused into solid glass under his weight. He raised his left forearm to meet the upper-right talwar bare-handed. Brass edge struck silk cuff and tempered flesh with the ringing clang of hammer on anvil. Not a thread tore. Not a drop of blood fell.

Before Agnihotra could pivot his lower blades, Riser snapped his right palm upward into the flat of the second talwar, redirecting its downward momentum straight into the path of the third. Metal shrieked against metal in a shower of bright brass sparks as Agnihotra's own four-armed cadence tangled against itself.

In that narrow opening, Riser stepped past the crossed steel and pressed two fingers lightly against the center of Agnihotra's bronze breastbone.

"You built an entire altar to feed one blade," Riser said calmly, his amber eyes steady and unblinking beneath the twin rings of white-gold fire. "Yet you forgot that a forge does not ask the iron for permission to reshape it."

A controlled pulse of Sowilo resonance thrummed from Riser's fingertips—not enough to shatter bone, but enough to disrupt the sacred heat circulating through Agnihotra's channels. The four-armed champion gasped as the borrowed prana from his eleven followers scattered harmlessly into the desert wind, sending him skidding twelve paces backward through the red sand until one knee dropped to catch his balance.

Across the dunes, the eleven warriors of Team Agni stumbled simultaneously as the backlash snapped their shared chant. For the first time since entering the Thar Sands, the blistering heat above the battlefield belonged entirely to one man.

Riser stood motionless in the center of their broken circle, straightening his cuffs with unhurried composure as the six chambers of his Crucible hummed in quiet, sovereign harmony."""

    (CH_DIR / "chapter_203.md").write_text(ch203_part1.strip() + "\n\n" + ch203_part2.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    apply_chapter_fixes()
    print("Applied V4 & prose polish fixes successfully!")
