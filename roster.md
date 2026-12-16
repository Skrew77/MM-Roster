# MM1 roster save format

Reference for the original Might and Magic 1 `roster.dta` layout and the
ScummVM implementation in `engines/mm/mm1/data/`.

Sources:

- Original reverse-engineering notes:
  `F-MM1/Docs/reverse engineering info/roster-file-struct.txt`
- ScummVM serializer: `engines/mm/mm1/data/character.cpp`
  (`Character::synchronize`)
- ScummVM roster I/O: `engines/mm/mm1/data/roster.cpp`
  (`Roster::synchronize`)
- Clarifications confirmed against a DOSBox save.

## File layout

- 18 character records, `0x7F` (127) bytes each.
- Record `i` starts at `i * 0x7F`.
- 18 slot-status bytes follow the records, starting at `18 * 0x7F = 0x8EE`.
- Original file size: `18 * 0x7F + 18 = 0x900` (2304) bytes.

Slot status values:

| Value | Meaning |
| --- | --- |
| 0 | Slot not used |
| 1 | Sorpigal |
| 2 | Portsmith |
| 3 | Algary |
| 4 | Dusk |
| 5 | Erliquin |

## Character record (`0x00`-`0x7E`)

Multi-byte integers are little-endian. Attribute pairs are stored base first,
then current/temporary, unless noted otherwise.

| Offset | Size | Field | Notes |
| --- | --- | --- | --- |
| `0x00` | 16 | Name | Max 15 characters + NUL terminator; original uses uppercase |
| `0x10` | 1 | Sex | 1 male, 2 female |
| `0x11` | 1 | Alignment (base) | 1 good, 2 neutral, 3 evil |
| `0x12` | 1 | Alignment (current) | |
| `0x13` | 1 | Race | 1 human, 2 elf, 3 dwarf, 4 gnome, 5 half-orc |
| `0x14` | 1 | Class | 1 knight, 2 paladin, 3 archer, 4 cleric, 5 sorcerer, 6 robber |
| `0x15` | 1 | Intellect base | |
| `0x16` | 1 | Intellect current | |
| `0x17` | 1 | Might base | |
| `0x18` | 1 | Might current | |
| `0x19` | 1 | Personality base | |
| `0x1A` | 1 | Personality current | |
| `0x1B` | 1 | Endurance base | |
| `0x1C` | 1 | Endurance current | |
| `0x1D` | 1 | Speed base | |
| `0x1E` | 1 | Speed current | |
| `0x1F` | 1 | Accuracy base | |
| `0x20` | 1 | Accuracy current | |
| `0x21` | 1 | Luck base | |
| `0x22` | 1 | Luck current | |
| `0x23` | 1 | Level base | |
| `0x24` | 1 | Level current | |
| `0x25` | 1 | Age (years) | |
| `0x26` | 1 | Age (days) | Not described in the original notes |
| `0x27` | 4 | Experience | `uint32` LE |
| `0x2B` | 2 | SP current | `uint16` LE; current comes before base |
| `0x2D` | 2 | SP base | `uint16` LE |
| `0x2F` | 1 | Spell level base | |
| `0x30` | 1 | Spell level current | |
| `0x31` | 2 | Gems | `uint16` LE |
| `0x33` | 2 | HP current | `uint16` LE |
| `0x35` | 2 | HP healthy maximum | `uint16` LE; see HP note below |
| `0x37` | 2 | HP effective maximum | `uint16` LE; reduced while poisoned |
| `0x39` | 3 | Gold | 24-bit LE |
| `0x3C` | 1 | AC base | |
| `0x3D` | 1 | AC current | |
| `0x3E` | 1 | Food | |
| `0x3F` | 1 | Condition flags | See condition table |
| `0x40` | 6 | Equipped item IDs | One byte per slot |
| `0x46` | 6 | Backpack item IDs | One byte per slot |
| `0x4C` | 6 | Equipped item charges | One byte per slot |
| `0x52` | 6 | Backpack item charges | One byte per slot |
| `0x58` | 2 | Resistance: magic | Base then current |
| `0x5A` | 2 | Resistance: fire | Base then current |
| `0x5C` | 2 | Resistance: cold | Base then current |
| `0x5E` | 2 | Resistance: electricity | Base then current |
| `0x60` | 2 | Resistance: acid | Base then current |
| `0x62` | 2 | Resistance: fear | Base then current |
| `0x64` | 2 | Resistance: poison | Base then current |
| `0x66` | 2 | Resistance: sleep | Base then current; ScummVM calls this `_psychic` |
| `0x68` | 2 | Physical damage | Not a resistance: damage, then (probably) bonus of the equipped hand-to-hand weapon; see [Weapon damage fields](#weapon-damage-fields). ScummVM `_physicalAttr` |
| `0x6A` | 2 | Missile damage | Not a resistance: same layout for the equipped missile weapon. ScummVM `_missileAttr` |
| `0x6C` | 1 | Thievery / trap skill | Single value, no base/current pair; at least 50 for Robbers. ScummVM `_trapCtr` |
| `0x6D` | 1 | Active quest ID | `0` = none; see [quests.md](quests.md). ScummVM `_quest`; not described in the original notes |
| `0x6E` | 1 | Worthiness | ScummVM `_worthiness`; not described in the original notes |
| `0x6F` | 1 | Alignment counter | ScummVM `_alignmentCtr`; not described in the original notes |
| `0x70` | 8 | Quest/general flags 0-7 | ScummVM `_flags[0..7]` |
| `0x78` | 6 | Flags 8-13 | ScummVM `_flags[8..13]`; the original notes call `0x7B` "visit flags" |
| `0x7E` | 1 | Roster slot index | Zero-based, 0-17; set even for empty slots |

## Weapon damage fields

`0x68`-`0x6B` directly follow the resistances but are unrelated to them. They
are not percentages and not base/current pairs. They hold the damage values of
the equipped weapons, in the same `damage/bonus` form as [items.md](items.md):

- `0x68`: hand-to-hand weapon damage, `0x69`: probably its damage bonus
- `0x6A`: missile weapon damage, `0x6B`: probably its damage bonus

In the sample save they match the equipped items of every character: Short
Sword (`6/0`) and Staff (`8/0`) in `0x68`-`0x69`, Sling (`4/0`) and Crossbow
(`6/0`) in `0x6A`-`0x6B`, and `0` without a weapon. The sample has no weapon
with a nonzero bonus, so the meaning of the second byte is not confirmed.

Because the values derive from equipment, the app does not show or edit them.

## HP fields

The original notes list `0x33-0x34` and `0x37-0x38` as "current HP" and leave
`0x35-0x36` blank. The confirmed layout is:

- `0x33-0x34`: current HP
- `0x35-0x36`: healthy maximum HP
- `0x37-0x38`: effective maximum HP, reduced while poisoned

ScummVM maps these to `_hpCurrent`, `_hp`, and `_hpMax` respectively.

## Condition flags

Bit 7 (`0x80`) is a "bad condition" marker. `UNCONSCIOUS` and `DEAD` share
bit 6 (`0x40`); the bad-condition bit distinguishes them.

| Value | Meaning |
| --- | --- |
| `0xFF` | Eradicated |
| `0xC0` | Dead |
| `0xA0` | Stoned |
| `0x40` | Unconscious |
| `0x20` | Paralyzed |
| `0x10` | Poisoned |
| `0x08` | Diseased |
| `0x04` | Silenced |
| `0x02` | Blinded |
| `0x01` | Asleep |
| `0x00` | Good |

Values with 0x80 bit set are fixed constants. Values with 0x80 bit not set are bit flags and can be combined together.
Character can be for example: POISONED | DISEASED | ASLEEP but never: DEAD | POISONED.

## ScummVM differences and known issues

- **`0x7E` is repurposed as `_portrait`.** The original stores the zero-based
  roster slot index there, including for empty slots. ScummVM serializes
  `Character::_portrait` instead (commit `d418c2f`, "Repurpose unused last byte
  of character as portrait"). As a result, `Roster::saveOriginal()` writes a
  portrait value where the original expects a slot index.
- `Character::clear()` does not reset `_portrait`, so an emptied slot can keep
  a stale value in `0x7E`.
- `Character::clear()` also leaves `_worthiness`, `_physicalAttr`,
  `_missileAttr`, the fire/cold/electricity/acid resistances,
  `_flags[8..13]`, and `_level = 1` set. An emptied slot therefore does not
  match the original "all zero except the slot index" layout.
- `Character::rest()` sets `_condition = UNCONSCIOUS | BAD_CONDITION`
  (`0xC0`, which is Dead) when an old character collapses. It should set
  `UNCONSCIOUS` (`0x40`).
- `Roster::save()` appends a `MAPS` chunk after the 18 slot-status bytes.
  ScummVM save files are therefore longer than the original file, and the
  slot-status bytes are not the last 18 bytes in those files.
- The original file is named `roster.dta`. (`roster.dat` belongs to Might
  and Magic 2 and is a different format.) ScummVM reads the default data
  from `roster.dta`, writes original-format dumps to `roster.dta`, and uses
  `<target>-roster.dta` for its own saves.
- ScummVM has an extra unused `Sex` value, `YES_PLEASE = 3`, not present in the
  original notes.
- The original notes call `0x66-0x67` "sleep" and `0x6C` "thievery"; these
  correspond to ScummVM's `_psychic` resistance and `_trapCtr` skill.

## Roster Editing Operations

Two operations change slot layout in the editor:

- **Delete Character** clears the 127-byte record and sets the slot status at
  `0x8EE + slot` to `0`, then restores the slot index at `0x7E`. The record
  layout then matches the game's own empty slots (all zero except `0x7E`).
  The slot is *not* removed; later characters keep their physical slots.
- **Exchange** swaps two complete records, including their slot-status bytes.
  In a plain `0x900`-byte file the slot index at `0x7E` is rewritten to the
  new position. In extended/ScummVM saves `0x7E` is the portrait byte, which
  moves with the record and is left untouched.

The game's A-R letters are not stored in the save. They are assigned to
occupied slots in order, skipping unused slots, so deleting or exchanging
characters changes the letters without changing the underlying slots.

## Game Mechanics & Validation Rules

These rules describe a consistent, **healthy** character. The web app
**Temple of game restoration** (`index.html`) checks the selected character against them and flags
anything that does not match. It never overwrites a value unless you click
**Fix** or **Fix All Issues**. A value you set on purpose, such as a
condition, stays as it is; its hint simply remains visible.

The hints aim for a healthy state: current values equal base values,
full HP and SP, and no stat penalties (see
[Healthy State](#healthy-state-no-penalties)).

Fields the app uses for each rule:

- **Base level** (`0x23`) drives XP, spell level and Max SP.
  Level current (`0x24`) should equal Level base.
- **Spell level base** (`0x2F`) and **spell level current** (`0x30`) are
  both checked against Level base.
- **Max SP:** SP base (`0x2D`). **Current SP:** SP current (`0x2B`).
- **Max HP:** HP effective maximum (`0x37`). This is the cap that applies
  right now; it is reduced while poisoned.
- **Max SP is calculated from base values:** Level base (`0x23`) and the
  base value of the spell attribute (Personality or Intellect).
  Max SP is stored in SP base, so temporary changes to level or attributes
  do not change it.
- **Attribute minimums and typical resistances:** apply to both the base and
  the current byte.
- Slots marked unused (slot status `0`) are not validated.

### Experience Points (XP) Progression Table by Class

A character must have `XP > Threshold`, i.e. at least `Threshold + 1`, to
hold `Target Level >= 2`. Level 1 has no XP requirement.

| Level | Group A: Knight, Robber, Cleric | Group B: Paladin, Archer, Sorcerer |
| --- | ---: | ---: |
| 2 | 1,500 | 2,000 |
| 3 | 3,000 | 4,000 |
| 4 | 6,000 | 8,000 |
| 5 | 12,000 | 16,000 |
| 6 | 24,000 | 32,000 |
| 7 | 48,000 | 64,000 |
| 8 | 96,000 | 128,000 |
| 9 | 192,000 | 256,000 |
| N (`N >= 9`) | `192,000 + (N - 9) * 150,000` | `256,000 + (N - 9) * 200,000` |

Examples: Group A Level 10 = `342,000`, Level 11 = `492,000`;
Group B Level 10 = `456,000`, Level 11 = `656,000`.

The level-2 thresholds are confirmed for all six classes from the game's
"XP required for next level" display: `1,500` for Knight, Robber and Cleric,
and `2,000` for Paladin, Archer and Sorcerer. The higher-level rows and the
level 9+ formula remain from the reverse-engineering notes.

#### XP for level helper

The Experience field in the app has an **XP for level** control. It lets a
player grant enough XP for a higher level and then train up in game, so the
original level-up rules (HP, SP and spell level gains) still apply.

- **Target level:** `2`–`255`. When a character is selected, it defaults to
  `Level base + 1`.
- **Required XP:** `Threshold(class, target level) + 1`, using the table above.
- **Raise XP** sets Experience (`0x27`) to the required XP. It writes only
  the Experience field. Level, HP, SP and spell level are not changed.
- **XP is never lowered.** If the current XP already meets the requirement,
  the button is disabled.
- The button is also disabled when the class is not one of the six known
  classes, or the target level is outside `2`–`255`.

Example: a Level 5 Knight with target level 10 gets `342,001` XP and stays
Level 5 until trained in game.

### Spell Caster Level Formula

| Class | Spell level |
| --- | --- |
| Cleric, Sorcerer | `clamp(floor((Level + 1) / 2), 0, 7)` |
| Paladin, Archer | `clamp(floor((Level - 5) / 2), 0, 4)` |
| Knight, Robber | `0` |

### Maximum Spell Points (Max SP) Formula & Lookup Table (Verified Original MM1)

| Class | Max SP | Spell attribute |
| --- | --- | --- |
| Cleric | `Level * SP_Per_Level` | Personality |
| Sorcerer | `Level * SP_Per_Level` | Intellect |
| Paladin | `max(0, Level - 6) * SP_Per_Level` | Personality |
| Archer | `max(0, Level - 6) * SP_Per_Level` | Intellect |
| Knight, Robber | `0` | — |

`SP_Per_Level = 3 + Attribute_Bonus`, where the bonus is the standard MM1
attribute bonus:

| Attribute | Bonus | SP_Per_Level |
| --- | ---: | ---: |
| 1–4 | -3 | 0 |
| 5–6 | -2 | 1 |
| 7–8 | -1 | 2 |
| 9–12 | 0 | 3 |
| 13–14 | +1 | 4 |
| 15–16 | +2 | 5 |
| 17–18 | +3 | 6 |
| 19–20 | +4 | 7 |
| 21–23 | +5 | 8 |
| 24–26 | +6 | 9 |
| 27–29 | +7 | 10 |
| 30–34 | +8 | 11 |
| 35–39 | +9 | 12 |
| 40+ | +10 | 13 |

Confirmed in the original game at level 1: Personality 12 gives 3 SP,
Personality 17 gives 6 SP, Intellect 12 gives 3 SP and Intellect 17 gives
6 SP. These values also match every caster in the sample save.

The high end was confirmed at level 1 as well: Personality `29 → 10`,
`30 → 11`, `34 → 11`, `35 → 12`, `39 → 12`, `40 → 13`, and the low end
`4 → 0`, `9 → 3`. The whole `SP_Per_Level` table is therefore verified.

The `max(0, Level - 6)` start for Paladin and Archer is confirmed in the
original game. A Personality-15 Paladin showed 0 SP through level 6, then
`5, 10, 15, ...` SP at levels `7, 8, 9, ...`, i.e. `(Level - 6) * SP_Per_Level`
for every level from 7 on, including even levels.

Two related observations from that test:

- **SP is recalculated on rest, not at training.** Training raises the level
  and HP, but max SP only updates after the party sleeps.
- **HP gains are random**, so HP totals are not a reliable level formula.

Paladin/Archer spell level is `1` at level 7, `2` at 9, `3` at 11 and `4` at
13, capped at 4, matching the table above.

### Minimum Class Attribute Requirements

These are the pre-race attribute values used for class eligibility. Race is
chosen after class, so racial stat modifiers do not affect whether a class is
offered; the stored values after creation include them.

| Class | Requirements |
| --- | --- |
| Knight | `Might >= 12` |
| Paladin | `Might >= 12`, `Personality >= 12`, `Endurance >= 12` |
| Archer | `Intellect >= 12`, `Accuracy >= 12` |
| Cleric | `Personality >= 12` |
| Sorcerer | `Intellect >= 12` |
| Robber | None |

### Racial Stat Modifiers

Race is chosen after class. Class eligibility is checked against the
pre-race statistics, so these modifiers do not affect which classes are
offered. The stored attribute values after creation include them.

| Race | Modifiers |
| --- | --- |
| Human | None |
| Elf | `Intellect +1`, `Accuracy +1`, `Might -1`, `Endurance -1` |
| Dwarf | `Endurance +1`, `Luck +1`, `Intellect -1`, `Speed -1` |
| Gnome | `Luck +2`, `Speed -1`, `Accuracy -1` |
| Half-Orc | `Might +1`, `Endurance +1`, `Intellect -1`, `Personality -1`, `Luck -1` |

### Racial Resistances

The manual calls racial resistances "hidden strengths" because the game does
not show them in the character profile. They are nevertheless stored in the
character record at `0x58`-`0x67`. Fresh characters start with these base
and current values:

| Race | Stored resistances |
| --- | --- |
| Human | `Fear 70%`, `Sleep 25%` |
| Elf | `Fear 70%` |
| Dwarf | `Poison 25%` |
| Gnome | `Magic 20%` |
| Half-Orc | `Sleep 50%` |

All other resistance bytes are `0`. These are starting values, not hard
requirements; the app flags stored values below them as hints, and equipment
and spells can change them.

### Thievery Skill

Thievery Skill (`0x6C`) should be at least `50` for a Robber. The app flags
lower values with an amber hint; the fix raises the value to `50`. Other
classes are not checked (they have `1` in the sample save).

### HP, SP and Condition Consistency

An **incapacitating condition** is `Unconscious` (bit `0x40`) or a fixed
state with bit `0x80` set: `Stoned` (`0xA0`), `Dead` (`0xC0`) or
`Eradicated` (`0xFF`). Other flags (`Poisoned`, `Diseased`, `Asleep`, ...)
do not affect these rules and are never changed by the app.

Confirmed against saves: `Unconscious` and `Dead` characters have
`Current HP == 0`; an unconscious character that takes further damage
becomes `Dead` with 0 HP. `Stoned` and `Eradicated` have not been verified
yet, so the app currently treats them like the other fixed states.

One rule applies to every condition: **incapacitated if and only if
`Current HP == 0`**. The condition is the player's choice, so fixes adjust
HP and leave the condition as it is.

These rules flag contradictions (red hints):

- An incapacitated character with `Current HP > 0`, e.g. `Dead` with 20 HP.
  The fix sets HP to `0`. Dead characters with nonzero HP in old saves are
  likely leftovers from editing tests, not valid game states.
- `Current HP == 0` without an incapacitating condition, e.g. `Good` or
  `Poisoned` with 0 HP. The fix restores HP to Max HP. If Max HP is `0`, the
  fix sets `Unconscious` (`| 0x40`) instead, since there is no HP to restore.
- `Unconscious`, `Stoned`, `Dead` or `Eradicated` with 0 HP is valid.

Bounds:

- `Current HP <= Max HP` (HP effective maximum). Like the "HP below max"
  hint, this applies only to characters who are not incapacitated; an
  incapacitated character should have 0 HP.
- `HP effective max <= HP healthy max`. The effective max may be lower
  while poisoned; that is not flagged.
- `Current SP <= Max SP` (SP base).

### Healthy State (No Penalties)

A newly edited character should start healthy. These amber hints flag
stat penalties; each fix restores the healthy value. Conditions such as
`Poisoned` are left to the player.

| Check | Healthy value | Fix |
| --- | --- | --- |
| Level current (`0x24`) | equals Level base | set to Level base |
| Attribute current | at least the base value | set current to base |
| Resistance current | at least the base value | set current to base |
| AC current (`0x3D`) | at least AC base | set to AC base |
| HP current | equals Max HP | restore to Max HP |
| SP current | equals Max SP | restore to Max SP |

Current values *above* base, such as bonuses from equipped items, are not
flagged.

**Fix All Issues** repeats until no issues remain. One fix can reveal
another; for example, raising Max SP then leaves current SP below the new
maximum.
