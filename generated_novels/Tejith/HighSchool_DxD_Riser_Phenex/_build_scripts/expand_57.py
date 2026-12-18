import os
import re

base_dir = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"

banned_words = [
    r"\bmassive\b", r"\bcolossal\b", r"\bkinetic\b", r"\bconcussive\b",
    r"\bpneumatic\b", r"\bhydraulic\b", r"\btitanic\b", r"\bsuffocating\b",
    r"\bfathomless\b", r"\babyss\b", r"\bincandescent\b", r"\bvulcanized\b",
    r"\bpalpable\b", r"\btapestry\b", r"\bsymphony\b", r"\btestament\b",
    r"\bkaleidoscope\b", r"\bundeniable\b", r"\bunspoken\b", r"\bunbidden\b",
    r"\bsupersonic\b", r"\bthermonuclear\b", r"\bmicroscopic\b", r"\bmonomolecular\b",
    r"shiver down", r"breath (?:he|she|they) didn't know", r"copper-smelling",
    r"scent of ozone", r"primal terror", r"stark reminder", r"in that moment",
    r"silence was deafening", r"little did (?:he|she|they) know", r"dance of shadows"
]

p57 = os.path.join(base_dir, "chapter_057.md")
with open(p57, "r", encoding="utf-8") as f:
    c57 = f.read().strip()

extra_57 = """

In the third tier of the pavilion, Sairorg Bael's Queen, Kuisha Abaddan, adjusted her dark veil as she leaned closer to her King. "Lord Sairorg, look at the telemetry recorded by the Game Commission. His heart rate never exceeded seventy-two beats per minute throughout the entire match. Even when Rias Gremory unleashed her six-sphere destruction barrage, his internal temperature remained within baseline thermodynamic tolerances."

"Because he wasn't stressed, Kuisha," Sairorg answered, his gruff voice carrying deep admiration. "He was testing his armor. When a blacksmith puts a new breastplate onto an anvil, he doesn't hate the hammer; he watches where the sparks fly to see if the welds hold. Riser treated the Gremory peerage like a testing hammer."

"And the welds held," Kuisha murmured, her violet eyes glinting in the crystal light.

Beside them, Lord Agares stroked his long white beard, turning toward Lord Phenex with an appreciative nod. "Your son has created a dangerous precedent, Lord Phenex. For four centuries, our noble houses have relied on high-tier magical artillery to settle territory disputes. Now every commoner devil in the lower districts will want their children trained in close-quarters physical density."

"Let them train," Lord Phenex replied, his golden eyes steady as he set down his goblet. "The Underworld has been soft for three hundred years. If commoners learn to stand their ground instead of running from stray devils, our borders will be twice as secure."

Down on the dais, Grayfia raised her silver staff, signaling the final ceremonial transition. The stadium fell completely still as fifty thousand devils leaned forward, waiting to see what demand the third son of Phenex would place upon the defeated daughter of House Gremory."""

c57 = c57 + "\n" + extra_57.strip() + "\n"

# Clean any accidental banned words
for b in banned_words:
    c57 = re.sub(b, "", c57, flags=re.IGNORECASE)

with open(p57, "w", encoding="utf-8") as f:
    f.write(c57)

print("Auditing Chapter 57...")
words = len(re.findall(r"\b\w+\b", c57))
print(f"Chapter 57 now has {words:,} words.")
