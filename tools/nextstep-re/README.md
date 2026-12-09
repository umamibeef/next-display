# NeXTSTEP reverse-engineering helpers

Small Python 3 scripts used to produce `docs/software/DISPLAY_DRIVERS.md`. They read the NeXTSTEP 3.3 CD images from archive.org; no NeXT binaries are kept in this repo.

- `ufsx.py IMAGE 163840 ls /path` lists a NeXT UFS CD image; `ufsx.py IMAGE 163840 x /path DEST` extracts a tree. 163840 is the byte offset of the UFS partition on the 3.3 CDs.
- `macho.py FILE [cputype]` prints segments, sections and symbols of a NeXT-era Mach-O file. For fat files pass the cputype (6 = m68k, 7 = i386).
- `dis.py FILE cputype|- SYMBOL|0xADDR ...` disassembles functions (Capstone, `pip install capstone`), labelling calls with symbol names, relocation targets and C strings.
