#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Extract the Might and Magic I item database from mm.exe.

The record layout and the group offsets are described in
``mm-exe-item-list.txt`` by filasfilas (F-MM1), licensed under GPL-3.0:
https://github.com/filasfilas/F-MM1/blob/main/Docs/reverse%20engineering%20info/mm-exe-item-list.txt

Each item record is 24 bytes long.  The decoded list is written to
``items.md``.

Usage:
    python3 parse_items.py
    python3 parse_items.py --exe mm.exe --out items.md
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

ITEM_SIZE = 24
BASE_DIR = Path(__file__).resolve().parent

SOURCE_AUTHOR = "filasfilas"
SOURCE_PROJECT = "F-MM1"
SOURCE_PROJECT_URL = "https://github.com/filasfilas/F-MM1"
SOURCE_NOTES_URL = (
    "https://github.com/filasfilas/F-MM1/blob/main/"
    "Docs/reverse%20engineering%20info/mm-exe-item-list.txt"
)
SOURCE_LICENSE_URL = "https://github.com/filasfilas/F-MM1/blob/main/LICENSE"

DEFAULT_EXE = BASE_DIR / "mm.exe"
DEFAULT_NOTES = BASE_DIR / "mm-exe-item-list.txt"
DEFAULT_OUT = BASE_DIR / "items.md"

# Fallback layout, copied from mm-exe-item-list.txt.  The notes file is parsed
# first when it is available, so these values are only used as a safety net.
DEFAULT_GROUPS = (
    (0x19B2A, 60, "One-handed weapons", "weapon", "ONE_HANDED"),
    (0x1A0CA, 25, "Ranged weapons", "weapon", "RANGED"),
    (0x1A322, 35, "Two-handed weapons", "weapon", "TWO_HANDED"),
    (0x1A66A, 35, "Armor", "armor", "ARMOR"),
    (0x1A9B2, 15, "Shields", "armor", "SHIELD"),
    (0x1AB1A, 85, "Miscellaneous", "misc", "MISC"),
)

GROUP_STYLE = {
    "one hand weapon": ("One-handed weapons", "weapon", "ONE_HANDED"),
    "ranged weapon": ("Ranged weapons", "weapon", "RANGED"),
    "two-hand weapon": ("Two-handed weapons", "weapon", "TWO_HANDED"),
    "armor": ("Armor", "armor", "ARMOR"),
    "shields": ("Shields", "armor", "SHIELD"),
    "misc": ("Miscellaneous", "misc", "MISC"),
}

# Class bits are restriction bits: a set bit excludes that class.
# The displayed order is the one used by the original cluebook.
CLASS_ORDER = (
    (5, "K"),  # Knight
    (4, "P"),  # Paladin
    (3, "A"),  # Archer
    (2, "C"),  # Cleric
    (1, "S"),  # Sorcerer
    (0, "R"),  # Robber
)

ALIGNMENTS = {
    0x00: "Any",
    0x40: "Good",
    0x80: "Evil",
    0xC0: "Neutral",
}

# Bonus #1 type IDs (byte 0x0F).  0x00 is "no bonus", 0xFF means cursed.
BONUS1_NAMES = {
    0x00: "None",
    0x01: "No equip",
    0x10: "Special",
    0x13: "Special",
    0x15: "INT",
    0x17: "MGT",
    0x19: "PER",
    0x1D: "SPD",
    0x1F: "ACC",
    0x21: "LCK",
    0x25: "Age",
    0x3C: "AC",
    0x58: "Magic",
    0x5A: "Fire",
    0x5C: "Cold",
    0x5E: "Elec",
    0x60: "Acid",
    0x62: "Hold/Fear",
    0x64: "Poison",
    0x66: "Sleep",
    0x6C: "Thievery",
    0xFF: "Cursed",
}
RESISTANCE_BONUSES = {0x58, 0x5A, 0x5C, 0x5E, 0x60, 0x62, 0x64, 0x66}

# Bonus #2 type IDs (byte 0x11).  0xFF means "no equip bonus #2"; in that
# case byte 0x12 is a special-power/charge type ID instead.
BONUS2_NAMES = {
    0x00: "None",
    0x18: "MGT(t)",
    0x1E: "SPD(t)",
    0x20: "ACC(t)",
    0x22: "LCK(t)",
    0x24: "Level(t)",
    0x25: "Age",
    0x2B: "MP",
    0x30: "SPL(t)",
    0x31: "Gems",
    0x3A: "Gold",
    0x3E: "Food",
    0x59: "Magic(t)",
    0x63: "Hold/Fear(t)",
    0xFF: "Charge",
}

# Special-power / charge type IDs (byte 0x12 when byte 0x11 == 0xFF).
# These map to the spell notation used by the cluebook: C1/1 is cleric spell
# level 1, number 1; S3/1 is sorcerer spell level 3, number 1.
CHARGE_NAMES = {
    0x00: "C1/1 Awaken",
    0x01: "C1/2 Bless",
    0x02: "C1/3 Blind",
    0x03: "C1/4 First Aid",
    0x04: "C1/5 Light",
    0x05: "C1/6 Power Cure",
    0x07: "C1/8 Turn Undead",
    0x08: "C2/1 Cure Wounds",
    0x0E: "C2/7 Silence",
    0x10: "C3/1 Create Food",
    0x13: "C3/4 Last Light",
    0x15: "C3/6 Produce Frost",
    0x17: "C3/8 Walk on Water",
    0x19: "C4/2 Neut. Pois",
    0x1D: "C4/6 Summon Lightning",
    0x21: "C5/2 Dispel Magic",
    0x24: "C5/5 Restore Energy",
    0x25: "C6/1 Moon Ray",
    0x26: "C6/2 Raise Dead",
    0x27: "C6/3 Rejuvenate",
    0x29: "C6/5 Town Portal",
    0x2B: "C7/2 Holy Word",
    0x2C: "C7/3 Prot.Elements",
    0x2E: "C7/5 Sun Ray",
    0x30: "S1/2 Detect Magic",
    0x31: "S1/3 Energy Blast",
    0x32: "S1/4 Flame Arrow",
    0x33: "S1/5 Leather Skin",
    0x34: "S1/6 Light",
    0x35: "S1/7 Location",
    0x36: "S1/8 Sleep",
    0x37: "S2/1 Electric Arrow",
    0x38: "S2/2 Hypnotize",
    0x39: "S2/3 ID monster",
    0x3A: "S2/4 Jump",
    0x3D: "S2/7 Quickness",
    0x3E: "S2/8 Scare",
    0x3F: "S3/1 Fireball",
    0x40: "S3/2 Fly",
    0x41: "S3/3 Invisibility",
    0x42: "S3/4 Lightning",
    0x47: "S4/1 Acid Arrow",
    0x48: "S4/2 Cold Beam",
    0x49: "S4/3 Feeble Mind",
    0x4D: "S4/7 Shield",
    0x4E: "S4/8 Time Distortion",
    0x50: "S5/2 Dispel Magic",
    0x51: "S5/3 Finger of Death",
    0x53: "S5/5 Teleport",
    0x55: "S6/2 Disintegration",
    0x57: "S6/4 Prot.Magic",
    0x58: "S6/5 Recharge Item",
    0x59: "S7/1 Astral Spell",
    0x5B: "S7/3 Meteor Shower",
    0x5C: "S7/4 Power Shield",
    0x5D: "S7/5 Prismatic Light",
}


@dataclass(frozen=True)
class Group:
    offset: int
    count: int
    title: str
    kind: str
    enum: str


@dataclass(frozen=True)
class Item:
    number: int
    group: str
    group_enum: str
    kind: str
    offset: int
    name: str
    flags: int
    bonus1_type: int
    bonus1_value: int
    bonus2_type: int
    bonus2_value: int | None
    charge_type: int | None
    charges: int
    price: int
    damage: int
    damage_bonus: int
    raw: bytes


def load_groups_from_notes(path: Path) -> list[Group] | None:
    """Read the group offsets and item count from mm-exe-item-list.txt."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None

    total_match = re.search(r"There are\s+(\d+)\s+items", text, re.IGNORECASE)
    if not total_match:
        return None
    total_items = int(total_match.group(1))

    found: list[tuple[int, str]] = []
    for line in text.splitlines():
        match = re.match(r"\s*(0x[0-9A-Fa-f]+)\s*-\s*(.+?)\s*$", line)
        if match:
            found.append((int(match.group(1), 16), match.group(2).strip()))
    if not found:
        return None

    found.sort()
    groups: list[Group] = []
    consumed = 0
    for index, (offset, label) in enumerate(found):
        if index + 1 < len(found):
            span = found[index + 1][0] - offset
            if span <= 0 or span % ITEM_SIZE:
                return None
            count = span // ITEM_SIZE
        else:
            count = total_items - consumed
        if count <= 0:
            return None
        title, kind, enum = GROUP_STYLE.get(
            label.lower(), (label.title(), "misc", "MISC")
        )
        groups.append(Group(offset, count, title, kind, enum))
        consumed += count

    if consumed != total_items:
        return None
    return groups


def default_groups() -> list[Group]:
    return [
        Group(offset, count, title, kind, enum)
        for offset, count, title, kind, enum in DEFAULT_GROUPS
    ]


def parse_items(data: bytes, groups: list[Group]) -> list[Item]:
    items: list[Item] = []
    number = 1
    for group in groups:
        end = group.offset + group.count * ITEM_SIZE
        if end > len(data):
            raise ValueError(
                f"{group.title} ends at 0x{end:X}, past the end of the file "
                f"(0x{len(data):X})"
            )
        for index in range(group.count):
            offset = group.offset + index * ITEM_SIZE
            record = data[offset : offset + ITEM_SIZE]
            name = record[:14].split(b"\x00", 1)[0].rstrip(b" ").decode("latin-1")
            bonus2_type = record[0x11]
            is_charge = bonus2_type == 0xFF
            items.append(
                Item(
                    number=number,
                    group=group.title,
                    group_enum=group.enum,
                    kind=group.kind,
                    offset=offset,
                    name=name,
                    flags=record[0x0E],
                    bonus1_type=record[0x0F],
                    bonus1_value=record[0x10],
                    bonus2_type=bonus2_type,
                    bonus2_value=record[0x12] if not is_charge else None,
                    charge_type=record[0x12] if is_charge else None,
                    charges=record[0x13],
                    price=(record[0x14] << 8) | record[0x15],
                    damage=record[0x16],
                    damage_bonus=record[0x17],
                    raw=record,
                )
            )
            number += 1
    return items


def decode_classes(flags: int) -> str:
    available = "".join(code for bit, code in CLASS_ORDER if not flags & (1 << bit))
    return available or "none"


def decode_alignment(flags: int) -> str:
    return ALIGNMENTS[flags & 0xC0]


def decode_equip(item: Item) -> str:
    bonus_type = item.bonus1_type
    if bonus_type == 0xFF:
        return "Cursed"
    if bonus_type == 0x00:
        return "—"

    name = BONUS1_NAMES.get(bonus_type, f"0x{bonus_type:02X}")
    if bonus_type in (0x01, 0x10, 0x13):
        return name
    suffix = "%" if bonus_type in RESISTANCE_BONUSES else ""
    return f"{name} +{item.bonus1_value}{suffix}"


def decode_use_effect(item: Item) -> str:
    if item.bonus2_type == 0xFF:
        if item.charges == 0 and item.charge_type == 0:
            return "—"
        charge_type = item.charge_type if item.charge_type is not None else 0
        return CHARGE_NAMES.get(charge_type, f"charge 0x{charge_type:02X}")

    if item.bonus2_type == 0x00:
        return "—"

    name = BONUS2_NAMES.get(item.bonus2_type, f"0x{item.bonus2_type:02X}")
    return f"{name} +{item.bonus2_value or 0}"


def decode_damage(item: Item) -> str:
    if item.kind == "weapon":
        return f"{item.damage}/{item.damage_bonus}"
    if item.kind == "armor":
        return f"AC {item.damage_bonus}"
    return "—"


def render_markdown(items: list[Item], groups: list[Group], exe: Path, notes: Path) -> str:
    lines: list[str] = []
    add = lines.append

    add("# Might and Magic I — Item List")
    add("")
    add(
        f"Extracted from `{exe.name}` with `parse_items.py`. The record layout "
        f"comes from `{notes.name}`."
    )
    add("")
    add(f"- Database offset: `0x19B2A`")
    add(f"- Records: {len(items)} × {ITEM_SIZE} bytes")
    add(f"- End offset: `0x{groups[-1].offset + groups[-1].count * ITEM_SIZE:X}`")
    add("")

    add("## Credits")
    add("")
    add(
        f"Item database structure and group offsets: **{SOURCE_AUTHOR}** — "
        f"[`mm-exe-item-list.txt`]({SOURCE_NOTES_URL}) from the "
        f"[{SOURCE_PROJECT}]({SOURCE_PROJECT_URL}) project, licensed under "
        f"[GPL-3.0]({SOURCE_LICENSE_URL})."
    )
    add("")
    add(
        "The parser and this generated reference are distributed under "
        "GPL-3.0; see `LICENSE` in the MM-Roster repository."
    )
    add("")

    add("## Record layout")
    add("")
    add("| Offset | Size | Field |")
    add("| --- | ---: | --- |")
    add("| `0x00` | 14 | Name, NUL/space padded |")
    add("| `0x0E` | 1 | Class and alignment flags |")
    add("| `0x0F` | 1 | Bonus #1 type (`0xFF` = cursed) |")
    add("| `0x10` | 1 | Bonus #1 value |")
    add("| `0x11` | 1 | Bonus #2 type; `0xFF` = no equip bonus #2 |")
    add("| `0x12` | 1 | Bonus #2 value, or special-power/charge type when `0x11 == 0xFF` |")
    add("| `0x13` | 1 | Maximum charges / effect quantity |")
    add("| `0x14` | 2 | Price, big-endian |")
    add("| `0x16` | 1 | Base damage (weapons) |")
    add("| `0x17` | 1 | Damage bonus (weapons) or AC (armor/shields) |")
    add("")

    add("The class bits are **restriction** bits: a set bit excludes that class. "
        "The alignment field uses both bits set to mean *neutral only*.")
    add("")
    add("| Bit | Class |")
    add("| ---: | --- |")
    for bit, code in reversed(CLASS_ORDER):
        class_name = {
            "K": "Knight",
            "P": "Paladin",
            "A": "Archer",
            "C": "Cleric",
            "S": "Sorcerer",
            "R": "Robber",
        }[code]
        add(f"| {bit} | {class_name} ({code}) |")
    add("")
    add("| Bits 7–6 | Alignment |")
    add("| --- | --- |")
    add("| `00` | Any |")
    add("| `01` | Good only |")
    add("| `10` | Evil only |")
    add("| `11` | Neutral only |")
    add("")

    add("## Groups")
    add("")
    add("| Enum | Group | Offset | Count | Item IDs |")
    add("| --- | --- | --- | ---: | ---: |")
    first = 1
    for group in groups:
        last = first + group.count - 1
        add(
            f"| `{group.enum}` | {group.title} | `0x{group.offset:X}` "
            f"| {group.count} | {first}–{last} |"
        )
        first = last + 1
    add("")

    add("## Notes on the columns")
    add("")
    add("- **Group** is an uppercase enum identifying the item category.")
    add("- **Classes** lists the classes that may use the item. `none` means the "
        "item is restricted to every class (quest/special items).")
    add("- **Align** is the required alignment: `Any`, `Good`, `Evil`, or `Neutral`.")
    add("- **Equip** is the bonus gained while the item is equipped. Resistance "
        "bonuses are percentages and are shown with `%`.")
    add("- **Use effect** is the item's use effect. `MGT(t)` means a temporary "
        "Might bonus.")
    add("- **Max charges** is the maximum number of charges stored in the item "
        "(the value to recharge to). `0` means the item has no charges.")
    add("- **Dmg / AC** is `maximum base damage / damage bonus` for weapons and "
        "`AC n` for armor and shields. The base damage is the die size, so "
        "`8/3` means 1d8+3.")
    add("- Values are reported exactly as stored in `mm.exe`. A few records are "
        "surprising (for example, the base Battle Axe has a damage byte of 0).")
    add("")

    add("## Items")
    add("")
    add("| # | Group | Name | Classes | Align | Equip | Use effect | Max charges | Price | Dmg / AC |")
    add("| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | --- |")
    for item in items:
        name = item.name.replace("|", "\\|")
        add(
            f"| {item.number} | `{item.group_enum}` | {name} "
            f"| {decode_classes(item.flags)} | {decode_alignment(item.flags)} "
            f"| {decode_equip(item)} | {decode_use_effect(item)} "
            f"| {item.charges} | {item.price} | {decode_damage(item)} |"
        )
    add("")

    add("## Decoding tables")
    add("")
    add("### Bonus #1 type IDs (`0x0F`)")
    add("")
    add("| ID | Meaning |")
    add("| --- | --- |")
    for type_id in sorted(BONUS1_NAMES):
        add(f"| `0x{type_id:02X}` | {BONUS1_NAMES[type_id]} |")
    add("")

    add("### Bonus #2 type IDs (`0x11`)")
    add("")
    add("| ID | Meaning |")
    add("| --- | --- |")
    for type_id in sorted(BONUS2_NAMES):
        meaning = BONUS2_NAMES[type_id]
        if type_id == 0xFF:
            meaning = "No equip bonus; `0x12` is a charge type ID"
        add(f"| `0x{type_id:02X}` | {meaning} |")
    add("")

    add("### Special power / charge type IDs (`0x12` when `0x11 == 0xFF`)")
    add("")
    add("| ID | Power |")
    add("| --- | --- |")
    for type_id in sorted(CHARGE_NAMES):
        add(f"| `0x{type_id:02X}` | {CHARGE_NAMES[type_id]} |")
    add("")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, default=DEFAULT_EXE, help="path to mm.exe")
    parser.add_argument(
        "--notes",
        type=Path,
        default=DEFAULT_NOTES,
        help="path to mm-exe-item-list.txt",
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output Markdown file")
    args = parser.parse_args()

    data = args.exe.read_bytes()
    groups = load_groups_from_notes(args.notes) or default_groups()
    items = parse_items(data, groups)
    markdown = render_markdown(items, groups, args.exe, args.notes)
    args.out.write_text(markdown, encoding="utf-8")
    print(f"Parsed {len(items)} items from {args.exe}")
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
