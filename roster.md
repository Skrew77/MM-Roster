# MM1 roster save format

Reference for the original Might and Magic 1 `roster.dat` layout and the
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
- The original file is named `roster.dat`. ScummVM reads the default data from
  `roster.dta`, writes original-format dumps to `roster.dta`, and uses
  `<target>-roster.dta` for its own saves.
- ScummVM has an extra unused `Sex` value, `YES_PLEASE = 3`, not present in the
  original notes.
- The original notes call `0x66-0x67` "sleep" and `0x6C` "thievery"; these
  correspond to ScummVM's `_psychic` resistance and `_trapCtr` skill.
