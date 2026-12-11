# Credits

## Item database reverse-engineering notes

The item database layout and group offsets used by `parse_items.py` and the
generated `items.md` come from **`mm-exe-item-list.txt`** by **filasfilas**:

- Author: [filasfilas](https://github.com/filasfilas)
- Project: [F-MM1](https://github.com/filasfilas/F-MM1)
- Source: [`Docs/reverse engineering info/mm-exe-item-list.txt`](https://github.com/filasfilas/F-MM1/blob/main/Docs/reverse%20engineering%20info/mm-exe-item-list.txt)
- License: [GNU General Public License v3.0](https://github.com/filasfilas/F-MM1/blob/main/LICENSE)

The original notes describe the `mm.exe` item database at offset `0x19B2A`
(255 records × 24 bytes), including the item groups, class/alignment flags,
bonus fields, price, damage, and AC layout.

`parse_items.py` implements that layout and adds decoding tables for the
class restrictions, alignment requirements, bonus types, and special-power
charge IDs. `items.md` is generated from `mm.exe` by that parser.

MM-Roster is distributed under the GNU General Public License v3.0; see
[`LICENSE`](LICENSE). The GPL applies to the code and documentation in this
repository, not to the original Might and Magic game data or trademarks.
