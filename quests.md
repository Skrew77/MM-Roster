# Might and Magic Book One: The Secret of the Inner Sanctum — Quest List

Reference table of tracked quests (IDs `0`–`21` and `255`) and notable unnumbered progress flags stored in `ROSTER.DTA`, structured after the quest tracking layout used in *Where Are We* and the DOS game data.

## Tracked Quests (Active Quest IDs `0`–`21`, `255`)

Each character record in `ROSTER.DTA` tracks a single Active Quest ID at `0x6D`. Only the Lords' quests (and the false king's fake quest) use it:

| ID | Quest giver |
| :--- | :--- |
| `0` | No active quest |
| `1`–`7` | Lord Ironfist (Castle White Wolf) |
| `8`–`14` | Lord Inspectron (Castle Blackridge North) |
| `15`–`21` | Lord Hacker (Castle Blackridge South) |
| `255` (`0xFF`) | False King Alamar's fake quest |

This numbering follows ScummVM. ID `1` is confirmed in the original game: Lord Ironfist's first quest sets `0x6D` to `1`. The other IDs have not been checked individually in the original game yet.

| ID | Name | Additional Info |
| :--- | :--- | :--- |
| 0 | None | No active quest assigned to this character. |
| 1 | Lord Ironfist 1: Find Raven's Wood Stronghold | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Raven's Wood Stronghold (`B-2`, `9,9`)<br>**Notes:** Locate the stronghold and report back. Ironfist counter `0 -> 1`. |
| 2 | Lord Ironfist 2: Find Lord Kilburn | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Exiled Lord Kilburn — Overworld `C-3` (`6,14`)<br>**Notes:** Ironfist counter `1 -> 2`. |
| 3 | Lord Ironfist 3: Secret of Portsmith | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Portsmith (`B-3`, Succubus encounter at `10,4`)<br>**Notes:** Encountering the Succubus (even if retreating) completes the condition. Ironfist counter `2 -> 3`. |
| 4 | Lord Ironfist 4: Pirate's Secret Cove | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Pirate's Secret Cove (`A-2`, `2,4`)<br>**Notes:** Ironfist counter `3 -> 4`. |
| 5 | Lord Ironfist 5: Shipwreck of the Jolly Raven | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** *Jolly Raven* wreck (`C-4`, `8,13`)<br>**Notes:** Ironfist counter `4 -> 5`. |
| 6 | Lord Ironfist 6: Pirate Ghost Ship | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Ghost Ship *Anarchist* (western ocean in `B-4`)<br>**Notes:** Defeat the ghost ship. Ironfist counter `5 -> 6`. |
| 7 | Lord Ironfist 7: Defeat Raven's Wood Stronghold | **Giver:** Lord Ironfist — Castle White Wolf (`B-3`, `9,13`)<br>**Target:** Raven's Wood Stronghold Lvl 2 (`B-2`, `9,9`, stairs at `14,1`)<br>**Notes:** Defeat the stronghold. Ironfist counter `6 -> 7`. |
| 8 | Lord Inspectron 1: Ancient Ruins | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Ancient Ruins in the Quivering Forest (`B-1`, `12,5`)<br>**Notes:** Inspectron counter `0 -> 1`. |
| 9 | Lord Inspectron 2: Blythe's Peak | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Blythe's Peak (`B-3`, `9,6`)<br>**Notes:** Visit the peak and report back. Inspectron counter `1 -> 2`. |
| 10 | Lord Inspectron 3: Desert Trade Goods | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Desert Nomads (`D-1`, `10,13`)<br>**Notes:** Obtain **Cactus Nectar** (keep Character 1's first inventory slot empty when trading) and return it. Inspectron counter `2 -> 3`. |
| 11 | Lord Inspectron 4: Shrine of Okzar | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Shrine of Okzar — Caves beneath Dusk (`E-1`, stairs at `14,0` in Dusk -> shrine at `0,15`)<br>**Notes:** Inspectron counter `3 -> 4`. |
| 12 | Lord Inspectron 5: Fabled Fountain | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Castle Dragadune (`E-1`, `12,12`, fountain at `13,15`)<br>**Notes:** Inspectron counter `4 -> 5`. |
| 13 | Lord Inspectron 6: Riddle of the Ruby | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Warrior's Stronghold (`B-2`, `9,9`)<br>**Notes:** Answer `CRYSTAL` to the Riddle of the Ruby. Inspectron counter `5 -> 6`. |
| 14 | Lord Inspectron 7: Minotaur Stronghold | **Giver:** Lord Inspectron — Castle Blackridge North (`B-1`, `14,10`)<br>**Target:** Enchanted Forest Stronghold (`B-3`, `14,2`)<br>**Notes:** Defeat the stronghold. Inspectron counter `6 -> 7`. |
| 15 | Lord Hacker 1: Bring Garlic | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Sorpigal Blacksmith (`C-2`, Sorpigal)<br>**Notes:** Carry **Garlic** in Character 1's backpack. Hacker counter `0 -> 1`. |
| 16 | Lord Hacker 2: Bring Wolfsbane | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Portsmith Blacksmith (`B-3`, Portsmith)<br>**Notes:** Carry **Wolfsbane** in Character 1's backpack. Hacker counter `1 -> 2`. |
| 17 | Lord Hacker 3: Bring Belladonna | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Dusk Blacksmith (`E-1`, Dusk)<br>**Notes:** Carry **Belladonna** in Character 1's backpack. Hacker counter `2 -> 3`. |
| 18 | Lord Hacker 4: Bring Head of a Medusa | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Medusa's Lair (`B-2`, `8,4` -> head at `15,3`)<br>**Notes:** Carry **Head of a Medusa** in Character 1's backpack. Hacker counter `3 -> 4`. |
| 19 | Lord Hacker 5: Bring Eye of a Wyvern | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Wyvern encounter (`C-3`, `7,7`)<br>**Notes:** Carry **Eye of a Wyvern** in Character 1's backpack. Hacker counter `4 -> 5`. |
| 20 | Lord Hacker 6: Bring Dragon's Tooth | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Red Dragon encounter (`A-2`, `11,3`)<br>**Notes:** Carry **Dragon's Tooth** in Character 1's backpack. Hacker counter `5 -> 6`. |
| 21 | Lord Hacker 7: Bring Ring of Okrim | **Giver:** Lord Hacker — Castle Blackridge South (`B-1`, `14,12`)<br>**Target:** Wizard's Lair (`B-1`, `13,5` -> Lvl 1 `12,12`)<br>**Notes:** Carry **Ring of Okrim** in Character 1's backpack. Hacker counter `6 -> 7`. *(Warning: Asking for another quest when counter = 7 strips party gear and teleports to the Astral Plane.)* |
| 255 | Find the Crypt of Carmenca | **Giver:** False King Alamar — Castle Alamar (`E-3`, `8,13`)<br>**Target:** Does not exist.<br>**Notes:** Speaking to the imposter without exposing him assigns an unsolvable dummy quest; clear it with the Cleric spell **Remove Quest** (or set Active Quest ID to `0`). |

---

## Main Story, Other Quests & Progress Flags (No Quest ID)

These quests and tasks do not use the Active Quest ID (`0x6D`).

- **Main storyline:** tracked in Flags 0 (`0x70`): `0x01` after receiving the Vellum Scroll, `0x02` after visiting Agar. It is a long-term quest and does not appear to block the Lords' quests above. How its later steps are tracked is not known yet.
- **Progress flags and endgame tasks** (from Castle Prisoners down): tracked via character flag bits or inventory checks.
- **Other quests** (Lord Kilburn, Raven's Wood): how they are tracked is not known yet.

| Name | Additional Info |
| :--- | :--- |
| Bring the Vellum Scroll to Agar | **Giver:** Old Man — Sorpigal Dungeon (`1,2`)<br>**Target:** Agar — Erliquin (`4,3`)<br>**Notes:** Sequential main story quest; requires Vellum Scroll. Observed in game: accepting this quest leaves the Active Quest ID (`0x6D`) at `0`. Instead, the first character receives the **Vellum Scroll** and Flags 0 (`0x70`) is set to `0x01` for every party member. After visiting Agar, Flags 0 changes to `0x02`. |
| Bring the Vellum Scroll to Telgoran | **Giver:** Agar — Erliquin (`4,3`)<br>**Target:** Telgoran — Dusk (`8,0`)<br>**Notes:** Sequential main story quest; requires Vellum Scroll. Observed in game: Flags 0 (`0x70`) is `0x02` after visiting Agar. |
| Find the Brothers and the Gold Key | **Giver:** Telgoran — Dusk (`8,0`)<br>**Target:** Zam in Portsmith (`12,2`), Zom in Algary (`13,1`), Ruby Whistle in Overworld `C-1` (`7,7`), Gold Key in Enchanted Forest Stronghold Lvl 2 (`B-3`, `14,2`)<br>**Notes:** Search the white dog statue on Lvl 2 after using the Ruby Whistle to enter. |
| Find King Alamar | **Giver:** King Alamar — Castle Doom (`A-1`, `3,10`)<br>**Target:** Imposter King — Castle Alamar (`E-3`, `8,13`)<br>**Notes:** Use the Gold Key to free King Alamar and obtain the **Eye of Goros**, then expose the imposter in Castle Alamar. |
| Escape the Soul Maze | **Giver:** Triggered upon exposing the imposter in Castle Alamar (`E-3`)<br>**Target:** Soul Maze (sub-level beneath Castle Alamar, `E-3`)<br>**Notes:** Navigate the maze and identify the demon's true name (**Sheltem**). |
| Report Desert Findings to Lord Kilburn | **Giver:** Lord Kilburn — Overworld `C-3` (`6,14`)<br>**Target:** Desert lands (`D-1` / `D-2`) and return to `C-3` (`6,14`)<br>**Notes:** Gives the desert map; report back after exploring the desert. |
| Defeat the Stronghold in Raven's Wood | **Giver:** Lord Archer / Stronghold encounter — Raven's Wood Stronghold Lvl 2 (`B-2`, `9,9`, stairs at `14,1`)<br>**Target:** Raven's Wood Stronghold Lvl 2 (`B-2`)<br>**Notes:** Shared encounter with Lord Ironfist's 7th quest (ID `7`). |
| Castle Prisoners (Judgment Points) | **Location:** Castle White Wolf (`B-3`), Castle Blackridge North (`B-1`), Castle Blackridge South (`B-1`), Castle Doom (`A-1`), Castle Dragadune (`E-1`)<br>**Notes:** Freeing, tormenting, or ignoring prisoners sets hidden alignment/judgment bits evaluated by the Statue of Judgment near Dusk (`E-1`). |
| Directional Clerics & Statues | **Location:** Sorpigal statues (`C-2`), Clerics of the North/South/East/West<br>**Notes:** Sets per-character status bits required for clues and endgame access. |
| Coral Key & Volcano God Riddle | **Location:** Cavern in the Volcanic Isles (`E-4`)<br>**Notes:** Answer the Volcano God's riddle to receive the **Coral Key**. |
| 34 Magic Square & Key Card | **Location:** Cavern in the Hawkseye Hills (`C-4`)<br>**Notes:** Solve the 4x4 magic square (rows/columns/diagonals = `34`) and pull the lever to obtain the **Key Card**. |
| 5 Astral Plane Projectors | **Location:** Astral Plane (`E-4` / Inner Sanctum access)<br>**Notes:** Activating all 5 projectors sets 5 corresponding progress bits required to open the Inner Sanctum door. |
