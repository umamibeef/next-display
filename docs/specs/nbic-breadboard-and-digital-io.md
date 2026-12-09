# NBIC breadboard, its fab drawing, and the DIT Cube Digital I/O mezzanine: extracted facts

These four files describe NeXT's NBIC prototype board (the "NeXTbus development card" in the Dev Kit) and a third-party mezzanine that turned it into a working I/O card. Together they are the only complete, real NBIC board designs we have, so they are the closest reference for how a slave-only NextBus card is wired.

| Key | Document | PDF |
|---|---|---|
| **[BB-SCH]** | *SCHEMATIC, NBIC BREADBOARD*, NeXT document 1308.AA, 2 sheets (PDF has 3 pages; p.3 is a blank watermark page) | [NBIC_Breadboard_Schematic.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNBIC_Breadboard_Schematic.pdf) |
| **[BB-FAB]** | *FAB, NBIC BREAD BOARD*, NeXT document 1310.AA, D-size sheet split over PDF p.1 (right half) and p.2 (left half); p.3 blank | [Fab_NBIC_Bread_Board.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FFab_NBIC_Bread_Board.pdf) |
| **[DIO-SCH]** | *NBIC.SCH*, dated "Wed May 29 20:35:06 1991", 2 pages (p.3 blank). Despite the file name, this is the schematic of the DIT Cube Digital I/O mezzanine (its parts and connectors match [DIO]). | [NBIC_Schematic.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNBIC_Schematic.pdf) |
| **[DIO]** | *The Cube Digital I/O: Assembly and Technical Notes*, Digital Instrumentation Technology, Inc., © 1991 (May 29, 1991), 14 pages | [Cube_Digital_IO.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FCube_Digital_IO.pdf) |

**Citations:** `[KEY p.PDF / printed, section or sheet zone]`. Schematic zones use the drawing's border grid (letters A–D, numbers 1–8) where it has one.

**Method:** schematics were read from page images rendered at 150–300 dpi. [DIO] was read with OCR and its tables checked against the page image. Part values and net names are as printed. Where a scan is unclear we say so. **Our note** marks our own inferences.

---

## [BB-SCH] NBIC breadboard schematic (1308.AA)

### Sheet 1: NBIC U41 and local/global nets `[BB-SCH p.1 / sheet 1 of 2]`
- Originator "DHUTCH". Revision AA, "RN#752". `[BB-SCH p.1]`
- The NBIC is U41. Its pins are drawn in two groups, LOCAL and GLOBAL, with pin numbers matching the NBIC pinout (for example LCLK R3, CPUCLK N5, BUSCLKIN B12, GBUSCLK B9, GBUSCLKO A10, GMCLKSEL J1, GMCLKSELO K1, GDSTB A5, GDSTBO B5, PON R14, GRESET B1, GINT K2, OE P14, NCS N13). `[BB-SCH p.1]`
- Pin R15 is labelled **GSRST** on this sheet. The NBIC Specification pinout names R15 LRESET*. `[BB-SCH p.1, lower centre]` **Our note:** so "GSRST*" in NBIC spec Table 7-1 and Appendix A is the same pin as LRESET*.
- Power pins as printed: GND C5, C7, C10, D3, D13, E3, F13, G3, H3, J3, J13, M3, N6, N11; VCC C4, C9, F3, G13, H13, K3, L3, N9. `[BB-SCH p.1]` (8 VCC, 14 GND, as in the NBIC spec pinout.)
- Every local and global NBIC signal is brought to a test point (TP1–TP274 range). `[BB-SCH p.1]`
- **Slot ID straps:** backplane SID31, SID30, SID29, SID28 each go through a 10 kΩ resistor (R35, R38, R36, R37) to LAD31, LAD30, LAD29, LAD28. `[BB-SCH p.1, left]`
- **Configuration straps:** a dashed box marked "SEE NBIC SPEC FOR USEAGE" holds R122–R126, 10 kΩ each, from VCC to the LAD lines just below LAD28 (LAD27 down to LAD23). `[BB-SCH p.1, left]` **Our note:** these set Configuration register bits 27–23 at PON (NBIC spec §4). The exact resistor-to-bit order is hard to read on the scan.
- **Clock line parts:** GDSTB, GBUSCLK and GMCKSEL nets carry 21.5 Ω resistors (R120, R81, R89) and 162 Ω resistors (R121, R82, R88), with 10 pF-class capacitors C112, C77, C81 to ground. Nets BBAG1, BBAG2, BBAG3 join them to GMCLKSELO, GBUSCLKO and GDSTBO. `[BB-SCH p.1, top right]` Values: 21.5 Ω and 162 Ω, 1% ([DIO p.3]); capacitors are "100 pF Silver Mica" per [DIO p.3], while the schematic text reads like "10PF". **Our note:** only the slot-0 CPU board drives GBUSCLKO/GMCLKSELO (NBIC spec p.54 / 3-11), so on a slot 2–6 card these parts may stay unfitted. We have not confirmed the exact topology.
- BUSCLKIN has a 10 kΩ pull-up (R90). OE has a 10 kΩ pull-up (R110). `[BB-SCH p.1]`

### Sheet 2: NextBus connector J11 and prototype area `[BB-SCH p.2 / sheet 2 of 2]`
- J11 is the 96-pin connector. Row B carries GAD0–GAD31 on B1–B32. Row A, as printed: A1–A4 P12V1 (+12 V); A5 GSP0; A6 GSP1; A7 GSPR2; A8 GACK; A9 GTM0; A10 GINT; A11 GMCKSEL; A12–A15 GARB0–GARB3; A16 GRQST; A17 GSPR1; A18 GTM1; A19 GDRQ; A20 GSPV; A21 GSPR3; A22 GDSTB; A23 GRESET; A24 GSPR4; A25 GSTART; A26 GSPR0; A27 GBUSCLK; A28 GSP2; A29 GSP3; A30 PFAIL; A31 PON; A32 PUP. `[BB-SCH p.2, top left]` (Small text; A7/A17/A21/A24/A26/A30 labels are the hardest to read.)
- Row C: C1–C28 tie to the M12V1 (−12 V) and ground/VCC nets as drawn; C29–C32 are SID28–SID31, each with a 10 kΩ resistor (R74, R50, R43, R44). `[BB-SCH p.2]`
- **Our note:** "GSPR0–4" are the backplane lines the NextBus spec leaves reserved. The NeXTdimension wires them to the NBIC's "spare" pins (see [nextdimension.md](nextdimension.md)).
- The rest of the sheet is the prototype grid: headers J1, J3, J4, J6, J7, J10 (with MTG pins), an "ENTAG" jumper J8, and many socket strips (M2–M139) tied to VCC/GND. `[BB-SCH p.2]`

## [BB-FAB] NBIC breadboard fabrication drawing (1310.AA)
- Title "FAB, NBIC BREAD BOARD", document 1310.AA, D size, scale 1:1, sheet 1 of 1. Originator DHUTCH. Default tolerances .xx ±.010, .xxx ±.005. `[BB-FAB p.1, title block]`
- 4-layer board, .073 ±.006 in thick. Layers top to bottom: 1 component side, 2 ground plane, 3 VCC plane, 4 circuit side. `[BB-FAB p.1]`
- Board outline on the component side view: 10.643 in by 10.160 in from the datum, with datum offsets .197 and .477. `[BB-FAB p.2]`

**Drill table** `[BB-FAB p.1]` **(checked against scan)**

| Hole size (in) | Count | Plated | Tolerance |
|---|---|---|---|
| 0.0200 | 30 | yes | ±.003 |
| 0.0440 | 6845 | yes | ±.003 |
| 0.0400 | 290 | yes | ±.003 |
| 0.0550 | 70 | yes | ±.003 |
| 0.1300 | 8 | yes | ±.005 |
| 0.1100 | 6 | yes | ±.005 |
| 0.1720 | 2 | no | ±.005 |
| 0.1600 | 2 | no | ±.005 |
| 0.0760 | 2 | yes | ±.003 |

**Fabrication notes** `[BB-FAB p.2]`
1. Use film/mag tape PN-1309.AA.
2. All layers 1 oz copper.
3. .0065 in minimum line width (.008 nominal).
4. Manufacture to IPC-ML-910A; acceptability to IPC-600.
5. Minimum dielectric .0035 in (.005 nominal).
6. Photo-imageable mask per IPC-SM-840 Class III (dry film).
7. White silkscreen both sides.
8. Zero breakout on annular ring of all drills.

---

## [DIO] Cube Digital I/O: assembly and technical notes

### Product
- An add-on mezzanine for the NeXTbus breadboard, connected to the NBIC's local signals through wire-wrap SIP strips. It provides 64 bits of parallel I/O (32 in, 32 out), a parallel printer port, demultiplexed address lines, decoded chip selects and read/write strobes, so common microprocessor peripheral chips can sit on the NextBus. `[DIO p.1]`

### Electrical
- I/O and printer ports are TTL compatible: VOH 4.4 V min at −20 µA, 3.98 V at −6 mA; VOL 0.1 V max at −20 µA, 0.26 V at −6 mA; VIH 2.0 V min; VIL 0.8 V max. Outputs drive 15 LSTTL loads. `[DIO p.2]`

### Breadboard parts it requires
**NBIC configuration resistors** ("only some of the resistors are installed") `[DIO p.2]` **(checked against scan)**

| Resistor | Installed | Resistor | Installed |
|---|---|---|---|
| R126 (10K) | X | R43 | |
| R37 (10K) | X | R125 (10K) | X |
| R44 | | R38 (10K) | X |
| R124 (10K) | X | R50 | |
| R74 | | R36 (10K) | X |
| R35 (10K) | X | R123 | |
| R122 | | R110 (10K) | X |
| R90 (10K) | X | | |

- **Our note:** installed: all four SID straps (R35–R38), R124–R126 (three config bits), R90 (BUSCLKIN pull-up) and R110 (OE pull-up). Not installed: R122, R123 and the connector-side SID resistors R43/R44/R50/R74. If R124–R126 map to LAD25–23, this card sets EXSEL, SSDECODE and EXIDREGEN, which fits its use of EXSEL to read an ID PAL (below).
- Also install: C77, C81, C112 (100 pF silver mica); R82, R88, R121 (162 Ω, 1/4 W, 1%); R81, R89, R120 (21.5 Ω, 1/4 W, 1%); an NBIC socket at U41; the 96-pin Euro-card connector at J11. `[DIO p.3]`
- SIP strips on the breadboard: one 32-pin (LAD lines, position B), one 29-pin (PON, GSRST, BUSCLKIN and other NBIC control signals, position A, holes closest to the NBIC), one 17-pin (output, position D), two 3-pin power strips (VCC square hole / GND round hole at E18 and E12). `[DIO p.3–4]`

### Slots and system notes
- The cube has four slots; slot 0 is the CPU. Viewed from the rear the order is **6 2 0 4**. Only slot 6 fits the breadboard's wire-wrap pins. `[DIO p.5–6]`
- "In order for the CubeDigital I/O card to communicate with the NeXT CPU card, both the NeXTbus development card and the CPU card must have an NBIC installed in it. All of the 68040 CPU cards come standard with the NBIC chip installed, but the 68030 CPU cards must have an NBIC chip installed by the user." `[DIO p.6]`
- Board address space is s0000000–sFFFFFFF (256 MB); slot space is Fs000000–FsFFFFFF (16 MB); slot spaces occupy the top 256 MB. NBIC registers and the manufacturer-ID PAL are in slot space; the I/O ports and J5 chip selects are in board space. `[DIO p.6, "NeXTbus address Information"]` (printed as "0xs0000 to oxsffff"; we give the 32-bit form.)

### Connectors
**J1/J2: 34-pin parallel I/O headers** `[DIO p.7, Table 1]`

| Pins | J1 | J2 |
|---|---|---|
| 1–8 | D0–D7 IN | D16–D23 IN |
| 9–16 | D0–D7 OUT | D16–D23 OUT |
| 17–24 | D8–D15 IN | D24–D31 IN |
| 25–32 | D8–D15 OUT | D24–D31 OUT |

**J8: 26-pin Centronics printer header** `[DIO p.8, Table 2]` **(checked against scan)**

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | STROBE- | 14 | GND |
| 2 | AUTO_LF- | 15 | DATA_6- |
| 3 | DATA_0- | 16 | GND |
| 4 | ERROR- | 17 | DATA_7- |
| 5 | DATA_1- | 18 | GND |
| 6 | INIT- | 19 | ACK- |
| 7 | DATA_2- | 20 | GND |
| 8 | SLCT_IN- | 21 | BUSY- |
| 9 | DATA_3- | 22 | GND |
| 10 | GND | 23 | PAPER_OUT- |
| 11 | DATA_4- | 24 | nc |
| 12 | GND | 25 | SELECT- |
| 13 | DATA_5 | 26 | SPARE |

The [DIO-SCH] printer port labels agree: J8-1 STROBE, J8-2 AUTO_LINEFEED, J8-3 DATA0, J8-4 ERR, … J8-25 SELECT, J8-26 SPARE_INPUT. `[DIO-SCH p.1, zone D1–D2]`

**J5: demultiplexed address and strobes** (17 pins) `[DIO p.10, Table 3]`: address lines A6, A5, A4, A3, A2; chip selects CS7–CS0; WR- data strobe; RD- data strobe (pin 15); PAL spare output (16); PAL spare input (17). The spares are reserved for things like wait-state generation.

### NBIC interface logic (the useful part for us)
`[DIO p.9–11, "NBIC Chip Interface Logic", "Theory of Operation"]`
- The NBIC is always local bus master. All transactions are 32 bits. 8-bit chips can be added but only the low byte is usable, so A0/A1 are not demultiplexed.
- A2–A9 are demultiplexed; chip selects decode the top three (A7–A9), so each chip select covers 32 registers. Higher address bits are ignored (the decode repeats through the board space).
- **Local clock:** crystal X1, factory set to 10 MHz. "It can be set as low as 1 MHz without a bus time-out error, and as high as 16 Mhz before the NBIC chip fails to keep up." "NeXT recommends that the minimum clock rate be kept at or above 6 MHz because there is a bug in the NBIC chip's handshaking between the local bus and global bus that may cause a transaction to be lost."
- **State machine:** a 74F175 wired as a Johnson counter plus a 16L8 PAL track the NBIC's local transaction phases. BGACK- releases the counter's reset; it counts LCLK2–LCLK9 (8 states; LCLK1 is missed because BGACK- releases too late).
  - RD- = (LCLK4 + LCLK5 + (LCLK6 · DS-)) · R/W. RD- goes low in LCLK4 and stays until DS- deasserts in the second phase of LCLK6.
  - WR- = DS- · R/W (write cycle).
  - "The STERM- signal is hard to generate because it must be asserted during the 2nd phase of LCLK5 and de-asserted at the 2nd phase of LCLK6." DSACK(0:1) is used instead: DSACK(0:1) = LCLK5 + LCLK6 (asserted at LCLK5, deasserted at LCLK7).
  - A2–A9 are latched from AD(0:31) by a transparent latch that closes when AS- falls.
  - The board and manufacturer ID codes are in another 16L8 PAL, enabled by EXSEL- and RD-, driving AD(0:7); A2–A5 select the byte.
- Port map: the 32-bit ports and the printer port use CS0 (first 32 words of board space). 32-bit ports at s0000000; printer port at s0000004. `[DIO p.10]`
- **Bring-up procedure:** run the bare backplane and supply outside the case with the fan blowing on the CPU board, card in slot 6. Log in as root, run BusProbe, select SLOT 6, and read the NBIC Interrupt register at FFFFFFE8 (slot-space offset) with READ ONCE. When NBIC registers read without error, switch to board space and exercise the ports. `[DIO p.11–12, "Getting Started"]`
- **Our note:** this is a concrete, tested recipe for the local side of a slave-only NBIC design, including the clock limits and the DSACK-instead-of-STERM shortcut. It also shows BusProbe as the first test tool for our card.

## [DIO-SCH] Cube Digital I/O schematic ("NBIC.SCH")
`[DIO-SCH p.1–2]`
- Outputs: eight 74HC574 latches (U1–U8) take LAD(0:31) and drive J1/J2 output pins; three 74HC574 (U9–U11) drive the J8 printer port. `[p.1, zones D2–D4; p.2, top]`
- Address latch U15 74ACT573 (A2–A6 out to J5); address decoder U16 74ALS138 produces CS0–CS7 (J5); MFG ID PAL U13 PAL16L8; control-signals PAL U17 PAL16L8 (SPARE_OUT/SPARE_IN); Johnson counter U14 74F175; inverters U17A–C 74AS04; local bus clock oscillator X1. `[p.2]`
- **J4, NBIC control signals** (29 pins, labels as printed, 300 dpi crop): 1 PON, 2 GSRST, 3 BUSCLKIN, 4 NCS, 5 BACK, 6 DSACK0, 7 STERM, 8 DSACK1, 9 SIZ1, 10 ASIN, 11 AS, 12 RMW (R/W), 13 FB, 14 SIZ0, 15 DS, 16 RMC, 17 BG, 18 BR, 19 BREQ, 20 BERR, 21 GSLAVE, 22 BGACK, 23 HALT, 24 LBG, 25 LBR, 26 GMASTER, 27 CPUCLK, 28 GBCYC, 29 LCLK. `[DIO-SCH p.2, bottom edge]`
  - J4-27 CPUCLK and J4-29 LCLK are drawn joined. J4-17/18/19 (BG, BR, BREQ) are drawn on one bracket. Several inputs (NCS, BACK, DSACK0, STERM, ASIN, GBCYC, LBR, etc.) have 10 kΩ pull-ups (R10–R19 area). `[DIO-SCH p.2]` **Our note:** joining LCLK to CPUCLK and BR to BG matches the NBIC spec's slave-only recipe.
- J3 carries LAD00–LAD31 (32 pins). `[DIO-SCH p.2, left]`
- 0.1 µF decoupling on every IC, power pins J7–J11. `[DIO-SCH p.1, right]`
