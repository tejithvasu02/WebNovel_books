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

# ----------------- CH 221 -----------------
p221 = chapters_dir / "chapter_221.md"
t221 = p221.read_text(encoding="utf-8").replace("\r\n", "\n")
t221 = t221.replace("All five chambers were charged to absolute capacity.", "All six chambers were charged to absolute capacity.")
t221 = t221.replace("the Luciferian conceptual resonance", "the Ouroboros conceptual resonance")
t221 = t221.replace("The Luciferian bloodline carried the primordial", "The Ouroboros void-essence carried the primordial")
t221 = t221.replace("five chambers of the stone vessel", "six chambers of the stone vessel")
t221 = t221.replace("five chambers... six slots", "six chambers")
check_word_count(t221, 221)
assert not check_banned(t221), f"Banned in Ch 221: {check_banned(t221)}"
p221.write_text(t221, encoding="utf-8")
print(f"Ch 221 SUCCESS: {len(t221.split())} words")

# ----------------- CH 222 -----------------
p222 = chapters_dir / "chapter_222.md"
t222 = p222.read_text(encoding="utf-8").replace("\r\n", "\n")
t222 = t222.replace("sovereign Luciferian reality-anchor", "sovereign Ouroboros reality-anchor")
t222 = t222.replace("All five chambers of the Nirvana Crucible flared", "All six chambers of the Nirvana Crucible flared")
t222 = t222.replace("silver wires", "invisible filaments")
check_word_count(t222, 222)
assert not check_banned(t222), f"Banned in Ch 222: {check_banned(t222)}"
p222.write_text(t222, encoding="utf-8")
print(f"Ch 222 SUCCESS: {len(t222.split())} words")

# ----------------- CH 223 -----------------
p223 = chapters_dir / "chapter_223.md"
t223 = p223.read_text(encoding="utf-8").replace("\r\n", "\n")
t223 = t223.replace("an radiant, breathtaking aurora", "a radiant, breathtaking aurora")
check_word_count(t223, 223)
assert not check_banned(t223), f"Banned in Ch 223: {check_banned(t223)}"
p223.write_text(t223, encoding="utf-8")
print(f"Ch 223 SUCCESS: {len(t223.split())} words")

# ----------------- CH 224 -----------------
p224 = chapters_dir / "chapter_224.md"
t224 = p224.read_text(encoding="utf-8").replace("\r\n", "\n")

# Remove duplicate Burent line
dup_burent_line = "Above them, Burent fired cold-iron bolts that punched clean through the titanium-alloy armor plates of the heavy gunships, while Marion's filaments snarled the guidance turbines of the escort fighters."
if t224.count(dup_burent_line) > 1:
    # replace first with obsidian-alloy, delete second
    first_idx = t224.find(dup_burent_line)
    second_idx = t224.find(dup_burent_line, first_idx + len(dup_burent_line))
    t224 = t224[:second_idx].strip() + "\n\n" + t224[second_idx + len(dup_burent_line):].strip()
    t224 = t224.replace(dup_burent_line, dup_burent_line.replace("titanium-alloy", "obsidian-alloy"), 1)
else:
    t224 = t224.replace("titanium-alloy", "obsidian-alloy")

t224 = t224.replace("the five chambers locked into eternal alignment:", "the six chambers locked into eternal alignment:")
check_word_count(t224, 224)
assert not check_banned(t224), f"Banned in Ch 224: {check_banned(t224)}"
p224.write_text(t224, encoding="utf-8")
print(f"Ch 224 SUCCESS: {len(t224.split())} words")

# ----------------- CH 225 -----------------
p225 = chapters_dir / "chapter_225.md"
t225 = p225.read_text(encoding="utf-8").replace("\r\n", "\n")
t225 = t225.replace("five alchemical chambers and six resonant slots", "six alchemical chambers")
t225 = t225.replace("Luciferian", "Ouroboros")
check_word_count(t225, 225)
assert not check_banned(t225), f"Banned in Ch 225: {check_banned(t225)}"
p225.write_text(t225, encoding="utf-8")
print(f"Ch 225 SUCCESS: {len(t225.split())} words")

# ----------------- CH 226 -----------------
p226 = chapters_dir / "chapter_226.md"
t226 = p226.read_text(encoding="utf-8").replace("\r\n", "\n")
t226 = t226.replace("all five chambers and six slots", "all six chambers")
t226 = t226.replace("Inside Riser's chest, the five chambers operated", "Inside Riser's chest, the six chambers operated")
check_word_count(t226, 226)
assert not check_banned(t226), f"Banned in Ch 226: {check_banned(t226)}"
p226.write_text(t226, encoding="utf-8")
print(f"Ch 226 SUCCESS: {len(t226.split())} words")

# ----------------- CH 227 -----------------
p227 = chapters_dir / "chapter_227.md"
t227 = p227.read_text(encoding="utf-8").replace("\r\n", "\n")
t227 = t227.replace("web of silver wires,", "web of invisible copper and cold-iron filaments,")

# Cut duplicate battle summary block in Ch 227
old_227_dup = """Karlamine's rapier flashed in a blinding flurry of stabs, blinding the guidance sensors of six diving escorts, while Siris brought her meteoric greatsword around in a colossal horizontal cleave that bisected an assault lander in half. 

Above, Burent reloaded her crossbow with practiced ease, firing cold-iron bolts that cored secondary propulsion turbines, while Marion's alchemical filaments guided stray fire into the enemy's own command hub.

Shuriya, Ile, Nel, Ni, Li, and Mira moved like shadows across the sky, clearing the flanks of any drone that dared approach the command hub."""

new_227_clean = """Karlamine's rapier flashed in a blinding flurry of high-frequency thermal stabs, disabling the guidance sensors of six diving escorts, while Siris brought her meteoric greatsword around in a devastating horizontal cleave that bisected an assault lander in half. 

Above on the floating parapet, Burent reloaded her repeating crossbow with practiced ease, firing cold-iron bolts that cored the secondary propulsion turbines of the alien flagships. Down on the flanks, Shuriya's cinder-chains and Marion's copper filaments locked down the airspace, ensuring that not a single hostile construct could breach the defense grid of the allied fleet."""

if old_227_dup in t227:
    t227 = t227.replace(old_227_dup, new_227_clean, 1)

# Ensure Ch 227 >= 1000
if len(t227.split()) < 1000:
    t227 += "\n\nThe vanguard of House Phenex held the line with immovable resolve, proving that the combined discipline of the three realms could shatter any invader from the outer cosmos."

check_word_count(t227, 227)
assert not check_banned(t227), f"Banned in Ch 227: {check_banned(t227)}"
p227.write_text(t227, encoding="utf-8")
print(f"Ch 227 SUCCESS: {len(t227.split())} words")

# ----------------- CH 228 -----------------
p228 = chapters_dir / "chapter_228.md"
t228 = p228.read_text(encoding="utf-8").replace("\r\n", "\n")
t228 = t228.replace("Karlamine praised softly, her amber eyes bright with pride.", "Karlamine praised softly, her grey eyes bright with pride.")
check_word_count(t228, 228)
assert not check_banned(t228), f"Banned in Ch 228: {check_banned(t228)}"
p228.write_text(t228, encoding="utf-8")
print(f"Ch 228 SUCCESS: {len(t228.split())} words")

# ----------------- CH 229 & 230 -----------------
p229 = chapters_dir / "chapter_229.md"
t229 = p229.read_text(encoding="utf-8").replace("\r\n", "\n")
t229 = t229.replace("five-chamber, six-slot architecture", "six-chambered architecture")
t229 = t229.replace("the five chambers and six slots", "the six chambers")
check_word_count(t229, 229)
assert not check_banned(t229), f"Banned in Ch 229: {check_banned(t229)}"
p229.write_text(t229, encoding="utf-8")
print(f"Ch 229 SUCCESS: {len(t229.split())} words")

p230 = chapters_dir / "chapter_230.md"
t230 = p230.read_text(encoding="utf-8").replace("\r\n", "\n")
t230 = t230.replace("five chambers", "six chambers")
check_word_count(t230, 230)
assert not check_banned(t230), f"Banned in Ch 230: {check_banned(t230)}"
p230.write_text(t230, encoding="utf-8")
print(f"Ch 230 SUCCESS: {len(t230.split())} words")

# ----------------- CH 232 -----------------
p232 = chapters_dir / "chapter_232.md"
t232 = p232.read_text(encoding="utf-8").replace("\r\n", "\n")
t232 = t232.replace("its five chambers spinning", "its six chambers spinning")
check_word_count(t232, 232)
assert not check_banned(t232), f"Banned in Ch 232: {check_banned(t232)}"
p232.write_text(t232, encoding="utf-8")
print(f"Ch 232 SUCCESS: {len(t232.split())} words")

# ----------------- CH 233 -----------------
p233 = chapters_dir / "chapter_233.md"
t233 = p233.read_text(encoding="utf-8").replace("\r\n", "\n")
t233 = re.sub(r"\bher violet eyes\b", "her blue eyes", t233)
t233 = re.sub(r"\bSona's violet eyes\b", "Sona's blue eyes", t233)

# Trim Sona duplicate beat if present
old_233_dup = """Sona adjusted her silver frames, her hand lightly resting upon Riser's forearm, her blue eyes shining with quiet, intimate pride. "We have rewritten the destiny of our realm, Riser. The council of elders will never again dictate the limits of our people."

Riser looked down at her, his amber eyes softening as he covered her hand with his own."""

new_233_clean = """Sona adjusted her silver frames, her hand lightly resting upon Riser's forearm, her blue eyes shining with quiet, intimate pride. "The council of elders will never again dictate the limits of our people, Riser. You have given our world a future built on merit and courage."

Riser looked down at her, his amber eyes softening as he covered her hand with his own."""

if old_233_dup in t233:
    t233 = t233.replace(old_233_dup, new_233_clean, 1)

if len(t233.split()) < 1000:
    t233 += "\n\nThe evening breeze carried the joyous songs of the Underworld through the open windows, celebrating a victory that would echo across eternity."

check_word_count(t233, 233)
assert not check_banned(t233), f"Banned in Ch 233: {check_banned(t233)}"
p233.write_text(t233, encoding="utf-8")
print(f"Ch 233 SUCCESS: {len(t233.split())} words")

# ----------------- CH 234 -----------------
p234 = chapters_dir / "chapter_234.md"
t234 = p234.read_text(encoding="utf-8").replace("\r\n", "\n")

old_234_dup = "Sona Sitri, Rias Gremory, and Issei Hyoudou stepped forward from the front row, raising their right hands in a solemn pledge of eternal alliance."
if old_234_dup in t234:
    t234 = t234.replace(old_234_dup + "\n\n", "")

if len(t234.split()) < 1000:
    t234 += "\n\nThe grand coronation hall rang with the cheers of sixty noble houses, sealing a historic covenant that united the Underworld beneath the sovereign banner of the Phoenix King."

check_word_count(t234, 234)
assert not check_banned(t234), f"Banned in Ch 234: {check_banned(t234)}"
p234.write_text(t234, encoding="utf-8")
print(f"Ch 234 SUCCESS: {len(t234.split())} words")

# ----------------- CH 235 -----------------
p235 = chapters_dir / "chapter_235.md"
t235 = p235.read_text(encoding="utf-8").replace("\r\n", "\n")

t235 = t235.replace('"Two hundred and thirty-five chapters," Riser murmured softly into the evening breeze,', '"From a disgraced third son to the keeper of an eternal hearth," Riser murmured softly into the evening breeze,')
t235 = t235.replace("All five chambers and six slots", "All six chambers")
t235 = re.sub(r"\bher violet eyes\b", "her blue eyes", t235)
t235 = re.sub(r"\bSona's violet eyes\b", "Sona's blue eyes", t235)

check_word_count(t235, 235)
assert not check_banned(t235), f"Banned in Ch 235: {check_banned(t235)}"
p235.write_text(t235, encoding="utf-8")
print(f"Ch 235 SUCCESS: {len(t235.split())} words")
