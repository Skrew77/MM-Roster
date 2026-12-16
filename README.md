# Temple of Game Restoration (MM-Roster)

> *"Step forward, traveler, and lay thy `ROSTER.DTA` upon the stone. Even the Gods of Game Restoration occasionally need a little help with hex values."*

A lightweight, client-side savegame and roster editor for **Might and Magic: Book One – The Secret of the Inner Sanctum** (DOS & ScummVM versions). Runs entirely in your web browser with zero dependencies—no installation required and no save files are ever uploaded to a server.

## ✨ Features

- **100% Client-Side & Private:** All binary parsing and editing happen locally in your browser memory using JavaScript `DataView`.
- **Full Roster Support:** Edit all 18 character slots (`ROSTER.DTA` and ScummVM save files).
- **Comprehensive Character Editing:**
  - **Identity & Location:** Name, Sex, Race, Class, Alignment, and current Town/Inn location.
  - **Progression & Resources:** Level, Experience Points (XP), Gold, Gems, and Food.
  - **Vitals & Magic:** Current/Max HP, Current/Max Spell Points (SP), Spell Caster Level, and Status Conditions.
  - **Attributes & Resistances:** Base and temporary stats (Might, Intellect, Personality, Endurance, Speed, Accuracy, Luck) and elemental/status resistances.
- **Delete & Exchange Characters:** Clear a slot and mark it unused (matching the original game's empty-slot layout), or swap two slots to rearrange the party. Both keep physical slot positions stable.
- **Quest View:** See the character's active quest, remove it if you want to, and inspect the quest-related bytes (`0x6D`–`0x7D`) read-only.
- **Equipment & Backpack Editing:** View all six equipped and six backpack slots, give any item from the game's database, equip/unequip items, recharge charged items, and discard items. Cursed items are highlighted, and class/alignment conflicts, duplicate weapons, armor or shields, and two-handed weapon + shield combinations are flagged with one-click Unequip fixes.
- **Non-Destructive Rules Validation:** Highlights rule inconsistencies (such as XP thresholds per class, expected Max SP, Spell Level, class attribute minimums, racial resistances, and HP vs. Condition states) with inline hints and one-click **Fix** buttons—without overwriting your edits unless you choose to.

## 🚀 Usage

1. Open the editor (`index.html` locally in any modern browser, or via [GitHub Pages](https://skrew77.github.io/MM-Roster/)).
2. Drag and drop your save file onto the altar (or click **Offer Your Scroll** to browse your disk).
3. Select a character slot and modify their attributes, resources, or status.
4. Use **Exchange** to swap the selected slot with another one, or **Delete Character** to free a slot.
5. Click **Download Modified Save** and replace your original save file (make sure to keep a backup!).

## 📂 Where to Find Your Save Files

### Original DOS / DOSBox
Look inside your *Might and Magic I* game directory for:
- `ROSTER.DTA`

### ScummVM
ScummVM stores saves separately from the game data directory (look for files like `mm1.000`, `mm1-enh.000`, or `mm1-roster.dta`):
- **Linux:** `~/.local/share/scummvm/saves/` *(or `~/.var/app/org.scummvm.ScummVM/data/scummvm/saves/` for Flatpak / `~/snap/scummvm/current/.local/share/scummvm/saves/` for Snap)*
- **Windows:** `%APPDATA%\ScummVM\Saved games\`
- **macOS:** `~/Library/Application Support/ScummVM/Savegames/`

*(Tip: You can verify your exact save directory in ScummVM under **Global Options → Paths → Save Path**).*

## 🙏 Credits

- **Item database reverse engineering:** [filasfilas](https://github.com/filasfilas) — [`mm-exe-item-list.txt`](https://github.com/filasfilas/F-MM1/blob/main/Docs/reverse%20engineering%20info/mm-exe-item-list.txt), part of [F-MM1](https://github.com/filasfilas/F-MM1), licensed under GPL-3.0.
- The parser and generated item reference live in [`parse_items.py`](parse_items.py), [`items.md`](items.md), and [`CREDITS.md`](CREDITS.md).

## 📄 License

MM-Roster is released under the [GNU General Public License v3.0](LICENSE).

Might and Magic is a trademark of its respective owners. This project is not
affiliated with or endorsed by the trademark holders, and the GPL covers this
repository's code and documentation—not the original game data or assets.

## ⚠️ Disclaimer

Always back up your original `ROSTER.DTA` or ScummVM save file before overwriting it. May the Gods of Game Restoration smile upon your party!
