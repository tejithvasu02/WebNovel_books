import sys, os
BASE = r"c:\Users\Tejith\Downloads\books web scraping\generated_novels\One_Piece_x_HighSchool_DxD"
sys.path.insert(0, BASE)
from engine_revision import audit_and_save_chapter

ch = {}

# Ch 15, 16, 17 are already saved.
with open(os.path.join(BASE, "revised_chapters", "chapter_015.md"), "r", encoding="utf-8") as f:
    ch[15] = f.read()
with open(os.path.join(BASE, "revised_chapters", "chapter_016.md"), "r", encoding="utf-8") as f:
    ch[16] = f.read()
with open(os.path.join(BASE, "revised_chapters", "chapter_017.md"), "r", encoding="utf-8") as f:
    ch[17] = f.read()

# ==============================================================================
# CHAPTER 18: The Navigator's Chart of Impossible Seas (Expanded to 1,200+ words)
# ==============================================================================
ch[18] = """
Inside the Occult Research Club, Nami had converted Rias's polished mahogany desk into a full-scale tactical cartography center.

Reams of parchment, brass drafting rulers, magnetic dividers, and printed satellite topographical maps of the Kuoh prefecture lay spread across the dark wood, held flat by heavy brass paperweights, ink bottles, and half-empty porcelain teacups. The sharp scent of drafting ink, cedar shavings, and graphite filled the corner of the parlor, blending with the steady sound of cold rain tapping against the leaded-glass windows.

Rias and Akeno sat on the high-backed leather sofa nearby, watching in quiet fascination as the young navigator drew intricate logarithmic curves, thermal gradients, and cross-hatched wind corridors across a blank naval chart.

"Look at this pressure gradient," Nami said, tapping the northern mountain ridge with the brass tip of her drafting dividers. "You told me the northern hills were an ordinary nature preserve, but the atmospheric readings tell a completely different story. The barometric pressure drops four millibars every two hundred meters as you approach this summit. That doesn't happen naturally in coastal regions unless there's an artificial vortex or a heavy subterranean thermal siphon."

"The abandoned church," Rias said, leaning forward, her scarlet hair tumbling over her shoulder. "That is where Dohnaseek and his rogue cell are holed up. Raynare confirmed they are maintaining ritual wards there."

"It's not just a hideout; it's a meteorological lightning rod," Nami explained, her pencil sketching a series of concentric rings around the church coordinates. "Look at the prevailing wind currents coming in from the bay. The warm, salt-crusted maritime air hits the limestone cliffs and is funneled directly through this narrow valley corridor. But instead of rising over the crest into the high atmosphere, the air is being drawn downward into a subterranean siphon. Something beneath that foundation is pulling in cool air to vent high-heat magical machinery."

"The underground crypt," Issei noted, stepping up behind Nami's chair and leaning over the map. "Raynare mentioned an old catacomb beneath the altar. They're using the natural draft to vent the heat from their magical extraction devices and cooling coils. If they didn't, the heat buildup would cook the building from the inside out."

"Exactly," Nami smiled, clearly pleased that someone understood the mechanical implications of her charts. "And because the cold air is being pulled downward into the hollows, there is a permanent inversion layer resting over the forest canopy between midnight and dawn. Do you know what that means for your raid?"

"Sound and scent are trapped near the ground," Issei answered immediately, his eyes narrowing with tactical focus. "Any explosive noise or flash of light inside that valley will echo horizontally through the tree trunks rather than rising into the upper atmosphere. The Sitri council's surveillance wards in Kuoh Town won't register a thing until the inversion layer breaks at sunrise."

Rias exchanged an astonished look with Akeno. "We have lived in this territory for over three years, and our house surveyors never discovered that natural dampening corridor. They simply assumed the mist was caused by mountain springs."

"That's because your surveyors look at magic, while I look at the sky," Nami said with a proud toss of her orange hair. "Nature doesn't care about devils or angels; wind, humidity, and barometric pressure always obey physics. When you spend months navigating the Grand Line, where sea currents flow uphill and islands create their own weather systems, a little mountain valley is child's play."

She turned the chart ninety degrees, pointing her ruler toward the southern industrial zone along the canal.

"Now look at the Seventh Ward," Nami continued, her tone growing serious as she tapped a cluster of grey grid squares. "The old chemical refinery. I noticed an abnormal heat plume on the thermal satellite prints from yesterday afternoon. It's too hot to be an abandoned warehouse, but too low to be active industrial manufacturing. It looks like a high-density subterranean boiler running around the clock."

"The distillation vats," Issei said, his jaw tightening as his amber eyes hardened. "Raynare mentioned they were attempting to synthesize artificial devil fruit factors using Cocytus brine smuggled from the Underworld. If they have industrial boilers running in that refinery, they're preparing a mass batch of mutant stray beasts to overwhelm Kuoh."

"If those vats rupture," Rias warned, her aristocratic composure sharpening into cold dread, "the mutagenic runoff will leak directly into the municipal water table. Half of Kuoh would be poisoned by demonic toxins within forty-eight hours. The human population would suffer irreversible biological corruption."

"Then we don't wait for them to finish the brew," Issei stated flatly.

He reached down, planting his palm squarely over the refinery coordinates on the map.

"We split our forces into two synchronized strikes," Issei outlined the plan with crisp, decisive authority. "The refinery must be dismantled first, tonight, before they can distribute the mutagen to their forward cells. Once the factory is reduced to twisted metal and slag, we pivot immediately to the northern church before Dohnaseek can extract Asia Argento's Sacred Gear."

"Who takes the refinery?" Rias asked, looking up at him with steady eyes.

"Luffy, Zoro, Sanji, and I," Issei answered without hesitation. "The Straw Hats know how to break heavy machinery and demolish industrial fortifications. We hit the facility from the roof, neutralize the guards, and smash the vats before they can seal the blast doors."

"And the Gremory peerage?" Kiba asked, stepping forward from the weapon rack where he had finished strapping on his leather scabbard.

"You, Koneko, and Akeno hold the perimeter," Issei directed. "Seal the drainage outlets along the canal so no contaminated brine escapes into the river. If any stray devils manage to crawl out of the burning wreckage, put them down before they can reach the civilian wards."

Rias stood up from the sofa, smoothing her skirt with an air of absolute command. "The House of Gremory approves the battle plan. Akeno, prepare the cloaking talismans. Kiba, sharpen your silver blades. Tonight, we purge the blight from Kuoh."

Nami rolled up her charts, sliding them into a protective leather tube. "Be careful out there, Issei. Men who experiment on monsters usually have a nasty surprise waiting in the basement."

"Let them bring whatever surprises they have," Issei said, turning toward the doorway where Luffy was already strapping on his sandals with a broad, fearless grin. "We have a dragon and a rubber captain. Their little factory doesn't stand a chance."
"""

# ==============================================================================
# CHAPTER 19: Shadows in the Industrial Ward (Expanded to 1,200+ words)
# ==============================================================================
ch[19] = """
The Seventh Ward of Kuoh was a graveyard of rusted corrugated iron, shattered concrete silos, and stagnant chemical runoff.

Abandoned a decade ago following a catastrophic industrial fire, the district was cordoned off from the mundane world by high chain-link fences topped with coils of rusted razor wire. Warning placards faded by acid rain warned of toxic soil, asbestos contamination, and structural collapse. To the human authorities, it was an urban blight best left untouched until municipal redevelopment funds materialized. To the supernatural underworld, it was the perfect staging ground for an illegal military laboratory.

A cold, greasy drizzle fell from the pitch-black sky, slicking the cracked asphalt as Issei led the strike team through a breach in the eastern perimeter fence. The mud here was thick with industrial oil, sticking to their boots and smelling of sulfur, burnt insulation, and stagnant rainwater.

Beside him, Luffy walked casually with his hands tucked into his shorts pockets, his straw hat pulled low against the driving rain. His rubber soles made barely a squelch as he stepped lightly over tangled coils of discarded copper wire. Behind them came Zoro, his three swords clicking softly against his thigh with each stride, his green coat trailing behind him like a dark banner, and Sanji, who shielded the glowing tip of his cigarette beneath his cupped palm to prevent the ember from hissing in the wet wind.

Issei closed his eyes, sinking into a low crouch behind a row of rusted concrete barriers. He took a slow, measured breath, extending his Observation Haki across the four-block refinery complex.

The sensory information flooded his consciousness in sharp, distinct ripples: eight sentries posted along the iron catwalks of the central distillation tower, three armed patrols circling the perimeter alleyways in tight two-man formations, and deep beneath the main warehouse, a dense cluster of frantic, agitated life-forces—beasts with erratic, unnatural heartbeats suspended in pressurized fluid.

"Eight sentries on the upper catwalks," Issei whispered, opening his eyes and signaling for the team to halt beneath the shadow of a rusted oil cistern. "Armed with automatic carbines and low-grade light spear talismans. Stray devils working under fallen angel contracts. They have clear sightlines over the central courtyard."

"Snipers," Sanji noted, exhaling a thin stream of blue smoke into the wet night air. "High ground, interlocking firing arcs across the open yard. If we step into the courtyard, they'll turn the asphalt into a slaughterhouse before we can cross fifty yards."

"Leave the birds in the tower to me," Sanji said, his black leather shoes grinding lightly against the gravel as he rotated his ankle. "I'll take the exterior maintenance ladder and silence them before they can reach the alarm sirens. They won't even hear the snap of their own ribs."

"I'll clear the perimeter patrols," Zoro grunted, his thumb resting on the circular iron guard of Sandai Kitetsu. "Three groups of two. They're sloppy. Walking in straight lines, complaining about their gambling debts and shivering in the rain. It won't take thirty seconds to put them to sleep."

"And what about us?" Luffy asked, pointing between himself and Issei with a wide, toothy grin that flashed white in the dark.

"You and I take the main warehouse roof," Issei answered, pointing toward the corrugated roof of the central processing plant. "The distillation vats are housed in the central floor beneath the reinforced skylights. When Zoro and Sanji give the signal, we drop through the glass and smash the control consoles before the alchemists can dump the mutagen into the city sewers."

"Sounds like fun!" Luffy chuckled, cracking his knuckles with a sound like snapping dry twigs. "Let's smash the whole building flat!"

Sanji glanced at his watch. "Three minutes to position. Don't make a sound until the tower lights flicker."

With a sudden, ghost-like sprint that left barely a ripple in the oily puddles, Sanji vanished into the dark shadows beneath the overhead steam pipes. Seconds later, Zoro melted into the alleyway between two towering storage tanks, moving with the silent, predatory grace of a hunting tiger stalked across wet leaves.

Issei and Luffy scaled the rusted iron ladder on the eastern wall of the main warehouse, their boots finding silent, sure purchase on the corroded rungs.

Reaching the flat corrugated roof, they crouched low behind a row of heavy industrial ventilation hoods. The cold rain plastered Issei's dark hair against his forehead, but inside his chest, his blood was burning with focused heat. He glanced down at his left arm. Beneath his sleeve, the dragon scales of the Boosted Gear were twitching against his skin, sensing the impending violence.

[CALM YOUR NERVES, PARTNER,] Ddraig's deep voice rumbled quietly in his skull. [THIS IS MERELY A FORWARD SKIRMISH. SAVE YOUR REAL FURY FOR THE RIDGE.]

"I'm calm," Issei breathed back mentally, his jaw setting hard. "Just making sure the foundation doesn't crack under the first blow."

Through the grime-crusted glass of the skylight beneath them, the interior of the refinery was laid bare.

Dozens of towering glass cylinders filled with bubbling emerald liquid lined the factory floor, illuminated by harsh fluorescent floodlights hung from iron girders. Inside the vats, grotesque reptilian silhouettes floated in chemical stasis—monstrous beasts with jagged scales, elongated jaws, and curved talons, their chests pulsing with dark demonic mana.

In the center of the laboratory stood Dohnaseek, his four black feathered wings flaring behind his trench coat as he screamed at a cowering, hunchbacked stray alchemist.

"Accelerate the cycle!" Dohnaseek roared, slamming his fist onto a steel control terminal with enough force to dent the casing. "Raynare failed to report! The Gremory heiress knows we are operating in this sector! If we don't deploy the beasts tonight, Kokabiel-sama will tear our wings off and feed us to the crows!"

"It's too dangerous, Lord Dohnaseek!" the hunchback alchemist wailed, wringing his clawed hands. "The Cocytus brine hasn't stabilized! If we force the gestation, they will slaughter everything in sight, including our own guards!"

"Then let them slaughter the city!" Dohnaseek snarled, drawing a crackling spear of violet light from his palm. "Begin the purge!"

High on the catwalks outside, the sodium floodlights suddenly flickered twice, then went completely black as two severed electrical cables sparked against the wet iron grating.

"That's the signal," Issei said, his amber eyes igniting with draconic fire.

Beside him, Luffy grinned, his arms pulling back like coiled steel cables.

"Let's crash this party!"
"""

# ==============================================================================
# CHAPTER 20: A Coordinated Night Ambush
# ==============================================================================
ch[20] = """
The strike unfolded with the ruthless precision of a military execution.

High above the refinery roof, the sodium floodlights died in a shower of white sparks as Sanji's black-clad figure blurred across the catwalks. With two blinding, horizontal sweeps of his dress shoes, he struck the snipers in the chest, the bludgeoning force snapping their ribs and sending them crashing silently onto the iron grating before their fingers could twitch against their rifle triggers.

Down in the alleyways, Zoro moved like an executioner in the mist. The white guard of Wado Ichimonji flashed thrice in the dark; three stray devil sentries crumpled into the oily puddles with bruised jaws and shattered breastplates, completely neutralized without drawing a single gasp of breath.

Then the roof gave way.

With a deafening roar that shook the structural girders of the distillation plant, the reinforced glass skylights shattered into ten thousand glittering shards.

Issei and Luffy plummeted through the falling debris like two meteors.

Issei landed in a low, three-point crouch on the concrete floor, his boots cracking the pavement beneath his heels. His left arm was already encased in the blazing crimson vambrace of the Boosted Gear, its golden claws gouging deep grooves into the floor, while the emerald jewel at its center flared with blinding radiance.

Beside him, Luffy landed with his sandals skidding across the wet glass, his straw hat clamped firmly against his crown, grinning like a demon unleashed from the deep sea.

[BOOST!]

The metallic, guttural roar of Ddraig echoed off the corrugated steel walls, vibrating through the teeth of every stray devil in the room.

Dohnaseek spun around, his trench coat billowing as his four black wings flared in sheer panic. His eyes bugged out as he took in the sight of the Red Dragon Emperor standing inside his secret laboratory. "Intruders! What happened to the perimeter guards? Kill them! Slay the dragon vessel before he reaches the tanks!"

A dozen heavily muscled stray devils armed with iron cleavers and jagged bone clubs lunged forward, roaring with feral fury.

"Gum-Gum... GATLING!" Luffy bellowed.

His arms blurred into a storm of black-tipped rubber strikes that tore through the charging horde like heavy artillery fire. Fist after fist smashed into demonic jaws, shattering bone armor, snapping cleavers in half, and blasting the brutes twenty yards backward into the steel support pillars with thunderous crashes.

Simultaneously, Issei surged forward.

His movement was grounded, sharp, and brutally efficient. He channeled his basic Armament Hardening across both forearms, turning his skin into polished obsidian armor. When a seven-foot stray swung a heavy iron girder toward his skull, Issei didn't dodge; he caught the five-hundred-pound beam with his bare right palm, his boots bracing against the concrete, stopping the blow dead in midair.

The stray's eyes widened in horror. "H-How can a human catch iron?!"

"By training harder than you," Issei said coldly.

With a wrench of his hips, Issei twisted the girder from the brute's hands, swinging the metal beam like a bat and smashing it into the stray's chest. The monster flew backward, crashing directly into Tank Seven.

*CRASH!*

The four-inch-thick tempered glass cylinder shattered into pieces. Hundreds of gallons of glowing green Cocytus brine washed across the floor in a steaming wave, dragging the half-formed reptilian embryo into the drainage grates before the creature could draw its first breath.

[BOOST! BOOST!]

Ddraig's voice roared twice in rapid succession. The sudden doubling of Issei's physical power sent a sharp, agonizing jolt of lactic acid tearing through his shoulder muscles. His breath hitched, his heart hammering against his ribs like a war drum, but he forced his teeth together, refusing to let the recoil slow his stride.

Dohnaseek shrieked in desperation, forming four crackling spears of violet holy light between his fingers. "Die, you miserable brat!"

He hurled the javelins in a tight spread directly at Issei's chest.

Issei didn't flinch. His basic Observation Haki mapped the trajectory of the light spears in a fraction of a second. Shifting his weight onto his back foot, he swatted the first spear aside with his armored gauntlet, sidestepped the second, and shattered the third with an open-palm strike coated in dense Armament willpower.

The fourth spear grazed his shoulder, scorching through his uniform jacket and searing a strip of flesh. The pain was white-hot, smelling of burnt skin, but Issei didn't even pause.

Closing the distance in a single explosive stride, Issei drove his crimson gauntlet straight into Dohnaseek's gut.

*BAM!*

The force of the strike lifted the four-winged fallen angel two feet off the floor, his eyes rolling back in his head as all the air was blasted from his lungs. The concrete beneath his boots spiderwebbed outward in a five-foot radius.

Dohnaseek collapsed face-first onto the flooded floor, gasping like a stranded fish, his black wings twitching helplessly in the green chemical puddle.

The laboratory went dead silent, save for the rhythmic dripping of brine from the broken tanks and the hiss of severed electrical wires.

From the shattered loading dock doors, Zoro and Sanji strolled inside, stepping over the unconscious bodies of the remaining alchemists.

"Clean sweep outside," Zoro said, resting his hand on his sword. "The canal is sealed. Your devil friends locked down the drainage grates."

Sanji took a long drag from his cigarette, looking around at the shattered glass and the bubbling vats. "Looks like the kitchen is closed in here too."

Luffy wiped a speck of soot from his cheek, looking down at the groaning fallen angel on the floor. "Hey, Issei! Did we win?"

Issei stood over Dohnaseek, exhaling a long, steady breath. He released the Boosted Gear, wincing slightly as the crimson gauntlet dissolved into green motes of light, leaving his forearm trembling from the muscular strain. The scorched skin on his shoulder throbbed with a dull holy burn, but his core remained solid.

"Part one is finished," Issei said, his voice hard as flint. "The mutagen factory is destroyed. Now, we go to the church on the ridge and pull Asia Argento out of the fire."
"""

# Directly audit and save Chapters 18-20
for i in [18, 19, 20]:
    audit_and_save_chapter(i, ch[i])

print("Chapters 18-20 audited and saved successfully!")
