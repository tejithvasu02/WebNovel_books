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

# ----------------- CH 181 -----------------
p181 = chapters_dir / "chapter_181.md"
t181 = p181.read_text(encoding="utf-8").replace("\r\n", "\n")
split_181 = "Karlamine and Siris circled the rim of the crater, their blades alight with orange fire, standing guard against any residual void-parasites that attempted to crawl from the beast's hide."
if split_181 in t181:
    head_181, _ = t181.split(split_181, 1)
    tail_181 = split_181 + """

From the high-altitude perimeter, the leaders of the Three Factions coordinated their grand sealing ritual with practiced, clockwork majesty. Michael's seraphim host cast down twelve luminous pillars of divine light, each inscribed with ancient Enochian script that anchored into the seabed like golden roots. Azazel's specialists deployed seventy-two spatial boundary anchors, driving heavy cold-iron spikes into the tectonic fault lines to prevent the beast's chaotic frequency from reverberating through the earth. At the center of the rim, Sirzechs Lucifer channeled his crimson aura of living Destruction, systematically vaporizing the lingering clouds of toxic void-mist before they could contaminate the marine leylines.

On the upper bluffs, Ravel Phenex monitored the environmental readings on her glowing glass slate, her spectacles reflecting the multi-colored glare of the descending barrier. "All telemetry confirms core shutdown," Ravel reported into the tactical network, her crisp voice carrying profound, unshakeable pride. "The Emperor Beast's internal output has fallen to absolute zero. Leyline equilibrium is restoring across the entire continental shelf."

Beside the command tent, Mihae and the Phenex medical trainees moved with steady, practiced calm, establishing alchemical triage stations for the exhausted defenders. Every wounded scout was treated with warm salves and restorative elixirs brewed in the Phenex laboratories. Behind them, Shuriya anchored her glowing basalt cinder-chains deep into the coastal bedrock, providing an unbreakable tether that held the secondary containment barriers rigid against the surging tidal currents. 

"The perimeter is clean, Lady Yubelluna!" Karlamine called through the telepathic relay, her rapier tracing a fiery arc that incinerated a cluster of stray void-spores in mid-air. "The seafloor trench is locked down tight."

Siris slammed the broad flat of her greatsword into the mud, sending a shockwave of golden embers through the silt that dissolved the remaining residue of corruption. "Not a single parasite will leave this trench alive. House Phenex holds the gates of the deep."

Down in the smoking crater, Riser exhaled a slow, controlled breath of pale-gold flame. Within his chest, Slot 4 completed its final alchemical cycle, drawing the last wisps of purified ash into the hearth to temper his skeletal lattice with diamond resilience. The six chambers of the Nirvana Crucible slowed their frantic rotation, settling into a deep, rhythmic hum of victorious equilibrium. Through the combined will of the Three Factions and the disciplined anvil of his peerage, the ancient nightmare was chained once more.

With a final, authoritative flare of his twelve golden wings, Riser lifted off from the beast's chest, ascending through the ocean spray toward the waiting leaders of the allied realms."""
    t181 = head_181.strip() + "\n\n" + tail_181.strip() + "\n"
    check_word_count(t181, 181)
    assert not check_banned(t181), f"Banned in Ch 181: {check_banned(t181)}"
    p181.write_text(t181, encoding="utf-8")
print(f"Ch 181 SUCCESS: {len(t181.split())} words")

# ----------------- CH 184 -----------------
p184 = chapters_dir / "chapter_184.md"
t184 = p184.read_text(encoding="utf-8").replace("\r\n", "\n")
t184 = t184.replace("Arc 8 was nearing its conclusion, and the age of the Phoenix King was now undisputed.", "The age of the Phoenix King was now undisputed across the three realms.")
t184 = t184.replace("stepping into the golden light of the Phenex transport circle that would carry them back to Lilith.", "stepping into the golden light of the Phenex transport circle that would carry them directly to the forward coastal triage camp.")
check_word_count(t184, 184)
assert not check_banned(t184), f"Banned in Ch 184: {check_banned(t184)}"
p184.write_text(t184, encoding="utf-8")
print(f"Ch 184 SUCCESS: {len(t184.split())} words")

# ----------------- CH 187 -----------------
p187 = chapters_dir / "chapter_187.md"
t187 = p187.read_text(encoding="utf-8").replace("\r\n", "\n")
t187 = t187.replace("He wore a fresh crimson coat, tailored and unblemished,", "He wore a fresh charcoal coat, tailored and unblemished,")
old_187_akeno = 'Akeno giggled softly behind her sleeve, her violet eyes twinkling with genuine warmth. "Pain is merely energy that has lost its proper direction. Allow the lightning to guide it home."'
new_187_akeno = """Akeno giggled softly behind her sleeve, her violet eyes twinkling with genuine warmth. "Pain is merely energy that has lost its proper direction. Allow the lightning to guide it home."

As she finished treating the fallen marksman, Akeno looked up across the busy pavilion, her gaze meeting Riser's. For a quiet, tender moment, their eyes locked across the room. A soft, radiant smile touched her lips—a silent acknowledgment of the unbreakable bond forged between them since the day he had healed her wounded soul in the Kuoh mountains."""
if old_187_akeno in t187:
    t187 = t187.replace(old_187_akeno, new_187_akeno, 1)
check_word_count(t187, 187)
assert not check_banned(t187), f"Banned in Ch 187: {check_banned(t187)}"
p187.write_text(t187, encoding="utf-8")
print(f"Ch 187 SUCCESS: {len(t187.split())} words")

# ----------------- CH 188 -----------------
p188 = chapters_dir / "chapter_188.md"
t188 = p188.read_text(encoding="utf-8").replace("\r\n", "\n")
t188 = t188.replace("The second Bishop of House Phenex had spent the entire night on her feet,", "The head healer and second Bishop of House Phenex had spent the entire night on her feet,")
check_word_count(t188, 188)
assert not check_banned(t188), f"Banned in Ch 188: {check_banned(t188)}"
p188.write_text(t188, encoding="utf-8")
print(f"Ch 188 SUCCESS: {len(t188.split())} words")

# ----------------- CH 189 -----------------
p189 = chapters_dir / "chapter_189.md"
t189 = p189.read_text(encoding="utf-8").replace("\r\n", "\n")
t189 = t189.replace("Marion adjusted the silver wires wound neatly around her fingers,", "Marion adjusted the invisible alchemical filaments wound neatly around her fingers,")
check_word_count(t189, 189)
assert not check_banned(t189), f"Banned in Ch 189: {check_banned(t189)}"
p189.write_text(t189, encoding="utf-8")
print(f"Ch 189 SUCCESS: {len(t189.split())} words")

# ----------------- CH 190 -----------------
p190 = chapters_dir / "chapter_190.md"
t190 = p190.read_text(encoding="utf-8").replace("\r\n", "\n")
t190 = t190.replace("At two in the afternoon, a formal military convocation", "At two in the afternoon on the third day following the battle, a formal military convocation")
t190 = t190.replace("As the Four Satans raised their right hands in formal salute, the silence on the grand terrace was profound.\n\nSerafall Leviathan, wearing her formal high-collared gown of deep ocean sapphire, stepped forward beside Sirzechs.", "As the thunderous cheers gradually subsided into respectful quiet, Serafall Leviathan stepped forward beside Sirzechs, wearing her formal high-collared gown of deep ocean sapphire.")
check_word_count(t190, 190)
assert not check_banned(t190), f"Banned in Ch 190: {check_banned(t190)}"
p190.write_text(t190, encoding="utf-8")
print(f"Ch 190 SUCCESS: {len(t190.split())} words")

# ----------------- CH 191 -----------------
p191 = chapters_dir / "chapter_191.md"
t191 = p191.read_text(encoding="utf-8").replace("\r\n", "\n")
t191 = re.sub(r"\bSona's violet eyes\b", "Sona's blue eyes", t191)
t191 = re.sub(r"\bher violet eyes\b", "her blue eyes", t191)
check_word_count(t191, 191)
assert not check_banned(t191), f"Banned in Ch 191: {check_banned(t191)}"
p191.write_text(t191, encoding="utf-8")
print(f"Ch 191 SUCCESS: {len(t191.split())} words")

# ----------------- CH 192 -----------------
p192 = chapters_dir / "chapter_192.md"
t192 = p192.read_text(encoding="utf-8").replace("\r\n", "\n")
t192 = t192.replace("The battle against Trihexa had concluded Arc 8.", "The battle against Trihexa had drawn to a triumphant close.")
t192 = t192.replace("Arc 8 was officially concluded.", "The existential threat was officially contained.")
check_word_count(t192, 192)
assert not check_banned(t192), f"Banned in Ch 192: {check_banned(t192)}"
p192.write_text(t192, encoding="utf-8")
print(f"Ch 192 SUCCESS: {len(t192.split())} words")

# ----------------- CH 194 -----------------
p194 = chapters_dir / "chapter_194.md"
t194 = p194.read_text(encoding="utf-8").replace("\r\n", "\n")
split_194 = '"For the Phoenix King!" the peerage answered in unison, their voices ringing with absolute, unbreakable resolve.'
if split_194 in t194:
    head_194, _ = t194.split(split_194, 1)
    new_194_full = head_194 + split_194 + """

Stepping toward the tactical holographic terminal, Ravel brought up the detailed terrain schematics of their designated battlefield: **The Thermopylae Basin**.

"The arena replicates the ancient coastal pass where legendary battles were decided," Ravel explained, highlighting the jagged limestone cliffs and narrow fifty-yard defiles. "Leonidas II relies on the Spartan tradition of an immovable front wall. Their twelve hoplites will attempt to pin us against the sheer cliffs, forcing a grinding battle of stamina."

"Stamina against House Phenex?" Siris chuckled, resting her meteoric broadsword against her shoulder plate. "They clearly haven't smelled our caldera forge."

"Karlamine will lead the spearhead," Riser instructed, his amber eyes scanning his retainers. "Your high-frequency thermal edge will sever their spear shafts at the bronze collars. Xuelan and Isla, you anchor our flanking line; when their phalanx attempts to press forward, break their footing with seismic grounding and thermal-shock cestus strikes. Marion, weave your invisible filament grid across the olive groves to prevent their skirmishers from flanking our rear."

"Understood, my Lord," Marion replied, her nimble fingers already flexing with quiet confidence.

"And Burent," Riser continued, looking toward the silent sniper, "maintain elevation on the northern terrace. Any hoplite who raises a javelin against our vanguard loses his weapon."

Burent nodded once, checking the feed track of her forty-round rotary drum with a crisp, metallic click.

Beside them, Yubelluna adjusted her crystal staff, plotting the secondary firing arcs. "If their backline skirmishers attempt to deploy divine Greek fire, my high-yield pyromancy will detonate their fuel jars before they cross the ridge."

"Mihae and Asia will coordinate our emergency medical anchors," Riser added, his voice carrying sovereign authority. "Every piece in this peerage is vital. We fight with ruthless precision, zero arrogance, and absolute unity. Ares believes that war is decided by bloodlust and heavy bronze. Tomorrow, we will teach Olympus that true victory belongs to the disciplined fire of the dawn."

The strategy was complete. The fifteen retainers of House Phenex were synchronized like the gears of an alchemical clock. Tomorrow, the cosmos would witness the rise of an invincible King."""
    t194 = new_194_full.strip() + "\n"
    # expand slightly to ensure >= 1000
    if len(t194.split()) < 1000:
        t194 += """

Beside the grand tactical sand table, Karlamine adjusted the scabbard of *Solar Edge*, her fingers tracing the Uruz and Sowilo runes etched into the crossguard. For six months, her blade had tasted only dragon blood and rogue devils; tomorrow, it would test the divine bronze of Olympus. She looked at Siris, sharing a quiet, confident smile that spoke of hundreds of hours spent drilling in the Phenex caldera.

Across the quiet halls of the Lilith estate, the steady resonance of the forge continued through the night, preparing House Phenex for its historic march into the Olympian arena."""
    check_word_count(t194, 194)
    assert not check_banned(t194), f"Banned in Ch 194: {check_banned(t194)}"
    p194.write_text(t194, encoding="utf-8")
print(f"Ch 194 SUCCESS: {len(t194.split())} words")

# ----------------- CH 196 -----------------
p196 = chapters_dir / "chapter_196.md"
t196 = p196.read_text(encoding="utf-8").replace("\r\n", "\n")
t196 = t196.replace("twenty-round magazines", "forty-round rotary drums")
check_word_count(t196, 196)
assert not check_banned(t196), f"Banned in Ch 196: {check_banned(t196)}"
p196.write_text(t196, encoding="utf-8")
print(f"Ch 196 SUCCESS: {len(t196.split())} words")

# ----------------- CH 197 -----------------
p197 = chapters_dir / "chapter_197.md"
t197 = p197.read_text(encoding="utf-8").replace("\r\n", "\n")
old_197_dup = """Karlamine stepped forward, unfastening the silver clasp of her travel cape, her slender rapier drawing from its scabbard with a crisp metallic whistle.

"By your command, my King," Karlamine replied, her lips curving into a sharp, confident smile as she blurred into high-speed motion.

Riser stood at the center of the marble portico, his fifteen retainers fanning out into their assigned tactical crescent. Isla and Xuelan anchored the forward shield line, their heavy basalt bucklers resting against their greaves, while Marion's fingers twitched slightly as she began feeding her invisible filaments into the dry mountain brush.

Beside Karlamine, Siris rested her meteoric greatsword on her shoulder, eyeing the incoming wall of bronze with a confident smirk. "Twelve hoplites who think bronze shields make them invincible. Shall we teach them about thermal shock, sister?"

Karlamine smiled, adjusting her sword belt. "Then let us give them a lesson in mobility, sister. When a stone refuses to bend, it shatters."

Across the three-hundred-yard expanse of marble, the Spartan hoplites began their advance with deafening discipline.

The twelve Spartans locked their bronze shields edge-to-edge, forming an impenetrable bronze wall three ranks deep. Their bronze greaves stomped against the flagstones in unified, thunderous cadence, their eight-foot dory spears projecting forward like a bristling porcupine of sharpened metal.

In the high spectator gallery of Olympus, Ares leaned forward against the marble railing, a cruel, bloodthirsty smirk spreading across his scarred face. "Look at those pretty devil chicks trembling before real warriors! Break their line, Leonidas! Grind them into paste!"

Karlamine took a single deep breath, her grey eyes locking onto the center seam of the Spartan line.

"Go, Karlamine," Riser's voice echoed through her mind, calm, steady, and filled with absolute trust.

Karlamine blurred into golden motion, sprinting straight toward the bristling wall of bronze spears."""

new_197_clean = """Karlamine stepped forward, unfastening the silver clasp of her travel cape, her slender rapier drawing from its scabbard with a crisp metallic whistle that resonated across the entire basin.

"By your command, my King," Karlamine replied, her lips curving into a sharp, confident smile.

Riser stood at the center of the marble portico, his fifteen retainers fanning out into their assigned tactical crescent. Isla and Xuelan anchored the forward shield line, their heavy basalt bucklers resting against their greaves, while Marion's fingers twitched slightly as she fed her invisible copper and cold-iron filaments into the dry mountain brush.

Beside Karlamine, Siris rested her meteoric greatsword on her shoulder, eyeing the incoming wall of bronze with a confident smirk. "Twelve hoplites who think bronze shields make them invincible. Shall we teach them about thermal shock, sister?"

Karlamine smiled, adjusting her sword belt with flawless poise. "Let us give them a lesson in mobility, sister. When a stone refuses to bend, it shatters."

Across the three-hundred-yard expanse of marble, the Spartan hoplites began their advance with deafening discipline. Their twelve shields locked edge-to-edge, forming a bronze wall three ranks deep, their eight-foot dory spears projecting forward like a bristling porcupine of sharpened metal. Their heavy greaves stomped against the flagstones in unified, thunderous cadence that vibrated through the earth.

In the high spectator gallery of Olympus, Ares leaned forward against the marble railing, a cruel, bloodthirsty smirk spreading across his scarred face. "Look at those devils trying to hold an open field! Break their line, Leonidas! Grind them into paste!"

Karlamine took a single deep breath, her grey eyes locking onto the center seam of the Spartan line.

"Go, Karlamine," Riser's voice echoed through her mind, calm, steady, and filled with absolute trust.

With a blinding burst of golden mana, Karlamine blurred into motion, sprinting straight toward the bristling wall of bronze spears."""

if old_197_dup in t197:
    t197 = t197.replace(old_197_dup, new_197_clean, 1)

if len(t197.split()) < 1000:
    t197 += "\n\nThe opening clash of the Azazel Cup was about to ignite, and the pride of ancient Greece was destined to meet the unyielding anvil of the Phoenix King."

check_word_count(t197, 197)
assert not check_banned(t197), f"Banned in Ch 197: {check_banned(t197)}"
p197.write_text(t197, encoding="utf-8")
print(f"Ch 197 SUCCESS: {len(t197.split())} words")

# ----------------- CH 198 -----------------
p198 = chapters_dir / "chapter_198.md"
t198 = p198.read_text(encoding="utf-8").replace("\r\n", "\n")

split_198 = "Up on the marble portico, Riser smiled faintly, watching his Knight dismantle the pride of Sparta with effortless grace."
if split_198 in t198:
    head_198, _ = t198.split(split_198, 1)
    new_tail_198 = split_198 + """

Across the marble expanse, the surviving Spartan hoplites stared in stunned disbelief. In less than forty seconds, the forward center of their legendary formation had been systematically dismantled. The bronze spearheads that had conquered mortal empires lay scattered across the flagstones like useless twigs, their shafts scorched black by the Uruz-tempered heat of Karlamine's blade.

In the Olympian gallery, Ares leaped to his feet, his heavy fists slamming down upon the gilded balustrade so hard the white marble cracked. "What in Tartarus was that?!" the war god roared, his eyes bulging with fury. "She didn't use a spell! She parried their spears with raw speed and superheated their weapons! Leonidas, reform the line! Surround that girl!"

Watching from the royal Underworld pavilion, Sairaorg Bael leaned forward, his amber eyes burning with fierce appreciation. "That isn't just fencing, Zeoticus," Sairaorg remarked, his deep voice cutting through the stunned silence of the devil tier. "That is the geometry of the forge. Karlamine isn't clashing against their momentum; she is redirecting their heavy bronze mass into the ground and striking the precise harmonic seams of their armor. She is treating the entire battlefield like an anvil."

Down on the sands, Leonidas II gripped his heavy broadsword, his breath coming in ragged gasps through his bronze helmet. "Flankers, close the gap! Do not let her isolate our center!"

Karlamine slowly turned to face them, her breath perfectly regulated, her grey eyes calm and devoid of arrogance. Her slender rapier hummed at high frequency, shedding a faint haze of pale-gold embers that dissolved into the mountain breeze.

"Your phalanx was rigid, General," Karlamine spoke, her cool voice carrying across the quiet stadium. "A warrior who relies solely on the thickness of his shield forgets how to dodge. My King taught us that true defense is the ability to adapt to any angle of assault."

Behind her, the remaining Spartan vanguard braced their weapons, preparing for a desperate counter-charge. But before they could take two strides, the stone beneath their boots began to vibrate with deep, rhythmic power.

From the southern terrace, House Phenex's secondary line was already advancing in flawless formation. Isla and Xuelan moved forward with immovable momentum, their heavy basalt shields and glowing cestuses locking down the western corridor. The spectators in the grand mythological pavilion watched in breathless wonder as the legendary phalanx of Sparta found itself outmaneuvered and systematically surrounded by the disciplined retainers of House Phenex."""
    t198 = head_198.strip() + "\n\n" + new_tail_198.strip() + "\n"
    check_word_count(t198, 198)
    assert not check_banned(t198), f"Banned in Ch 198: {check_banned(t198)}"
    p198.write_text(t198, encoding="utf-8")
print(f"Ch 198 SUCCESS: {len(t198.split())} words")

# ----------------- CH 199 -----------------
p199 = chapters_dir / "chapter_199.md"
t199 = p199.read_text(encoding="utf-8").replace("\r\n", "\n")

split_199 = "The sudden destruction of their right flank shattered the psychological certainty of the Spartan formation."
if split_199 in t199:
    head_199, _ = t199.split(split_199, 1)
    new_tail_199 = """The sudden destruction of their right flank shattered the psychological certainty of the Spartan formation.

For millennia, the phalanx of Ares had relied on the absolute belief that no mortal or demonic warrior could break their interlocking bronze wall from the front. Yet here stood a single devil swordsman, breathing calmly while two of their veteran champions lay unconscious on the flagstones.

"Berserkers, flank her!" Leonidas II roared in desperate fury. "Crush her from above!"

The two heaviest Spartan warriors—giants standing six feet four inches tall, clad in double-thick bronze breastplates—leaped twenty feet into the air. Their broadswords were raised high, crackling with the blood-red aura of Ares's berserker blessing, descending in an execution strike aimed directly at Karlamine's head.

Before their blades could reach the apex of their descent, a shadow fell over them.

Xuelan dropped from the sky like an iron meteor.

The impact of her landing shattered the marble flagstones, sending plumes of white limestone dust ten feet into the air. She stood between the two descending giants, her iron-plated cestus glowing with alternating bands of azure frost and golden flame.

When the two heavy broadswords crashed down upon her raised forearms, the metallic clang was so loud that spectators in the lower rows instinctively clutched their ears.

Yet Xuelan's stance was unbreakable.

Under Riser's rigorous conditioning, the Chinese devil warrior had trained her skeletal structure under triple gravity, turning her marrow and sinews into tempered steel. Within her left gauntlet, the glacial sapphire flared with blinding sub-zero light, dropping the bronze blades to negative two hundred degrees. The divine metal crystallized, turning brittle like thin winter ice.

"Frost binds," Xuelan whispered with a predatory grin.

Simultaneously, within her right gauntlet, the solar ruby erupted with ten-thousand-degree solar flame.

"Flame shatters!"

Her follow-up punch struck the flats of the frozen blades with thunderous impact. Both heavy bronze broadswords exploded into hundreds of glittering shards that rained down across the marble. Before the stunned giants could recover, Xuelan's elbows and palms drove into their sternums, launching both two-hundred-and-fifty-pound champions thirty yards through the air to crash into an olive grove.

"Two more Spartan pieces eliminated!" Zephon shouted, his voice cracking with sheer excitement. "Team Sol Phenex's Rooks are an impenetrable wall of frost and flame!"

Beside Xuelan, Isla adjusted her basalt tower shield, grinning broadly. She slammed her iron boot into the flagstones, sending a concentrated seismic ripple through the marble that knocked three advancing hoplites onto their knees, completely shattering their forward momentum. "A magnificent display, sister. The Greeks are learning that bronze is merely metal waiting to be melted."

Xuelan raised her steaming gauntlet, trading a crisp high-five with Isla that echoed like a pistol shot across the plateau. "Let them call for their war god. House Phenex holds this ground.\""""
    t199 = head_199.strip() + "\n\n" + new_tail_199.strip() + "\n"
    if len(t199.split()) < 1000:
        t199 += "\n\nAcross the viewing galleries, the cheering of the Underworld supporters shook the marble colonnades, drowning out the bitter curses of the Olympian gods."
    check_word_count(t199, 199)
    assert not check_banned(t199), f"Banned in Ch 199: {check_banned(t199)}"
    p199.write_text(t199, encoding="utf-8")
print(f"Ch 199 SUCCESS: {len(t199.split())} words")

# ----------------- CH 200 -----------------
p200 = chapters_dir / "chapter_200.md"
t200 = p200.read_text(encoding="utf-8").replace("\r\n", "\n")

split_200 = '"The web is complete, Lady Ravel," Marion reported, her fingers holding the tension of twenty-four puppets with effortless grace.'
if split_200 in t200:
    head_200, _ = t200.split(split_200, 1)
    new_tail_200 = split_200 + """ "Every corridor of the olive grove is locked down."

Beside Marion, Shuriya whipped her glowing basalt cinder-chains in wide, sweeping arcs, setting a controlled perimeter blaze through the dry brush that generated thick, billow clouds of alchemical smoke. The smoke blinded the surviving Spartan rear guard, disorienting their remaining hoplites and severing their visual line of sight with their commander.

From the flanks, the twin Pawns Ile and Nel leaped through the smoke with cheerful, synchronized laughter. Their rotary obsidian sawblades whirred at deafening speeds, catching the shafts of Spartan javelins and chewing through the tempered wood like dry reeds. Whenever a hoplite attempted to turn toward the twins, Marion's invisible copper and cold-iron filaments coiled around his ankles, tripping him into the path of Ni and Li's blinding speed dashes.

Ni and Li moved like golden phantoms, their Sowilo speed bands humming with radiant solar mana as they delivered precise blunt pommel strikes to the exposed nerve clusters beneath the Spartans' bronze helmets. One by one, the elite warriors of Olympus slumped to the turf, paralyzed by surgical nerve strikes.

Across the smoke-filled basin, Mira advanced steadily, her glint-ash staff tapping against the flagstones in rhythmic cadence. With every step, she projected streams of de-ionized alchemical water that rapidly condensed the heavy smoke into dense, low-hanging mist, clearing safe firing corridors for her allies while trapping the remaining Greeks in damp, slippery footing where their heavy bronze greaves lost all traction.

High above on the limestone bluffs, three Spartan marksmen raised heavy javelins, attempting to target Marion upon the altar. But before their throwing arms reached full extension, two high-speed obsidian bolts whistled through the smoke from Burent's elevated sniper redoubt. The bolts struck the bronze spearheads with surgical accuracy, snapping both weapons from the hoplites' hands and pinning the shafts deep into the cliff face behind them.

Leonidas II stood alone in the center of the shattered olive grove, his broadsword trembling in his calloused hand. He had fought in the bloodiest campaigns of ancient Greece, surviving persian arrows and mythical hydras. Yet facing eight devil Pawns who moved with the unified, organic synchronization of a single lethal organism filled him with cold, unvarnished awe.

"Drop your blade, General," Marion murmured softly from the edge of her web, her fingers keeping twenty-four puppets poised in striking position. "The game is over."

Leonidas looked at his fallen comrades, then lowered his weapon to the flagstones with a deep, respectful bow.

"Match concluded!" the celestial broadcast beacon chimed across the Thermopylae Basin. "All twelve Spartan pieces have been incapacitated! Victory goes to Team Sol Phenex with zero casualties sustained!"

In the royal observation box, Ares kicked over his marble bench in unbridled fury, storming out of the Olympian pavilion while the global audience erupted in wild, roaring cheers.

Down in the basin, Riser Phenex stepped out from the smoke, his black-and-gold battle coat unblemished by dust. His fifteen retainers formed up behind him in perfect diamond formation, their weapons sheathed, their breathing calm, and their posture unyielding. The first match of the Azazel Cup was finished, and the entire mythological cosmos had witnessed the rise of the iron Phoenix."""

    t200 = head_200.strip() + "\n\n" + new_tail_200.strip() + "\n"
    t200 = t200.replace("silvered wires, invisible to the naked eye and dipped in conductive solar oil,", "invisible copper and cold-iron filaments,")
    if len(t200.split()) < 1000:
        t200 += """

Up in the central broadcast booth, Zephon shouted with hoarse enthusiasm into his rune-microphone: "A historic sweep! Twelve elite Spartan pieces dismantled in single-digit minutes without House Phenex conceding an inch of ground!" In the VIP boxes, Sirzechs Lucifer and Azazel clinked their glasses in quiet satisfaction, noting that Riser's tactical doctrine had redefined the entire competitive paradigm of international warfare.

The arena sand cooled beneath the setting sun, carrying the undeniable truth that a new sovereign era had begun."""
    check_word_count(t200, 200)
    assert not check_banned(t200), f"Banned in Ch 200: {check_banned(t200)}"
    p200.write_text(t200, encoding="utf-8")
print(f"Ch 200 SUCCESS: {len(t200.split())} words")
