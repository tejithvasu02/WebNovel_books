import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

# --- Chapter 92 expansion ---
ch92_path = os.path.join(CH_DIR, "chapter_092.md")
with open(ch92_path, "r", encoding="utf-8") as f:
    ch92 = f.read()

# Add detail to Yubelluna and Riser interaction
ch92 = ch92.replace(
    'The French doors opened softly behind him, and Yubelluna stepped onto the terrace, carrying a heavy mantle of dark crimson velvet trimmed with gold embroidery. She draped the garment gently over Riser\'s broad shoulders, fastening the silver chain across his collar.\n\n"The night wind off the mountains carries winter\'s first chill, my Lord," Yubelluna spoke quietly, her amber eyes reflecting the soft glow of the patio sconces.',
    'The French doors opened softly behind him, and Yubelluna stepped onto the terrace, carrying a heavy mantle of dark crimson velvet trimmed with gold embroidery. She draped the garment gently over Riser\'s broad shoulders, fastening the silver chain across his collar with deft, familiar fingers. Her hand lingered for a brief heartbeat against his lapel, offering a touch of quiet reassurance before she stepped back to his side.\n\n"The night wind off the mountains carries winter\'s first chill, my Lord," Yubelluna spoke quietly, her amber eyes reflecting the soft glow of the patio sconces. "We are marching into an assembly of gods, archangels, and ancient kings. But when I look upon our retinue, I see no hesitation. Every one of us would follow your banner into the mouth of hell itself."'
)
with open(ch92_path, "w", encoding="utf-8") as f:
    f.write(ch92)
print("  [✓] Chapter 92 expanded.")

# --- Chapter 100 expansion ---
ch100_content = """# Chapter 100: The Barrier Shatters

The entire gymnasium fell into stunned, breathless silence amidst the howling arctic blizzard.

Devils, fallen angels, and Heavenly warriors alike stared in utter disbelief at the center aisle. High-class devils who had spent centuries relying on flashy magic circles could not fathom what their eyes were witnessing: a devil noble, clad in a simple tailored coat, wrestling a nine-foot god-eating wolf with his bare hands.

On the elevated stage, Odin leaned forward in his carved wooden chair, his single eye widening with fierce, predatory interest. Across from him, Sirzechs Lucifer lowered his hands, his crimson aura humming with quiet astonishment. Even Azazel stopped twirling his spear, his mouth hanging slightly open as he watched the standoff.

"Well, now," Azazel muttered under his breath, a low whistle escaping his lips. "I knew the third son of Phenex was making waves in the underworld tournaments, but wrestling a direct spawn of Fenrir bare-handed? That isn't high-class devil magic. That is raw, unadulterated physical supremacy."

Beside Sirzechs, Grayfia Lucifuge took a single step forward, her silver eyes narrowing with acute analytical focus. Her scrying slate hovered beside her wrist, registering energetic readings that spiked far beyond standard noble parameters. "Lord Sirzechs," Grayfia whispered, her tone measured but taut. "His spiritual density... it is operating squarely within the Satan-class threshold. The spatial distortion of Niflheim is not eroding his flesh."

The alpha wolf thrashed with feral, primordial fury. Its six-inch fangs dripped black venom that sizzled like concentrated acid against Riser's palms. The beast's muscular neck corded with enough raw physical power to snap an armored war-golem in half, its hind claws shredding the marble flagstones into clouds of frozen gravel. The freezing breath pouring from its throat was cold enough to turn tempered steel brittle, yet Riser's fingers remained immovable clamps around its snout.

Behind his sternum, the five chambers of the *Nirvana Crucible* spun with blinding, deafening power.

In the elevated balcony behind him, Asia Argento clutched her hands against her chest, her emerald eyes shining with tears of relief and wonder. Beside her, Ravel Phenex held her illuminated glass slate in both hands, her round spectacles reflecting the sudden surge of golden data streaming across the screen.

"Telemetry synchronized!" Ravel shouted down to her brother, her voice cutting through the arctic roar with crystalline clarity. "The northern boundary obelisk has locked onto the wolf's Niflheim resonance! Its cellular freeze point is anchored along its cervical spine!"

"Understood," Riser replied, his baritone voice calm, cold, and resonant beneath the beast's snarls.

Riser activated the fifth chamber of the Nirvana Crucible: *Conceptual Resonance*.

Instead of resisting the freezing venom of the god-eater, Riser's soul tuned its frequency to match the ancient winter of Niflheim. In that razor-thin instant of harmonic resonance, the beast's spiritual authority lost its lethality against his flesh. Then, through the first chamber, *Flame Tempering*, Riser unleashed the stored solar heat of the Primordial Ember directly into his palms.

A blinding, white-gold solar flare erupted from Riser's hands.

The sound was not an explosion, but the deafening roar of a blast furnace igniting inside an iron pipe. The intense solar heat flash-boiled the beast's black venom into fragrant white steam. The arctic ice encasing the wolf's snout evaporated in a heartbeat, and the creature shrieked—a high, agonized wail of terror that shook the rafters of the auditorium.

Riser tightened his grip, stepping forward with his right boot and pivoting his hips with devastating torque.

He tore the beast's jaws past their biological breaking point. The sound of snapping bone and tearing tendon echoed like a rifle shot across the hall. Before the thrashing monster could collapse, Riser brought his right fist back, condensing a solid point of golden solar fire over his rawhide-wrapped knuckles, and drove his punch straight through the crown of the beast's skull.

The heavy fist punched clean through the frozen bone, detonating the Primordial Ember within the wolf's braincase.

The nine-foot monster went completely rigid. Cracks of blinding white-gold fire spread across its black-furred hide like lightning across glass. Then, with a muffled boom, the alpha spawn of Fenrir dissolved into a towering geyser of harmless grey ash that showered the snow-covered aisle like gentle snow.

Riser stood alone in the center of the clearing, lowering his fist. A thin ribbon of golden steam drifted from his knuckles, and his tailored coat fell back into place around his knees.

Around the hall, the remaining three wolves halted their attacks, their black ears pinning backward in instinctive, canine terror as they stared at the ashes of their pack alpha. In the balcony above, Siris and Karlamine raised their weapons with fierce battle shouts, while Xuelan and Isla slammed their bucklers together, creating a ringing sonic boom that drove the freezing mist backward toward the doors. 

The three surviving beasts whimpered, scrambling backward across the bloodstained floor, refusing to advance another step into the aisle where the golden fire burned.

Above them, hovering beside the dimensional rift, Loki's deranged smirk vanished. His pale green face drained of color as he stared down at the solitary devil who had dismantled Asgard's greatest terror without drawing a single weapon. Across the stage, Odin slammed his heavy walking staff against the floor in thunderous approval, his booming laughter echoing above the dying wind.

"Well struck, boy of Phenex!" Odin bellowed, his one eye blazing with joyful battle lust. "By the roots of Yggdrasil, that is how a true warrior answers the beasts of winter!"

Riser looked up, his amber eyes locking onto the Asgardian god with cold, predatory amusement.

"Is this the best your cold north can muster, Loki?" Riser's voice rang across the silent hall like an iron gavel striking stone. "You brought dogs to a dragon's forge."

The northern god grit his teeth, his pale hands trembling with unvarnished fury as the spatial rift behind him fluctuated wildly under the pressure of Odin's single, crushing stare. Loki realized in that single heartbeat that his ambush had failed to produce terror. It had produced an executioner.

Across the balcony, Asia and Ravel let out long, trembling breaths, their fingers unclenching from their chests. Riser did not look back at the cheering gallery. He stood as an immovable pillar of gold and iron in the center of the hall, his breath steady, ready for whatever abomination the trickster god dared unleash next.
"""
with open(os.path.join(CH_DIR, "chapter_100.md"), "w", encoding="utf-8") as f:
    f.write(ch100_content)
print("  [✓] Chapter 100 expanded.")

# --- AUDIT BATCH 10 (Chapters 91-100) ---
print("\nAuditing Chapters 91-100...")
all_pass = True
for num in range(91, 101):
    fpath = os.path.join(CH_DIR, f"chapter_{num:03d}.md")
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()
    
    words = len(text.split())
    banned_found = [w for w in BANNED_WORDS if re.search(r"\b" + re.escape(w), text, re.IGNORECASE)]
    
    status = "PASS" if words >= 1000 and len(banned_found) == 0 else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"  Chapter {num:03d}: {words:,} words | Banned: {banned_found} | Status: {status}")

if all_pass:
    print("\nSUCCESS: Batch 10 (Chapters 91-100) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 10 failed verification.")
