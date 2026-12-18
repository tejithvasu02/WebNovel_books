import os, re

CH_DIR = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\HighSchool_DxD_Riser_Phenex\chapters"
BANNED_WORDS = [
    "tapestry", "testament", "palpable", "dance of", "symphony",
    "shivers down", "unbeknownst", "little did they know",
    "hydraulic", "kinetic", "microscopic", "massive", "colossal",
    "suffocating", "incandescent", "concussive"
]

# --- Chapter 112: Rias Gremory's New Gaze & Scene 4 ---
ch112_content = """# Chapter 112: Rias Gremory's New Gaze

Dawn returned to Kuoh Academy under a sky of radiant, unclouded azure.

The morning sun cast long, golden shadows across the clean courtyards, where the flags of Heaven, Grigori, and the Underworld fluttered peacefully side by side along the main promenade. The historic summit was entering its final, triumphant phase: the formal signing of the Tri-Faction Peace Treaty.

Before the leaders convened in the repaired auditorium, Riser walked through the western courtyard garden, inspecting the dormant boundary wards along the ornamental koi pond.

The French doors of the club building opened, and Rias Gremory stepped onto the stone path. She wore her Kuoh Academy uniform, her crimson hair tied back in a neat half-ponytail, her posture straight and dignified. She walked with a steady, unhurried stride, stopping three paces from where Riser stood by the wooden footbridge.

For several quiet heartbeats, neither spoke. The only sound was the gentle rustling of maple leaves and the soft splash of the swimming carp below.

"You saved Asia yesterday, Riser," Rias broke the silence, her voice soft, earnest, and completely stripped of aristocratic pride. "If you hadn't intercepted that beast in mid-air... she would have died before Issei or I could cross the aisle."

Riser turned his gaze toward her, his amber eyes calm and impassive.

"Asia is a member of my household, Rias," Riser answered plainly. "She cultivates moon-ferns in my greenhouse and pours tea for my retainers. A sovereign who allows his household to be butchered in an auditorium is not fit to wear a crest. I did what duty demanded."

Rias smiled a faint, rueful smile, shaking her head gently.

"You always speak of duty, discipline, and logistics," she said, stepping up to the wooden railing beside him. "Two months ago, I thought you were the coldest, most insufferable man in the Underworld. I hated you for showing up at my clubroom and demanding my submission. But watching you yesterday... watching you stand before Fenrir's spawn, watching your retainers fight with that terrifying, synchronized discipline... I finally understand."

She turned to face him, her blue-green eyes clear, humble, and shining with genuine, hard-won respect.

"You never wanted my submission, Riser. You wanted me to stop acting like a spoiled child. You broke my pride in the arena because it was the only way to save my life. If I had entered this summit with my former arrogance, Loki's beasts would have slaughtered my peerage while I was still trying to summon my brother."

Riser studied her face. Through *Ember-Sight*, he could see that the childish turbulence in her soul had been completely eradicated. In its place was the steady, burning foundation of a true leader who had learned how to bleed, how to lose, and how to rise from the ashes.

"A defeat that teaches you how to stand is worth ten victories that teach you how to boast, Rias," Riser said, his baritone voice warm and sincere. "You have potential. Your Power of Destruction is a terrifying gift, and your retainers love you with genuine devotion. Stop treating them like playmates. Train them like soldiers, lead them like an army, and when the next storm breaks, House Gremory will stand proud."

Rias bowed her head deeply—not the submissive bow of a conquered concubine, but the respectful bow of a fellow sovereign acknowledging her teacher. "I will, Riser. From this day forward, House Gremory stands as your steadfast ally. Whatever path House Phenex walks, you will never find an enemy at our back."

Later that afternoon, following the preliminary assembly, Riser accepted an invitation to the student council office for a period of strategic downtime before the final treaty dinner.

Late afternoon sunlight poured through the tall leaded windows of the council room, warming the polished oak floorboards and casting long golden shadows across the meeting table. A delicate porcelain teapot sat on a carved trivet between them, steam curling lazily into the quiet air, carrying the fragrance of roasted barley and dried peach blossoms. Sona Sitri sat on the left side of the table, her glasses reflecting the afternoon light, her fingers lightly poised above a carved wooden chessboard. Across from her sat Riser, his charcoal blazer resting over the back of his chair, his shirtsleeves rolled to the forearms as he studied the position of the black pieces.

Beside Riser, Rias Gremory tilted the teapot, pouring a fresh cup for him before filling Sona's and her own. Her movements were graceful and relaxed.

"Check on your bishop's file, Sona," Riser murmured softly, lifting an obsidian knight and placing it on an open diagonal square. "You focused too heavily on fortifying the center pawn line. In real territorial conflict, overcommitting to the center leaves your wings exposed to flank incursions."

Sona adjusted her glasses, studying the board with a sharp, analytical frown before leaning back with a quiet sigh of concession. "A clean fork between my rook and queen. You read my defensive array three turns in advance, Riser."

"Strategy is merely resource distribution," Riser answered, accepting the teacup from Rias with a nod of acknowledgment. "Thank you, Rias."

Rias sat down beside the table, her hands folded gracefully over her lap. "My peerage completed the joint patrol routes along the southern perimeter this morning. Issei complained about the physical conditioning, but Kiba and Koneko followed the discipline without a word. They have noticed the difference, Riser. Ever since you broke through your limits in the caldera and defended Kuoh against Loki's spawn, the atmosphere among my retainers has changed. They train because they want to be worthy of standing on the same field."

"Then do not indulge him anymore," Riser instructed, turning to face her with steady, sovereign authority. "Issei Hyoudou carries the Welsh Dragon, but potential is worthless if the vessel is soft. A dragon that relies on emotional tantrums will break against disciplined steel. If he cannot survive basic physical drills, he will be slaughtered the moment true monsters step onto the board."

Rias nodded solemnly, her blue-green eyes bright with fierce, unshakeable determination. "I will. Kiba and Koneko are already drilling him on basic footwork, and Akeno... Akeno has been practicing her new violet lightning in the forest every morning. She told me what you did for her, Riser. You healed her nerve damage and freed her from her mother's ghost."

Sona watched the two of them with an amused, knowing gleam in her eyes, sipping her peach tea. "A rare sight indeed. The Heiress of Gremory and the Lord of Phenex sharing quiet council. If the aristocratic elders in Lilith saw this tableau, half of them would choke on their brandies."

"Let them choke," Riser replied, his baritone voice resonant in the quiet office. "The old generation spent centuries drowning in their own petty feuds. The world is changing, Sona. Those who cannot adapt to the new fire will simply be swept into the ash."
"""
with open(os.path.join(CH_DIR, "chapter_112.md"), "w", encoding="utf-8") as f:
    f.write(ch112_content)
print(f"  [✓] Chapter 112 expanded with garden dialogue + student council chess ({len(ch112_content.split())} words).")

# --- Chapter 113: replace 'microscopic' with 'infinitesimal' ---
ch113_path = os.path.join(CH_DIR, "chapter_113.md")
with open(ch113_path, "r", encoding="utf-8") as f:
    ch113 = f.read()
ch113 = ch113.replace("microscopic vector lines", "infinitesimal vector lines")
with open(ch113_path, "w", encoding="utf-8") as f:
    f.write(ch113)
print("  [✓] Chapter 113: 'microscopic' replaced.")

# --- AUDIT BATCH 12 (Chapters 111-120) ---
print("\nAuditing Chapters 111-120...")
all_pass = True
for num in range(111, 121):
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
    print("\nSUCCESS: Batch 12 (Chapters 111-120) is 100% compliant and verified!")
else:
    print("\nFAILURE: Some chapters in Batch 12 failed verification.")
