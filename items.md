# Might and Magic I — Item List

Extracted from `mm.exe` with `parse_items.py`. The record layout comes from `mm-exe-item-list.txt`.

- Database offset: `0x19B2A`
- Records: 255 × 24 bytes
- End offset: `0x1B312`

## Credits

Item database structure and group offsets: **filasfilas** — [`mm-exe-item-list.txt`](https://github.com/filasfilas/F-MM1/blob/main/Docs/reverse%20engineering%20info/mm-exe-item-list.txt) from the [F-MM1](https://github.com/filasfilas/F-MM1) project, licensed under [GPL-3.0](https://github.com/filasfilas/F-MM1/blob/main/LICENSE).

The parser and this generated reference are distributed under GPL-3.0; see `LICENSE` in the MM-Roster repository.

## Record layout

| Offset | Size | Field |
| --- | ---: | --- |
| `0x00` | 14 | Name, NUL/space padded |
| `0x0E` | 1 | Class and alignment flags |
| `0x0F` | 1 | Bonus #1 type (`0xFF` = cursed) |
| `0x10` | 1 | Bonus #1 value |
| `0x11` | 1 | Bonus #2 type; `0xFF` = no equip bonus #2 |
| `0x12` | 1 | Bonus #2 value, or special-power/charge type when `0x11 == 0xFF` |
| `0x13` | 1 | Maximum charges / effect quantity |
| `0x14` | 2 | Price, big-endian |
| `0x16` | 1 | Base damage (weapons) |
| `0x17` | 1 | Damage bonus (weapons) or AC (armor/shields) |

The class bits are **restriction** bits: a set bit excludes that class. The alignment field uses both bits set to mean *neutral only*.

| Bit | Class |
| ---: | --- |
| 0 | Robber (R) |
| 1 | Sorcerer (S) |
| 2 | Cleric (C) |
| 3 | Archer (A) |
| 4 | Paladin (P) |
| 5 | Knight (K) |

| Bits 7–6 | Alignment |
| --- | --- |
| `00` | Any |
| `01` | Good only |
| `10` | Evil only |
| `11` | Neutral only |

## Groups

| Enum | Group | Offset | Count | Item IDs |
| --- | --- | --- | ---: | ---: |
| `ONE_HANDED` | One-handed weapons | `0x19B2A` | 60 | 1–60 |
| `RANGED` | Ranged weapons | `0x1A0CA` | 25 | 61–85 |
| `TWO_HANDED` | Two-handed weapons | `0x1A322` | 35 | 86–120 |
| `ARMOR` | Armor | `0x1A66A` | 35 | 121–155 |
| `SHIELD` | Shields | `0x1A9B2` | 15 | 156–170 |
| `MISC` | Miscellaneous | `0x1AB1A` | 85 | 171–255 |

## Notes on the columns

- **Group** is an uppercase enum identifying the item category.
- **Classes** lists the classes that may use the item. `none` means the item is restricted to every class (quest/special items).
- **Align** is the required alignment: `Any`, `Good`, `Evil`, or `Neutral`.
- **Equip** is the bonus gained while the item is equipped. Resistance bonuses are percentages and are shown with `%`.
- **Use effect** is the item's use effect. `MGT(t)` means a temporary Might bonus.
- **Max charges** is the maximum number of charges stored in the item (the value to recharge to). `0` means the item has no charges.
- **Dmg / AC** is `maximum base damage / damage bonus` for weapons and `AC n` for armor and shields. The base damage is the die size, so `8/3` means 1d8+3.
- Values are reported exactly as stored in `mm.exe`. A few records are surprising (for example, the base Battle Axe has a damage byte of 0).

## Items

| # | Group | Name | Classes | Align | Equip | Use effect | Max charges | Price | Dmg / AC |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | --- |
| 1 | `ONE_HANDED` | CLUB | KPACSR | Any | — | — | 0 | 1 | 3/0 |
| 2 | `ONE_HANDED` | DAGGER | KPASR | Any | — | — | 0 | 5 | 4/0 |
| 3 | `ONE_HANDED` | HAND AXE | KPAR | Any | — | — | 0 | 10 | 5/0 |
| 4 | `ONE_HANDED` | SPEAR | KPA | Any | — | — | 0 | 15 | 6/0 |
| 5 | `ONE_HANDED` | SHORT SWORD | KPAR | Any | — | — | 0 | 20 | 6/0 |
| 6 | `ONE_HANDED` | MACE | KPACR | Any | — | — | 0 | 40 | 6/0 |
| 7 | `ONE_HANDED` | FLAIL | KPACR | Any | — | — | 0 | 40 | 7/0 |
| 8 | `ONE_HANDED` | SCIMITAR | KPAR | Any | — | — | 0 | 40 | 7/0 |
| 9 | `ONE_HANDED` | BROAD SWORD | KPAR | Any | — | — | 0 | 50 | 7/0 |
| 10 | `ONE_HANDED` | BATTLE AXE | KPAR | Any | — | — | 0 | 60 | 0/0 |
| 11 | `ONE_HANDED` | LONG SWORD | KPAR | Any | — | — | 0 | 60 | 8/0 |
| 12 | `ONE_HANDED` | CLUB +1 | KPACSR | Any | — | — | 0 | 30 | 3/1 |
| 13 | `ONE_HANDED` | CLUB +2 | KPACSR | Any | — | — | 0 | 100 | 3/2 |
| 14 | `ONE_HANDED` | DAGGER +1 | KPASR | Any | — | — | 0 | 50 | 4/1 |
| 15 | `ONE_HANDED` | HAND AXE +1 | KPAR | Evil | LCK +1 | — | 0 | 75 | 5/1 |
| 16 | `ONE_HANDED` | SPEAR +1 | KPA | Good | LCK +1 | — | 0 | 100 | 6/1 |
| 17 | `ONE_HANDED` | SHORT SWORD +1 | KPAR | Any | — | — | 0 | 100 | 6/1 |
| 18 | `ONE_HANDED` | MACE +1 | KPACR | Any | — | — | 0 | 125 | 6/1 |
| 19 | `ONE_HANDED` | FLAIL +1 | KPACR | Any | — | — | 0 | 200 | 7/1 |
| 20 | `ONE_HANDED` | SCIMITAR +1 | KPAR | Good | LCK +2 | — | 0 | 250 | 7/1 |
| 21 | `ONE_HANDED` | BROAD SWORD +1 | KPAR | Evil | LCK +2 | — | 0 | 300 | 7/1 |
| 22 | `ONE_HANDED` | BATTLE AXE +1 | KPAR | Any | — | — | 0 | 300 | 8/1 |
| 23 | `ONE_HANDED` | LONG SWORD +1 | KPAR | Any | — | — | 0 | 300 | 8/1 |
| 24 | `ONE_HANDED` | FLAMING CLUB | KPACSR | Any | Fire +20% | S1/4 Flame Arrow | 30 | 500 | 3/3 |
| 25 | `ONE_HANDED` | CLUB OF NOISE | KPACSR | Any | Cursed | — | 0 | 100 | 3/0 |
| 26 | `ONE_HANDED` | DAGGER +2 | KPASR | Any | — | S1/6 Light | 25 | 200 | 4/2 |
| 27 | `ONE_HANDED` | HAND AXE +2 | KPAR | Good | LCK +2 | — | 0 | 225 | 5/2 |
| 28 | `ONE_HANDED` | SPEAR +2 | KPA | Evil | LCK +2 | — | 0 | 250 | 6/2 |
| 29 | `ONE_HANDED` | SHORT SWORD +2 | KPAR | Any | — | S1/2 Detect Magic | 15 | 300 | 6/2 |
| 30 | `ONE_HANDED` | MACE +2 | KPACR | Any | PER +1 | C1/8 Turn Undead | 10 | 325 | 6/2 |
| 31 | `ONE_HANDED` | FLAIL +2 | KPACR | Any | PER +1 | C1/4 First Aid | 15 | 350 | 7/2 |
| 32 | `ONE_HANDED` | SCIMITAR +2 | KPAR | Evil | MGT +1 | — | 0 | 400 | 7/2 |
| 33 | `ONE_HANDED` | BROAD SWORD +2 | KPAR | Good | MGT +1 | — | 0 | 400 | 7/2 |
| 34 | `ONE_HANDED` | BATTLE AXE +2 | KPAR | Any | Fire +20% | MGT(t) +2 | 10 | 500 | 8/2 |
| 35 | `ONE_HANDED` | LONG SWORD +2 | KPAR | Any | Acid +20% | MGT(t) +2 | 10 | 550 | 8/2 |
| 36 | `ONE_HANDED` | ROYAL DAGGER | KPASR | Neutral | — | — | 0 | 2500 | 4/0 |
| 37 | `ONE_HANDED` | DAGGER OF MIND | S | Any | INT +3 | S4/7 Shield | 20 | 750 | 4/3 |
| 38 | `ONE_HANDED` | DIAMOND DAGGER | S | Any | MGT +4 | — | 0 | 800 | 10/4 |
| 39 | `ONE_HANDED` | ELECTRIC SPEAR | KPA | Any | Elec +40% | S2/1 Electric Arrow | 16 | 1200 | 6/3 |
| 40 | `ONE_HANDED` | HOLY MACE | C | Good | PER +3 | C6/2 Raise Dead | 5 | 2000 | 6/4 |
| 41 | `ONE_HANDED` | UN-HOLY MACE | C | Evil | PER +3 | C6/1 Moon Ray | 5 | 2000 | 6/4 |
| 42 | `ONE_HANDED` | DARK FLAIL | KPAC | Evil | Cursed | C5/2 Dispel Magic | 10 | 600 | 3/0 |
| 43 | `ONE_HANDED` | FLAIL OF FEAR | C | Any | Hold/Fear +40% | S2/8 Scare | 8 | 1600 | 7/3 |
| 44 | `ONE_HANDED` | LUCKY SCIMITAR | KPAR | Any | LCK +5 | — | 0 | 2200 | 7/4 |
| 45 | `ONE_HANDED` | MACE OF UNDEAD | KPAC | Good | Cursed | Age +10 | 5 | 500 | 6/0 |
| 46 | `ONE_HANDED` | COLD AXE | KP | Any | Cold +40% | S4/2 Cold Beam | 10 | 2500 | 8/3 |
| 47 | `ONE_HANDED` | ELECTRIC SWORD | KPA | Any | Elec +40% | S3/4 Lightning | 10 | 2200 | 8/3 |
| 48 | `ONE_HANDED` | FLAMING SWORD | KPA | Any | Fire +50% | S3/1 Fireball | 10 | 2200 | 8/3 |
| 49 | `ONE_HANDED` | SWORD OF MIGHT | K | Any | MGT +6 | MGT(t) +5 | 30 | 8000 | 8/5 |
| 50 | `ONE_HANDED` | SWORD OF SPEED | KPA | Any | SPD +6 | SPD(t) +5 | 20 | 7000 | 8/5 |
| 51 | `ONE_HANDED` | SHARP SWORD | KP | Evil | Magic +21% | S5/3 Finger of Death | 5 | 6500 | 10/4 |
| 52 | `ONE_HANDED` | ACCURATE SWORD | KPA | Good | ACC +6 | ACC(t) +5 | 10 | 6500 | 8/6 |
| 53 | `ONE_HANDED` | SWORD OF MAGIC | KPAR | Any | Magic +30% | S6/4 Prot.Magic | 15 | 10000 | 8/5 |
| 54 | `ONE_HANDED` | IMMORTAL SWORD | KPAR | Good | LCK +5 | C6/3 Rejuvenate | 25 | 7000 | 8/4 |
| 55 | `ONE_HANDED` | AXE PROTECTOR | KPA | Any | Magic +25% | S7/4 Power Shield | 15 | 8000 | 8/5 |
| 56 | `ONE_HANDED` | AXE DESTROYER | KP | Evil | MGT +4 | S6/2 Disintegration | 6 | 8000 | 8/5 |
| 57 | `ONE_HANDED` | X!XX!X'S SWORD | KPAR | Neutral | LCK +15 | LCK(t) +5 | 10 | 6000 | 8/4 |
| 58 | `ONE_HANDED` | ADAMANTINE AXE | KPA | Any | LCK +8 | C5/5 Restore Energy | 5 | 12000 | 8/5 |
| 59 | `ONE_HANDED` | ULTIMATE SWORD | KPAR | Any | MGT +10 | SPD(t) +5 | 20 | 15000 | 20/6 |
| 60 | `ONE_HANDED` | ELEMENT SWORD | KPAR | Any | Magic +25% | C7/3 Prot.Elements | 10 | 12000 | 8/5 |
| 61 | `RANGED` | SLING | KPAR | Any | — | — | 0 | 10 | 4/0 |
| 62 | `RANGED` | CROSSBOW | KPAR | Any | — | — | 0 | 50 | 6/0 |
| 63 | `RANGED` | SHORT BOW | KPA | Any | — | — | 0 | 75 | 8/0 |
| 64 | `RANGED` | LONG BOW | KPA | Any | — | — | 0 | 100 | 10/0 |
| 65 | `RANGED` | GREAT BOW | KPA | Any | — | — | 0 | 250 | 12/0 |
| 66 | `RANGED` | SLING +1 | KPAR | Any | — | — | 0 | 50 | 4/1 |
| 67 | `RANGED` | CROSSBOW +1 | KPAR | Any | — | — | 0 | 250 | 6/1 |
| 68 | `RANGED` | SHORT BOW +1 | KPA | Any | — | — | 0 | 375 | 8/1 |
| 69 | `RANGED` | LONG BOW +1 | KPA | Any | — | — | 0 | 500 | 10/1 |
| 70 | `RANGED` | GREAT BOW +1 | KPA | Any | — | — | 0 | 1250 | 12/1 |
| 71 | `RANGED` | MAGIC SLING | KPAR | Any | Magic +10% | Magic(t) +20 | 10 | 800 | 4/3 |
| 72 | `RANGED` | CROSSBOW +2 | AR | Any | ACC +2 | — | 0 | 1000 | 6/2 |
| 73 | `RANGED` | SHORT BOW +2 | KPA | Evil | Sleep +10% | — | 0 | 1000 | 8/2 |
| 74 | `RANGED` | LONG BOW +2 | KPA | Good | Sleep +10% | — | 0 | 1200 | 10/2 |
| 75 | `RANGED` | GREAT BOW +2 | KPA | Any | Hold/Fear +30% | — | 0 | 2000 | 12/2 |
| 76 | `RANGED` | CROSSBOW LUCK | AR | Any | LCK +3 | C1/2 Bless | 20 | 2000 | 6/3 |
| 77 | `RANGED` | CROSSBOW SPEED | KPAR | Any | SPD +4 | C1/3 Blind | 10 | 2000 | 6/3 |
| 78 | `RANGED` | LIGHTNING BOW | KPA | Good | Elec +20% | S3/1 Fireball | 10 | 3000 | 10/3 |
| 79 | `RANGED` | FLAMING BOW | KPA | Evil | Fire +20% | S3/4 Lightning | 10 | 3000 | 10/3 |
| 80 | `RANGED` | GIANT'S BOW | KPA | Any | — | — | 0 | 2000 | 20/3 |
| 81 | `RANGED` | THE MAGIC BOW | KPA | Good | Magic +20% | S5/5 Teleport | 5 | 6000 | 16/4 |
| 82 | `RANGED` | BOW OF POWER | KPA | Evil | Hold/Fear +40% | Level(t) +4 | 15 | 6000 | 16/4 |
| 83 | `RANGED` | ROBBER'S X-BOW | R | Any | SPD +4 | S2/7 Quickness | 10 | 8000 | 10/5 |
| 84 | `RANGED` | ARCHER'S BOW | A | Any | ACC +5 | S6/2 Disintegration | 10 | 12000 | 20/5 |
| 85 | `RANGED` | OBSIDIAN BOW | KPACSR | Any | Cursed | S5/2 Dispel Magic | 3 | 2000 | 3/0 |
| 86 | `TWO_HANDED` | STAFF | KPACS | Any | — | — | 0 | 30 | 8/0 |
| 87 | `TWO_HANDED` | GLAIVE | KPA | Any | — | — | 0 | 80 | 10/0 |
| 88 | `TWO_HANDED` | BARDICHE | KPA | Any | — | — | 0 | 80 | 10/0 |
| 89 | `TWO_HANDED` | HALBERD | KPA | Any | — | — | 0 | 100 | 12/0 |
| 90 | `TWO_HANDED` | GREAT HAMMER | KPAC | Any | — | — | 0 | 150 | 12/0 |
| 91 | `TWO_HANDED` | GREAT AXE | KPA | Any | — | — | 0 | 150 | 12/0 |
| 92 | `TWO_HANDED` | FLAMBERGE | KPA | Any | — | — | 0 | 250 | 14/0 |
| 93 | `TWO_HANDED` | STAFF +1 | KPACS | Any | INT +1 | — | 0 | 200 | 8/1 |
| 94 | `TWO_HANDED` | GLAIVE +1 | KPA | Evil | SPD +1 | — | 0 | 350 | 10/1 |
| 95 | `TWO_HANDED` | BARDICHE +1 | KPA | Good | SPD +1 | — | 0 | 350 | 10/1 |
| 96 | `TWO_HANDED` | HALBERD +1 | KPA | Any | — | — | 0 | 500 | 12/1 |
| 97 | `TWO_HANDED` | GREAT HAMMER+1 | KPAC | Any | PER +1 | — | 0 | 550 | 12/1 |
| 98 | `TWO_HANDED` | GREAT AXE +1 | KPA | Any | — | — | 0 | 500 | 12/1 |
| 99 | `TWO_HANDED` | FLAMBERGE +1 | KPA | Any | — | — | 0 | 600 | 14/1 |
| 100 | `TWO_HANDED` | STAFF +2 | KPACS | Any | LCK +2 | S1/8 Sleep | 10 | 600 | 8/2 |
| 101 | `TWO_HANDED` | GLAIVE +2 | KPA | Evil | SPD +2 | — | 0 | 900 | 10/2 |
| 102 | `TWO_HANDED` | BARDICHE +2 | KPA | Good | SPD +2 | — | 0 | 900 | 10/2 |
| 103 | `TWO_HANDED` | HALBERD +2 | KPA | Any | SPD +3 | C1/4 First Aid | 20 | 1200 | 12/2 |
| 104 | `TWO_HANDED` | GREAT HAMMER+2 | KPAC | Any | PER +2 | C1/2 Bless | 20 | 1200 | 12/2 |
| 105 | `TWO_HANDED` | GREAT AXE +2 | KPA | Any | MGT +2 | MGT(t) +2 | 10 | 1200 | 12/2 |
| 106 | `TWO_HANDED` | FLAMBERGE +2 | KPA | Any | MGT +2 | MGT(t) +2 | 10 | 2000 | 14/2 |
| 107 | `TWO_HANDED` | STAFF OF LIGHT | KPACS | Any | Sleep +40% | C3/4 Last Light | 20 | 1500 | 8/3 |
| 108 | `TWO_HANDED` | COLD GLAIVE | KPA | Evil | Cold +40% | C3/6 Produce Frost | 20 | 2500 | 10/3 |
| 109 | `TWO_HANDED` | CURING STAFF | CS | Good | Poison +30% | C1/6 Power Cure | 12 | 2500 | 8/3 |
| 110 | `TWO_HANDED` | MINOTAUR'S AXE | KPA | Any | Cursed | — | 0 | 2000 | 3/0 |
| 111 | `TWO_HANDED` | THUNDER HAMMER | C | Any | Elec +40% | C4/6 Summon Lightning | 15 | 3500 | 12/4 |
| 112 | `TWO_HANDED` | GREAT AXE +3 | KPA | Any | MGT +4 | SPD(t) +3 | 10 | 3500 | 12/3 |
| 113 | `TWO_HANDED` | FLAMBERGE +3 | KPA | Any | MGT +4 | SPD(t) +3 | 10 | 5000 | 14/3 |
| 114 | `TWO_HANDED` | SORCERER STAFF | S | Any | INT +4 | S7/3 Meteor Shower | 10 | 8000 | 8/5 |
| 115 | `TWO_HANDED` | STAFF OF MAGIC | KPACS | Any | Magic +25% | S6/4 Prot.Magic | 10 | 5000 | 8/4 |
| 116 | `TWO_HANDED` | DEMON'S GLAIVE | KA | Neutral | Acid +50% | S4/1 Acid Arrow | 40 | 10000 | 10/5 |
| 117 | `TWO_HANDED` | DEVIL'S GLAIVE | KA | Neutral | Cold +50% | S4/2 Cold Beam | 40 | 10000 | 10/5 |
| 118 | `TWO_HANDED` | THE FLAMBERGE | KPA | Any | MGT +10 | S4/3 Feeble Mind | 10 | 15000 | 30/6 |
| 119 | `TWO_HANDED` | HOLY FLAMBERGE | P | Good | Magic +50% | C7/2 Holy Word | 15 | 20000 | 20/6 |
| 120 | `TWO_HANDED` | EVIL FLAMBERGE | P | Evil | Magic +50% | C7/5 Sun Ray | 15 | 20000 | 20/6 |
| 121 | `ARMOR` | PADDED ARMOR | KPACSR | Any | — | — | 0 | 10 | AC 1 |
| 122 | `ARMOR` | LEATHER ARMOR | KPACR | Any | — | — | 0 | 20 | AC 2 |
| 123 | `ARMOR` | SCALE ARMOR | KPACR | Any | — | — | 0 | 50 | AC 3 |
| 124 | `ARMOR` | RING MAIL | KPACR | Any | — | — | 0 | 100 | AC 4 |
| 125 | `ARMOR` | CHAIN MAIL | KPAC | Any | — | — | 0 | 200 | AC 5 |
| 126 | `ARMOR` | SPLINT MAIL | KP | Any | — | — | 0 | 400 | AC 6 |
| 127 | `ARMOR` | PLATE MAIL | KP | Any | — | — | 0 | 1000 | AC 7 |
| 128 | `ARMOR` | PADDED +1 | KPACSR | Any | — | — | 0 | 25 | AC 2 |
| 129 | `ARMOR` | LEATHER +1 | KPACR | Any | — | — | 0 | 60 | AC 3 |
| 130 | `ARMOR` | SCALE +1 | KPACR | Any | — | — | 0 | 120 | AC 4 |
| 131 | `ARMOR` | RING MAIL +1 | KPACR | Any | Fire +5% | — | 0 | 250 | AC 5 |
| 132 | `ARMOR` | CHAIN MAIL +1 | KPAC | Any | Fire +5% | — | 0 | 500 | AC 6 |
| 133 | `ARMOR` | SPLINT MAIL +1 | KP | Any | Fire +10% | — | 0 | 1000 | AC 7 |
| 134 | `ARMOR` | PLATE MAIL +1 | KP | Any | Fire +10% | — | 0 | 2500 | AC 8 |
| 135 | `ARMOR` | LEATHER +2 | KPACR | Any | Elec +10% | — | 0 | 150 | AC 4 |
| 136 | `ARMOR` | SCALE +2 | KPACR | Any | Cold +10% | — | 0 | 300 | AC 5 |
| 137 | `ARMOR` | RING MAIL +2 | KPACR | Any | Fire +15% | — | 0 | 750 | AC 6 |
| 138 | `ARMOR` | CHAIN MAIL +2 | KPAC | Any | Fire +15% | — | 0 | 1500 | AC 7 |
| 139 | `ARMOR` | SPLINT MAIL +2 | KP | Any | Fire +20% | — | 0 | 2500 | AC 8 |
| 140 | `ARMOR` | PLATE MAIL +2 | KP | Any | Fire +20% | — | 0 | 7500 | AC 9 |
| 141 | `ARMOR` | BRACERS AC 4 | ASR | Any | — | — | 0 | 1000 | AC 4 |
| 142 | `ARMOR` | RING MAIL +3 | KPACR | Any | SPD +2 | — | 0 | 2000 | AC 7 |
| 143 | `ARMOR` | CHAIN MAIL +3 | KPAC | Any | LCK +4 | — | 0 | 4500 | AC 8 |
| 144 | `ARMOR` | SPLINT MAIL +3 | KP | Any | MGT +2 | — | 0 | 7500 | AC 9 |
| 145 | `ARMOR` | PLATE MAIL +3 | KP | Any | Fire +50% | — | 0 | 15000 | AC 10 |
| 146 | `ARMOR` | BRACERS AC 6 | ASR | Any | Hold/Fear +20% | S4/7 Shield | 20 | 2500 | AC 6 |
| 147 | `ARMOR` | CHAIN MAIL +3 | KPAC | Any | Cursed | — | 0 | 4500 | AC 0 |
| 148 | `ARMOR` | BRACERS AC 8 | KPACSR | Any | Cursed | — | 0 | 7500 | AC 0 |
| 149 | `ARMOR` | BLUE RING MAIL | KPACR | Any | Elec +60% | S3/4 Lightning | 30 | 10000 | AC 9 |
| 150 | `ARMOR` | RED CHAIN MAIL | KPAC | Any | Fire +60% | S3/1 Fireball | 30 | 15000 | AC 10 |
| 151 | `ARMOR` | X!XX!X'S PLATE | KP | Neutral | LCK +10 | LCK(t) +5 | 10 | 18000 | AC 11 |
| 152 | `ARMOR` | HOLY PLATE | P | Good | Magic +40% | Hold/Fear(t) +50 | 30 | 25000 | AC 12 |
| 153 | `ARMOR` | UN-HOLY PLATE | P | Evil | Magic +40% | Hold/Fear(t) +50 | 30 | 25000 | AC 12 |
| 154 | `ARMOR` | ULTIMATE PLATE | KAS | Any | Magic +40% | S1/3 Energy Blast | 30 | 30000 | AC 13 |
| 155 | `ARMOR` | BRACERS AC 8 | ASR | Any | Hold/Fear +60% | S4/7 Shield | 40 | 7500 | AC 8 |
| 156 | `SHIELD` | SMALL SHIELD | KPCR | Any | — | — | 0 | 10 | AC 1 |
| 157 | `SHIELD` | LARGE SHIELD | KPCR | Any | — | — | 0 | 50 | AC 2 |
| 158 | `SHIELD` | SILVER SHIELD | KPCR | Any | Sleep +20% | — | 0 | 100 | AC 2 |
| 159 | `SHIELD` | SMALL SHIELD+1 | KPCR | Any | — | — | 0 | 100 | AC 2 |
| 160 | `SHIELD` | LARGE SHIELD+1 | KPCR | Any | — | — | 0 | 200 | AC 3 |
| 161 | `SHIELD` | LARGE SHIELD+1 | KPCR | Any | Cursed | — | 0 | 200 | AC 0 |
| 162 | `SHIELD` | SMALL SHIELD+2 | KPCR | Any | — | — | 0 | 400 | AC 3 |
| 163 | `SHIELD` | LARGE SHIELD+2 | KPCR | Any | — | — | 0 | 800 | AC 4 |
| 164 | `SHIELD` | LARGE SHIELD+2 | KPCR | Any | Cursed | — | 0 | 800 | AC 0 |
| 165 | `SHIELD` | FIRE SHIELD | KPCR | Any | Fire +20% | — | 0 | 2500 | AC 5 |
| 166 | `SHIELD` | COLD SHIELD | KPCR | Any | Cold +20% | — | 0 | 2500 | AC 5 |
| 167 | `SHIELD` | ELEC SHIELD | KPCR | Any | Elec +20% | — | 0 | 2500 | AC 5 |
| 168 | `SHIELD` | ACID SHIELD | KPCR | Any | Acid +20% | — | 0 | 2500 | AC 5 |
| 169 | `SHIELD` | MAGIC SHIELD | KPCR | Any | Magic +20% | S4/7 Shield | 20 | 5000 | AC 6 |
| 170 | `SHIELD` | DRAGON SHIELD | KPCR | Any | Magic +10% | S7/4 Power Shield | 20 | 8000 | AC 7 |
| 171 | `MISC` | ROPE & HOOKS | KPACSR | Any | No equip | S2/4 Jump | 30 | 10 | — |
| 172 | `MISC` | TORCH | KPACSR | Any | No equip | C1/5 Light | 1 | 2 | — |
| 173 | `MISC` | LANTERN | KPACSR | Any | No equip | C1/5 Light | 10 | 20 | — |
| 174 | `MISC` | 10 FOOT POLE | KPACSR | Any | No equip | — | 0 | 10 | — |
| 175 | `MISC` | GARLIC | KPACSR | Any | No equip | — | 0 | 5 | — |
| 176 | `MISC` | WOLFSBANE | KPACSR | Any | No equip | — | 0 | 10 | — |
| 177 | `MISC` | BELLADONNA | KPACSR | Any | No equip | — | 0 | 25 | — |
| 178 | `MISC` | MAGIC HERBS | KPACSR | Any | No equip | C1/4 First Aid | 3 | 50 | — |
| 179 | `MISC` | DRIED BEEF | KPACSR | Any | No equip | Food +6 | 3 | 40 | — |
| 180 | `MISC` | ROBBER'S TOOLS | R | Any | Thievery +20 | — | 0 | 150 | — |
| 181 | `MISC` | BAG OF SILVER | KPACSR | Any | No equip | — | 0 | 300 | — |
| 182 | `MISC` | AMBER GEM | KPACSR | Any | No equip | — | 0 | 500 | — |
| 183 | `MISC` | SMELLING SALT | KPACSR | Any | No equip | C1/1 Awaken | 3 | 50 | — |
| 184 | `MISC` | BAG OF SAND | KPACSR | Any | No equip | S1/8 Sleep | 5 | 100 | — |
| 185 | `MISC` | MIGHT POTION | KPACSR | Any | No equip | MGT(t) +5 | 3 | 200 | — |
| 186 | `MISC` | SPEED POTION | KPACSR | Any | No equip | SPD(t) +5 | 3 | 200 | — |
| 187 | `MISC` | SUNDIAL | KPACSR | Any | No equip | S1/7 Location | 50 | 500 | — |
| 188 | `MISC` | CURING POTION | KPACSR | Any | No equip | C2/1 Cure Wounds | 4 | 350 | — |
| 189 | `MISC` | MAGIC POTION | KPACSR | Any | No equip | MP +10 | 2 | 500 | — |
| 190 | `MISC` | DEFENSE RING | KPACSR | Any | AC +1 | S2/3 ID monster | 30 | 500 | — |
| 191 | `MISC` | BAG OF GARBAGE | KPACSR | Any | Cursed | — | 0 | 100 | — |
| 192 | `MISC` | SCROLL OF FIRE | KPACSR | Any | No equip | S3/1 Fireball | 1 | 300 | — |
| 193 | `MISC` | FLYING CARPET | S | Any | AC +2 | S3/2 Fly | 10 | 500 | — |
| 194 | `MISC` | JADE AMULET | none | Neutral | Special | — | 0 | 600 | — |
| 195 | `MISC` | ANTIDOTE BREW | KPACSR | Any | No equip | C4/2 Neut. Pois | 2 | 500 | — |
| 196 | `MISC` | SKILL POTION | KPACSR | Any | No equip | Level(t) +5 | 5 | 600 | — |
| 197 | `MISC` | BOOTS OF SPEED | KPACSR | Any | SPD +5 | SPD(t) +10 | 10 | 800 | — |
| 198 | `MISC` | LUCKY CHARM | KPACSR | Any | LCK +5 | LCK(t) +10 | 20 | 800 | — |
| 199 | `MISC` | WAND OF FIRE | AS | Any | Fire +15% | S3/1 Fireball | 10 | 1000 | — |
| 200 | `MISC` | UNDEAD AMULET | KPACSR | Any | Hold/Fear +50% | C1/8 Turn Undead | 20 | 800 | — |
| 201 | `MISC` | SILENT CHIME | KPACSR | Any | No equip | C2/7 Silence | 20 | 400 | — |
| 202 | `MISC` | BELT OF POWER | KPR | Any | MGT +5 | — | 0 | 600 | — |
| 203 | `MISC` | MODEL BOAT | KPACSR | Any | No equip | C3/8 Walk on Water | 15 | 400 | — |
| 204 | `MISC` | DEFENSE CLOAK | KPACSR | Any | AC +2 | — | 0 | 700 | — |
| 205 | `MISC` | KNOWLEDGE BOOK | PACS | Any | INT +2 | SPL(t) +1 | 4 | 1000 | — |
| 206 | `MISC` | RUBY IDOL | KPACSR | Any | No equip | — | 0 | 3000 | — |
| 207 | `MISC` | SORCERER ROBE | S | Any | INT +5 | S3/3 Invisibility | 20 | 2500 | — |
| 208 | `MISC` | POWER GAUNTLET | KPACR | Any | MGT +5 | — | 0 | 3000 | — |
| 209 | `MISC` | CLERIC'S BEADS | C | Any | PER +5 | C2/1 Cure Wounds | 50 | 3000 | — |
| 210 | `MISC` | HORN OF DEATH | KPACSR | Any | No equip | S5/3 Finger of Death | 10 | 2500 | — |
| 211 | `MISC` | POTION OF LIFE | KPACSR | Any | No equip | C6/2 Raise Dead | 2 | 1500 | — |
| 212 | `MISC` | SHINY PENDANT | KPACSR | Any | Sleep +30% | S2/2 Hypnotize | 10 | 2000 | — |
| 213 | `MISC` | LIGHTNING WAND | ACR | Any | Elec +20% | S3/4 Lightning | 10 | 1500 | — |
| 214 | `MISC` | PRECISION RING | KPACSR | Any | ACC +5 | — | 0 | 3000 | — |
| 215 | `MISC` | RETURN SCROLL | KPACSR | Any | No equip | C6/5 Town Portal | 1 | 2000 | — |
| 216 | `MISC` | TELEPORT HELM | KPACSR | Any | Magic +10% | S5/5 Teleport | 20 | 5000 | — |
| 217 | `MISC` | YOUTH POTION | KPACSR | Any | No equip | C6/3 Rejuvenate | 2 | 4000 | — |
| 218 | `MISC` | BELLS OF TIME | KPACSR | Any | No equip | Age +10 | 50 | 1000 | — |
| 219 | `MISC` | MAGIC OIL | KPACSR | Any | No equip | S6/5 Recharge Item | 1 | 3000 | — |
| 220 | `MISC` | MAGIC VEST | KPACSR | Any | Magic +20% | S4/8 Time Distortion | 10 | 6000 | — |
| 221 | `MISC` | DESTROYER WAND | AS | Any | Magic +10% | S6/2 Disintegration | 10 | 7000 | — |
| 222 | `MISC` | ELEMENT SCARAB | KPACSR | Any | PER +5 | C7/3 Prot.Elements | 20 | 6000 | — |
| 223 | `MISC` | SUN SCROLL | KPACSR | Any | No equip | C7/5 Sun Ray | 1 | 3000 | — |
| 224 | `MISC` | STAR RUBY | KPACSR | Any | LCK +10 | S1/3 Energy Blast | 30 | 6000 | — |
| 225 | `MISC` | STAR SAPPHIRE | KPACSR | Any | Magic +30% | S6/4 Prot.Magic | 10 | 6000 | — |
| 226 | `MISC` | WEALTH CHEST | KPACSR | Any | No equip | Gold +20 | 5 | 6000 | — |
| 227 | `MISC` | GEM SACK | KPACSR | Any | No equip | Gems +10 | 10 | 10000 | — |
| 228 | `MISC` | DIAMOND COLLAR | KPACSR | Any | Age +80 | S7/5 Prismatic Light | 10 | 10000 | — |
| 229 | `MISC` | FIRE OPAL | KPACSR | Any | Age +80 | S7/3 Meteor Shower | 10 | 10000 | — |
| 230 | `MISC` | UNOBTAINIUM | none | Neutral | Special | — | 0 | 50000 | — |
| 231 | `MISC` | VELLUM SCROLL | KPACSR | Any | No equip | — | 0 | 10 | — |
| 232 | `MISC` | RUBY WHISTLE | KPACSR | Any | LCK +2 | C1/1 Awaken | 200 | 500 | — |
| 233 | `MISC` | KINGS PASS | KPACSR | Any | No equip | — | 0 | 0 | — |
| 234 | `MISC` | MERCHANTS PASS | KPACSR | Any | No equip | — | 0 | 0 | — |
| 235 | `MISC` | CRYSTAL KEY | KPACSR | Any | No equip | S7/5 Prismatic Light | 10 | 1000 | — |
| 236 | `MISC` | CORAL KEY | KPACSR | Any | No equip | C3/8 Walk on Water | 10 | 300 | — |
| 237 | `MISC` | BRONZE KEY | KPACSR | Any | No equip | S1/2 Detect Magic | 20 | 500 | — |
| 238 | `MISC` | SILVER KEY | KPACSR | Any | No equip | S1/5 Leather Skin | 30 | 600 | — |
| 239 | `MISC` | GOLD KEY | KPACSR | Any | No equip | S3/3 Invisibility | 15 | 800 | — |
| 240 | `MISC` | DIAMOND KEY | KPACSR | Any | No equip | S5/5 Teleport | 20 | 2000 | — |
| 241 | `MISC` | CACTUS NECTAR | KPACSR | Any | No equip | C3/1 Create Food | 10 | 400 | — |
| 242 | `MISC` | MAP OF DESERT | KPACSR | Any | No equip | S1/7 Location | 20 | 400 | — |
| 243 | `MISC` | LASER BLASTER | KPACSR | Any | ACC +5 | S6/2 Disintegration | 10 | 2000 | — |
| 244 | `MISC` | DRAGONS TOOTH | KPACSR | Any | No equip | C6/3 Rejuvenate | 10 | 1500 | — |
| 245 | `MISC` | WYVERN EYE | KPACSR | Any | No equip | S2/8 Scare | 20 | 1000 | — |
| 246 | `MISC` | MEDUSA HEAD | KPACSR | Any | Cursed | — | 0 | 0 | — |
| 247 | `MISC` | RING OF OKRIM | KPACSR | Any | LCK +10 | S4/8 Time Distortion | 20 | 3000 | — |
| 248 | `MISC` | B QUEEN IDOL | KPACSR | Any | No equip | — | 0 | 0 | — |
| 249 | `MISC` | W QUEEN IDOL | KPACSR | Any | No equip | — | 0 | 0 | — |
| 250 | `MISC` | PIRATES MAP A | KPACSR | Any | No equip | — | 0 | 1000 | — |
| 251 | `MISC` | PIRATES MAP B | KPACSR | Any | No equip | — | 0 | 2000 | — |
| 252 | `MISC` | THUNDRANIUM | KPACSR | Any | No equip | MGT(t) +15 | 250 | 10000 | — |
| 253 | `MISC` | KEY CARD | KPACSR | Any | No equip | — | 0 | 0 | — |
| 254 | `MISC` | EYE OF GOROS | KPACSR | Any | No equip | S7/1 Astral Spell | 20 | 10000 | — |
| 255 | `MISC` | (USELESS ITEM) | KPACSR | Any | No equip | — | 0 | 0 | — |

## Decoding tables

### Bonus #1 type IDs (`0x0F`)

| ID | Meaning |
| --- | --- |
| `0x00` | None |
| `0x01` | No equip |
| `0x10` | Special |
| `0x13` | Special |
| `0x15` | INT |
| `0x17` | MGT |
| `0x19` | PER |
| `0x1D` | SPD |
| `0x1F` | ACC |
| `0x21` | LCK |
| `0x25` | Age |
| `0x3C` | AC |
| `0x58` | Magic |
| `0x5A` | Fire |
| `0x5C` | Cold |
| `0x5E` | Elec |
| `0x60` | Acid |
| `0x62` | Hold/Fear |
| `0x64` | Poison |
| `0x66` | Sleep |
| `0x6C` | Thievery |
| `0xFF` | Cursed |

### Bonus #2 type IDs (`0x11`)

| ID | Meaning |
| --- | --- |
| `0x00` | None |
| `0x18` | MGT(t) |
| `0x1E` | SPD(t) |
| `0x20` | ACC(t) |
| `0x22` | LCK(t) |
| `0x24` | Level(t) |
| `0x25` | Age |
| `0x2B` | MP |
| `0x30` | SPL(t) |
| `0x31` | Gems |
| `0x3A` | Gold |
| `0x3E` | Food |
| `0x59` | Magic(t) |
| `0x63` | Hold/Fear(t) |
| `0xFF` | No equip bonus; `0x12` is a charge type ID |

### Special power / charge type IDs (`0x12` when `0x11 == 0xFF`)

| ID | Power |
| --- | --- |
| `0x00` | C1/1 Awaken |
| `0x01` | C1/2 Bless |
| `0x02` | C1/3 Blind |
| `0x03` | C1/4 First Aid |
| `0x04` | C1/5 Light |
| `0x05` | C1/6 Power Cure |
| `0x07` | C1/8 Turn Undead |
| `0x08` | C2/1 Cure Wounds |
| `0x0E` | C2/7 Silence |
| `0x10` | C3/1 Create Food |
| `0x13` | C3/4 Last Light |
| `0x15` | C3/6 Produce Frost |
| `0x17` | C3/8 Walk on Water |
| `0x19` | C4/2 Neut. Pois |
| `0x1D` | C4/6 Summon Lightning |
| `0x21` | C5/2 Dispel Magic |
| `0x24` | C5/5 Restore Energy |
| `0x25` | C6/1 Moon Ray |
| `0x26` | C6/2 Raise Dead |
| `0x27` | C6/3 Rejuvenate |
| `0x29` | C6/5 Town Portal |
| `0x2B` | C7/2 Holy Word |
| `0x2C` | C7/3 Prot.Elements |
| `0x2E` | C7/5 Sun Ray |
| `0x30` | S1/2 Detect Magic |
| `0x31` | S1/3 Energy Blast |
| `0x32` | S1/4 Flame Arrow |
| `0x33` | S1/5 Leather Skin |
| `0x34` | S1/6 Light |
| `0x35` | S1/7 Location |
| `0x36` | S1/8 Sleep |
| `0x37` | S2/1 Electric Arrow |
| `0x38` | S2/2 Hypnotize |
| `0x39` | S2/3 ID monster |
| `0x3A` | S2/4 Jump |
| `0x3D` | S2/7 Quickness |
| `0x3E` | S2/8 Scare |
| `0x3F` | S3/1 Fireball |
| `0x40` | S3/2 Fly |
| `0x41` | S3/3 Invisibility |
| `0x42` | S3/4 Lightning |
| `0x47` | S4/1 Acid Arrow |
| `0x48` | S4/2 Cold Beam |
| `0x49` | S4/3 Feeble Mind |
| `0x4D` | S4/7 Shield |
| `0x4E` | S4/8 Time Distortion |
| `0x50` | S5/2 Dispel Magic |
| `0x51` | S5/3 Finger of Death |
| `0x53` | S5/5 Teleport |
| `0x55` | S6/2 Disintegration |
| `0x57` | S6/4 Prot.Magic |
| `0x58` | S6/5 Recharge Item |
| `0x59` | S7/1 Astral Spell |
| `0x5B` | S7/3 Meteor Shower |
| `0x5C` | S7/4 Power Shield |
| `0x5D` | S7/5 Prismatic Light |

