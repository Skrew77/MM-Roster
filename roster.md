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
| `0x00` | 16 | Name | NUL-padded; original uses uppercase |
| `0x10` | 1 | Sex | 1 male, 2 female |
| `0x11` | 1 | Alignment (initial) | 1 good, 2 neutral, 3 evil |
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
| `0x25` | 1 | Age | |
| `0x26` | 1 | Age day counter | Not described in the original notes |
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
| `0x68` | 2 | Physical damage | Base then current; ScummVM `_physicalAttr` |
| `0x6A` | 2 | Missile damage | Base then current; ScummVM `_missileAttr` |
| `0x6C` | 1 | Thievery / trap skill | ScummVM `_trapCtr` |
| `0x6D` | 1 | Quest counter | ScummVM `_quest`; not described in the original notes |
| `0x6E` | 1 | Worthiness | ScummVM `_worthiness`; not described in the original notes |
| `0x6F` | 1 | Alignment counter | ScummVM `_alignmentCtr`; not described in the original notes |
| `0x70` | 8 | Quest/general flags 0-7 | ScummVM `_flags[0..7]` |
| `0x78` | 6 | Flags 8-13 | ScummVM `_flags[8..13]`; the original notes call `0x7B` "visit flags" |
| `0x7E` | 1 | Roster slot index | Zero-based, 0-17; set even for empty slots |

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

Attribute to `SP_Per_Level`:

| Attribute | SP_Per_Level |
| --- | ---: |
| 0–13 | 3 |
| 14–15 | 4 |
| 16–17 | 5 |
| 18–19 | 6 |
| 20–22 | 7 |
| 23–26 | 8 |
| 27–30 | 9 |
| 31–45 | 10 |
| 46–60 | 11 |
| 61–75 | 12 |
| 76–90 | 13 |
| 91–105 | 14 |
| 106–120 | 15 |
| 121–135 | 16 |
| 136–150 | 17 |
| 151–175 | 18 |
| 176–200 | 19 |
| 201–225 | 20 |
| 226–250 | 21 |
| 251–255 | 22 |

### Minimum Class Attribute Requirements

These are the stored attribute values. Racial stat modifiers are ignored.

| Class | Requirements |
| --- | --- |
| Knight | `Might >= 12` |
| Paladin | `Might >= 12`, `Personality >= 12`, `Endurance >= 12` |
| Archer | `Intellect >= 12`, `Accuracy >= 12` |
| Cleric | `Personality >= 12` |
| Sorcerer | `Intellect >= 12` |
| Robber | None |

### Typical Racial Resistances

Resistance values are percentages, stored at `0x58`-`0x67` (see the
character record table above). These are the values a race usually has.
They are **not requirements**; the app shows them as hints, such as
"Dwarf usually has at least 25% Poison resistance".

| Race | Usually at least |
| --- | --- |
| Human | All `0` |
| Elf | `Sleep 50%`, `Fear 50%` |
| Dwarf | `Poison 25%`, `Magic 25%` |
| Gnome | `Magic 50%` |
| Half-Orc | `Sleep 25%`, `Poison 25%`, `Fear 25%` |

### HP, SP and Condition Consistency

An **incapacitating condition** is `Unconscious` (bit `0x40`) or a fixed
state with bit `0x80` set: `Stoned` (`0xA0`), `Dead` (`0xC0`) or
`Eradicated` (`0xFF`). Other flags (`Poisoned`, `Diseased`, `Asleep`, ...)
do not affect these rules and are never changed by the app.

One rule applies to every condition: **incapacitated if and only if
`Current HP == 0`**. The condition is the player's choice, so fixes adjust
HP and leave the condition as it is.

These rules flag contradictions (red hints):

- An incapacitated character with `Current HP > 0`, e.g. `Dead` with 20 HP.
  The fix sets HP to `0`.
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
