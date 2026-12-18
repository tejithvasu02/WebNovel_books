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

# ----------------- CH 161 -----------------
p161 = chapters_dir / "chapter_161.md"
t161 = p161.read_text(encoding="utf-8").replace("\r\n", "\n")
t161 = t161.replace("Her dark violet hair was cut into its signature sleek bob", "Her sleek raven-black hair was cut into its signature sharp bob", 1)
check_word_count(t161, 161)
assert not check_banned(t161), f"Banned in Ch 161: {check_banned(t161)}"
p161.write_text(t161, encoding="utf-8")
print(f"Ch 161 SUCCESS: {len(t161.split())} words")

# ----------------- CH 163 -----------------
p163 = chapters_dir / "chapter_163.md"
t163 = p163.read_text(encoding="utf-8").replace("\r\n", "\n")
old_163 = '"We will be ready for the tournament finals, Lord Riser. But tonight, I am grateful simply to walk beside you."'
new_163 = '"Whenever the council lifts the emergency recess and resumes the tournament, House Gremory will be ready, Lord Riser. But tonight, I am grateful simply to walk beside you."'
if old_163 in t163:
    t163 = t163.replace(old_163, new_163, 1)
check_word_count(t163, 163)
assert not check_banned(t163), f"Banned in Ch 163: {check_banned(t163)}"
p163.write_text(t163, encoding="utf-8")
print(f"Ch 163 SUCCESS: {len(t163.split())} words")

# ----------------- CH 165 -----------------
p165 = chapters_dir / "chapter_165.md"
t165 = p165.read_text(encoding="utf-8").replace("\r\n", "\n")
t165 = t165.replace("The night wind whipped his dark crimson coat around his boots", "The night wind whipped his dark charcoal coat around his boots", 1)
check_word_count(t165, 165)
assert not check_banned(t165), f"Banned in Ch 165: {check_banned(t165)}"
p165.write_text(t165, encoding="utf-8")
print(f"Ch 165 SUCCESS: {len(t165.split())} words")

# ----------------- CH 166 -----------------
p166 = chapters_dir / "chapter_166.md"
t166 = p166.read_text(encoding="utf-8").replace("\r\n", "\n")
t166 = t166.replace("the absorbed silver flame of Luciferian bloodline essence.", "the void-essence of the Dragon God Ophis.", 1)
t166 = t166.replace("spatial shears, and spatial distortion.", "spatial shears, and dimensional distortion.", 1)
t166 = t166.replace('"Arc 7 is finished," Riser whispered,', '"The prologue is finished," Riser whispered,', 1)

old_166_aura = "His spiritual aura, once measured within the upper ranks of the High-Class devils, expanded steadily, crossing the boundary that separated standard aristocracy from the legendary realm of Satan-class power."
new_166_aura = "His spiritual aura, already anchored firmly within the sovereign tier of the Satan-class, expanded steadily, pushing toward the transcendent realm that bordered true cosmic divinity."
if old_166_aura in t166:
    t166 = t166.replace(old_166_aura, new_166_aura, 1)

check_word_count(t166, 166)
assert not check_banned(t166), f"Banned in Ch 166: {check_banned(t166)}"
p166.write_text(t166, encoding="utf-8")
print(f"Ch 166 SUCCESS: {len(t166.split())} words")

# ----------------- CH 167 -----------------
p167 = chapters_dir / "chapter_167.md"
t167 = p167.read_text(encoding="utf-8").replace("\r\n", "\n")
t167 = t167.replace('"Minimal, thank to your advance evacuation order,"', '"Minimal, thanks to your advance evacuation order,"', 1)
check_word_count(t167, 167)
assert not check_banned(t167), f"Banned in Ch 167: {check_banned(t167)}"
p167.write_text(t167, encoding="utf-8")
print(f"Ch 167 SUCCESS: {len(t167.split())} words")

# ----------------- CH 169 -----------------
p169 = chapters_dir / "chapter_169.md"
t169 = p169.read_text(encoding="utf-8").replace("\r\n", "\n")
old_169_marion = "Hundreds of ultra-thin silvered wires, woven from cold-iron and dipped in holy oil, crisscrossed the stone gate"
new_169_marion = "Hundreds of invisible alchemical filaments, spun from heat-tempered copper and Asgardian cold-iron, crisscrossed the stone gate"
if old_169_marion in t169:
    t169 = t169.replace(old_169_marion, new_169_marion, 1)

old_169_burent = "feeding fresh magazines into her twin crossbows every four seconds"
new_169_burent = "swapping fresh forty-round rotary drums into her twin crossbows in seamless one-second swaps"
if old_169_burent in t169:
    t169 = t169.replace(old_169_burent, new_169_burent, 1)

check_word_count(t169, 169)
assert not check_banned(t169), f"Banned in Ch 169: {check_banned(t169)}"
p169.write_text(t169, encoding="utf-8")
print(f"Ch 169 SUCCESS: {len(t169.split())} words")

# ----------------- CH 170 -----------------
p170 = chapters_dir / "chapter_170.md"
t170 = p170.read_text(encoding="utf-8").replace("\r\n", "\n")
t170 = t170.replace("The complacency that had rot the nobility for centuries", "The complacency that had rotted the nobility for centuries", 1)
check_word_count(t170, 170)
assert not check_banned(t170), f"Banned in Ch 170: {check_banned(t170)}"
p170.write_text(t170, encoding="utf-8")
print(f"Ch 170 SUCCESS: {len(t170.split())} words")

# ----------------- CH 173 -----------------
p173 = chapters_dir / "chapter_173.md"
t173 = p173.read_text(encoding="utf-8").replace("\r\n", "\n")
old_173 = "The absorbed essence of Luciferian silver fire anchored his physical position to the absolute coordinates of space."
new_173 = "The absorbed void-essence of the Dragon God Ophis anchored his physical position to the absolute coordinates of space."
if old_173 in t173:
    t173 = t173.replace(old_173, new_173, 1)
check_word_count(t173, 173)
assert not check_banned(t173), f"Banned in Ch 173: {check_banned(t173)}"
p173.write_text(t173, encoding="utf-8")
print(f"Ch 173 SUCCESS: {len(t173.split())} words")

# ----------------- CH 176 -----------------
p176 = chapters_dir / "chapter_176.md"
t176 = p176.read_text(encoding="utf-8").replace("\r\n", "\n")
old_176_ophis = "fusing with the shimmering silver radiance of his Luciferian bloodline refinement."
new_176_ophis = "fusing with the primordial black-and-gold radiance of Ophis's Ouroboros essence."
if old_176_ophis in t176:
    t176 = t176.replace(old_176_ophis, new_176_ophis, 1)

old_176_crucible = "trapped within a five-chambered crucible designed to dismantle and refine all things."
new_176_crucible = "trapped within a six-chambered crucible designed to dismantle and refine all things."
if old_176_crucible in t176:
    t176 = t176.replace(old_176_crucible, new_176_crucible, 1)

check_word_count(t176, 176)
assert not check_banned(t176), f"Banned in Ch 176: {check_banned(t176)}"
p176.write_text(t176, encoding="utf-8")
print(f"Ch 176 SUCCESS: {len(t176.split())} words")

# ----------------- CH 179 -----------------
p179 = chapters_dir / "chapter_179.md"
t179 = p179.read_text(encoding="utf-8").replace("\r\n", "\n")

old_179 = 'Beside her, Sona Sitri adjusted her silver glasses, her eyes shining with quiet tears of relief. "Your brother is a monster, Ravel,"'
new_179 = 'Having arrived at the forward coastal command bunker via tactical transport circle the moment Trihexa\'s apocalyptic core beam was neutralized, Sona Sitri stood beside Ravel, her eyes shining with quiet tears of relief. "Your brother is a monster, Ravel,"'
if old_179 in t179:
    t179 = t179.replace(old_179, new_179, 1)
check_word_count(t179, 179)
assert not check_banned(t179), f"Banned in Ch 179: {check_banned(t179)}"
p179.write_text(t179, encoding="utf-8")
print(f"Ch 179 SUCCESS: {len(t179.split())} words")

# ----------------- CH 180 -----------------
p180 = chapters_dir / "chapter_180.md"
t180 = p180.read_text(encoding="utf-8").replace("\r\n", "\n")

target_ch180_split = "Beside Great Red's vast crimson bulk, Riser appeared like a single glowing firefly dancing beside a mountain of red jade."
if target_ch180_split in t180:
    head_180, _ = t180.split(target_ch180_split, 1)

    new_tail_180 = """Beside Great Red's vast crimson bulk, Riser appeared like a single glowing firefly dancing beside a mountain of red jade. Yet the density of his aura, anchored by the Reality-Anchor Flame and superheated by the Crown of the Sol Phoenix, held its own sovereign integrity. He did not get sucked into the dragon's gravitational slipstream; he did not flinch before the oppressive aura of dream-vitality.

As Riser soared parallel to Great Red's vast wingtip, the sensory experience transcended physical reality. The air around the True Dragon did not smell of ozone or mana; it smelled of limitless horizons, ancient starlight, and the quiet dreams of sleeping worlds. Stray motes of crimson dream-mana drifted off the dragon's scales, brushing against Riser's bare shoulders like warm sparks that infused his meridians with boundless vitality.

Down on the coastal redoubts, Sona Sitri adjusted her silver glasses, her fingers lightly trembling against her tactical ledger. "He is flying in formation with the Dragon of Dragons," Sona breathed, her voice carrying an awe that she had never felt in her entire academic life. "In all the histories of the Underworld, no devil—not even the original Lucifer—ever shared the sky as an equal beside Great Red."

Beside her, Rias Gremory clutched her hands tightly over her heart, her blue-green eyes wide as she tracked the golden comet flying beside the crimson titan. "He doesn't fly behind it, Sona. He flies beside it. Riser never accepted being second to anyone."

From the ridges below, Karlamine and Siris tracked their King's flight with predator-sharp eyes. When a stray cluster of flying beast-spawn attempted to rise from a secondary sea cavern to intercept Riser's descent, the two Knights reacted with flawless, synchronized speed. Karlamine pivoted in mid-air, her rapier unleashing a fan of sixty fire-tipped thrusts that obliterated the flyers' wings, while Siris brought her meteoric greatsword around in a devastating horizontal cleave that bisected the lead abomination in half.

"Corridor secured, Lord Riser!" Karlamine shouted through the mental link.

"The sky is yours, my King!" Siris roared, her blade shedding black cinders.

Great Red's solitary golden eye slid sideways, briefly tracking the tiny golden figure flying beside its wingtip. There was a subtle, almost imperceptible tilt of the dragon's snout—an acknowledgment of an ant that possessed the audacity to soar in the same airspace as the king of existence. The dragon subtly checked its downward stroke, allowing the golden spark to lead the descent.

"Thank you for the escort, Emperor," Riser whispered into the rushing wind.

Drawing upon every ounce of refined energy stored within the Nirvana Crucible, Riser banked sharply downward, entering a vertical dive toward Trihexa's exposed chest wound. The energy he had siphoned from the beast's apocalypse beam was churning inside Slot 4, while the solar plasma of Slot 6 burned at stellar temperatures. He drew both energies inward, channeling them through the central conduit of his spiritual core, compressing them into his right arm until his forearm glowed with the blinding, pure white radiance of a supernova.

Trihexa saw him falling.

Its center heads lunged upward, their jaws snapping shut to intercept the falling comet, but Riser's flight trajectory was absolute. Guided by Ember-Sight, he slipped through the snapping teeth with millimeters to spare, diving straight into the shattered crater where Great Red had broken the creature's ribs.

Riser planted both feet directly upon the raw, exposed muscle of the beast's sternum, driving his right fist downward into the very center of its spiritual core.

"War-Ember Domain!" Riser's voice tore through the beast's chest like thunder. "Solar Execution!"

The impact did not produce an ordinary explosion of fire. It was an alchemical detonation of concentrated stellar authority. 

From Riser's knuckles, a blinding pillar of pure dawn light surged downward into the beast's marrow, carving through the black, necrotic tissues of the apocalypse core. The primordial energy stored within Slot 4 fused instantly with the white-hot solar plasma of Slot 6, creating an expanding ring of absolute purification that spread through Trihexa's chest cavity like liquid sunbeams. The beast's seven heads reared back in unified agony, their shrieks shaking the ocean floor as the corrupted leylines inside their bodies were systematically severed, cauterized, and overwritten by the sovereign flame of House Phenex.

Along the coastal bluffs, the watching allied armies shielded their eyes from the radiant glare. For three agonizing days, the world had been smothered beneath the choking black fog of the apocalypse. Now, through the shattered clouds above the bay, golden sunlight broke across the waves, illuminating the solitary figure of the Phoenix King standing triumphant atop the fallen emperor of the end."""

    t180_fixed = head_180.strip() + "\n\n" + new_tail_180.strip() + "\n"
    check_word_count(t180_fixed, 180)
    assert not check_banned(t180_fixed), f"Banned in Ch 180: {check_banned(t180_fixed)}"
    p180.write_text(t180_fixed, encoding="utf-8")
    print(f"Ch 180 SUCCESS: {len(t180_fixed.split())} words")
else:
    print(f"Ch 180 already formatted: {len(t180.split())} words")
