# NeXTdimension: extracted facts (datasheet, schematics, FAQ)

The NeXTdimension (ND) is NeXT's own 32-bit colour NextBus board, and the card we plan to be compatible with. These sources describe what it is and how NeXT wired an NBIC to a real graphics design.

| Key | Document | Link |
|---|---|---|
| **[ND-DS]** | *NeXTdimension* datasheet, NeXT Computer, Inc., © 1992, part 1M4874 1/92, 4 pages | [nextdimension.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2Fnextdimension.pdf) |
| **[ND-SCH]** | *SCHEMATIC, PCB, NeXTDIMENSION*, NeXT document 1507.AD, 13 sheets, one JPEG per sheet (ND-01 … ND-13). Marked "REFERENCE ONLY". | [ND-01.jpg](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FSchematics%2FNeXTdimension%2FND-01.jpg) (change the number for other sheets) |
| **[ND-FAQ]** | *The NeXTdimension Compendium*, Steven C. Weintz, compiled June–August 1993 (Usenet posts and NeXTanswers) | [nd-faq.txt](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FFAQ%2FHardware%2FNeXT_Dimension%2Fnd-faq.txt) |

**Citations:** `[ND-DS p.N]`, `[ND-SCH sheet N, zone]` (zones from the drawing border, letters A–D and numbers 1–8), `[ND-FAQ line N, §section]` (line numbers in the text file).

**Method:** the datasheet was read from its text layer. Schematic sheets were read from the JPEGs downscaled to 1800 px; small labels may be misread, and many sheets carry handwritten notes, which we ignore. FAQ entries are Usenet posts unless they quote NeXTanswers, so treat them as secondary. **Our note** marks our own inferences.

---

## [ND-DS] Datasheet

### Summary
- 32-bit colour (16.7 million colours) with an 8-bit transparency (alpha) channel, video in and out, and colour Display PostScript. `[ND-DS p.2]`
- A 64-bit Intel i860 RISC processor at 33 MHz is a dedicated graphics accelerator; NeXT claims drawing is "eight to twelve times" faster. `[ND-DS p.2]`
- Requires a NeXTcube with a NeXTbus slot, at least 16 MB RAM, a 400 MB disk and NeXTstep 2.1 or later. Use either a MegaPixel Color Display with a Sound Box, or a colour display plus a MegaPixel Monochrome Display at the same time. `[ND-DS p.2]`
- Dual-display mode: windows can be dragged between the mono display (on the CPU board) and the colour display (on the ND); colour windows show in black and white on the mono screen. `[ND-DS p.3, "Configuration"]`
- NTSC or PAL video, one or the other per board. Video out records what fits in a 640 x 480 window. `[ND-DS p.3]`
- Display memory is the ND's own VRAM. DRAM can be expanded to 32 MB with 72-pin SIMMs. `[ND-DS p.3, "Display Memory"]`

### Technical specifications
`[ND-DS p.4, "Technical Specifications"]`

| Item | Value |
|---|---|
| Graphics processor | Intel i860, 33 MHz |
| Main memory | 16 MB to 32 MB, 72-pin DRAM SIMMs |
| Display memory | 4 MB VRAM |
| Pixel format | 32 bits per pixel, including 8-bit alpha |
| Display resolution | 1120 x 832 |
| Display output | 13W3 triple-coaxial |
| Video standard | NTSC in and out (PAL option); video out genlocked to video in |
| Video inputs | one S-Video (4-pin DIN), two composite (RCA), software-selectable |
| Video outputs | one S-Video (4-pin DIN), one composite (RCA), one RGB (9-pin D-shell, EGA pinout) |
| Power | 25 W |
| Environment | 0–40 °C, 10–90% RH, 0–15,000 ft |

- Ordering: NTSC board with 16 MB (four 4 MB SIMMs) N7014-2833; PAL board with 16 MB N7027; 8 MB expansion kit (two 4 MB SIMMs) N7011. `[ND-DS p.4]`
- **Our note:** the ND's 25 W matches the NextBus per-board budget exactly (NBIC spec Table 7-3: 24.8 W). Our card must fit the same budget.

---

## [ND-SCH] Schematic sheet index (1507.AD)

### Sheet 1: title `[ND-SCH sheet 1]`
- Rev AA, "950", 01-17-91, originator and approval "JLU". Size D. "REFERENCE ONLY".
- Notes: resistance in ohms, 1/8 W, ±1%; capacitance in µF; inductance in µH.
- Sheet index as printed:

| Sheet | Content |
|---|---|
| 1 | Title sheet |
| 2 | NBIC, burn-in & Euro connector |
| 3 | Memory controller, CPU clock generation, LBUS PAL |
| 4 | i860, datapath |
| 5 | VRAM |
| 6 | VRAM |
| 7 | DRAM |
| 8 | BT463 RAMDAC, sync gen |
| 9 | Compression coprocessor connector |
| 10 | Video decode, video clock gen |
| 11 | Video encode |
| 12 | Test points, autorouter control signals (PCB design) |
| 13 | Filter capacitors and test circuit |

### Sheet 2: NBIC, burn-in and NextBus connector `[ND-SCH sheet 2]`
- The NBIC is U92, with GLOBAL and LOCAL pin groups labelled with the NBIC pinout's pin numbers. `[zone C–A 4–3]`
- **Local side:** LCLK (R3) and CPUCLK (N5) both connect to net **CLK20B**. `[zone D3]` **Our note:** CLK20B is a divided-down 40 MHz clock (sheet 3), so the ND appears to run the NBIC local bus at 20 MHz, above the 16.66 MHz in the NBIC spec. We have not verified the crystal frequency.
- Local NBIC signals map to board nets: AS→_LBUS_AS, DS→_LBUS_DS, R/W→LBUS_RW, SIZ1/SIZ0→LBUS_SIZ(1:0), BR/BG/BGACK→_NBIC_BR/_NBIC_BG/_NBIC_BGA, BREQ/BACK→_NBIC_CBREQ/_NBIC_CBACK, STERM→_LBUS_STERM, BERR/HALT→_NBIC_BERR/_NBIC_HALT, GBCYC→_LBUS_GBCYC, GSLAVE/SINT→_NBIC_INT, NCS→_LBUS_NBCS, LRESET→_LBUS_RESET, LAD31–0→LBUS(31:0). `[zone D–A 3–1]`
- A 16-pin 680 Ω resistor pack RP1 pulls up local control nets (including _I860_ADS, NBIC_PUP4/5, _LBUS_RESET). `[zone D2]`
- **Slot ID:** SID(28)–SID(31) from the connector feed LBUS(31:23) through a 74AC245 transceiver U57, instead of strap resistors; SID lines also have 10 kΩ resistors R79, R76, R80, R81. `[zone B–A 2; A7]`
- **NBIC "spare" pins:** pins A6, A3, N2, B6, B8 are labelled SPARE4…SPARE0 and connect to backplane nets GSPR4…GSPR0. `[zone C4]` **Our note:** the NBIC pinout calls these pins "spare"; on the ND they reach the reserved backplane lines.
- **Clock lines:** the same 21.5 Ω / 162 Ω pairs as the NBIC breadboard (R90 21.5, R91 162, R84 21.5, R83 162, R102 21.5, R103 162) on GDSTB/GBUSCLK/GMCLKSEL with nets BBAG2, BBAG3. `[zone D5–D4]`
- **PON** reaches the NBIC through R95 (1 kΩ) with C163 (0.1 µF, 50 V) to ground. GINT goes through a 1 kΩ resistor; GRESET (GRESETN) through R68 (10 Ω). `[zone A4–A5; C7]` **Our note:** this RC on PON looks like NeXT's own fix for the noisy-PON erratum.
- **Connector J3:** rows A/B/C 1–32; +12 V (P12V) on A1–A4; SID28–SID31 on C29–C32; PON on A31. `[zone B–A 7–6]`
- **Burn-in fingers:** J1T/J1B and J2T/J2B carry i860 JTAG (TDI, TDO, TMS, TCK), _I860_RESET, I860_BSCAN/SHIFT, CLKENABLE and _LBUS_RESET for factory test. `[zone D–C 8–7]`

### Sheet 3: memory controller and clocks `[ND-SCH sheet 3]`
- U88 "MEMCTL" is a large custom memory controller. It connects to the i860 bus (I860_ADDR(31:3), BE(7:0), ADS, NENE, W/R, HLDA, NA, READY, KEN, INT, RST, HOLD), the NBIC local bus (AS, DS, RW, SIZ, CBREQ, STERM, BERR, HALT, INT, BR, BGA, BG, CBACK, GBCYC, AD(31:0)), DRAM (ADDR(9:0), D_RAS(3:0), D_CAS(15:0), D_WE), VRAM (V_RAS, V_CAS(7:0), DTOE, WE_PIX, WE_TAG, DSF, SC), the datapath (DP_VRAM, DP_24BIT, DP_BSIDE, DP_DITHER, DP_LSB(1:0), DMA_*), video sync (VID_VSYNC, VID_HSYNC, VID_DVAL, MASK(1:0), EXT_VSYNC) and the RAMDAC (BT_LDCLK, BT_CBLANK, BT_CSYNC). It has JTAG. `[zone D–A 5–4]`
- **Clocks:** crystal Y3 → 74F00 gates → CLK40. 74F109 flip-flops U96/U97 divide to CLK20A–D and CLK10A/B. Each clock is buffered by an AM29827 (U98) and a 22 Ω series resistor (RP2). `[zone D–B 8–6]`
- 74ACT157 muxes U28/U29 make the VTAG_CAS(7:0) signals; AM29827 U32 buffers AVRAM_CAS; 74F08 gates make VRAM_RAS and DRAM_RAS(3:0). `[zone D–A 2–1]`

### Sheet 4: i860 and datapath `[ND-SCH sheet 4]`
- U94 is the i860: D(63:0) split as HIWORD(31:0)/LOWORD(31:0), A(31:3), BE(7:0), clocked from CLK40B. `[zone D–C 7]`
- 74AC245 transceivers U81–U84 bridge i860 HIWORD/LOWORD to the 32-bit LBUS(31:0). `[zone D–B 6–4]`
- U56 (PN-1942.AA, an EP910 "LBUS_CTRL" PLD) decodes local selects: DP_CS, NBIC_CS (_LBUS_NBCS), ROM_CS/OE/WE, BT_CS (RAMDAC), JPEG start/STERM, HBUS select. `[zone C–B 7]`
- U79 is an 8-bit EEPROM (A16:0) on LBUS(31:24), with VPP_12V. `[zone A7–6]`
- U52 "DATAPATH" connects DATA(31:0), MBUS(63:0) (memory), VBUS(23:0) (video), MASK, DMA controls, IIC (SDA/SCL), VBUS_MODE(1:0), NTSC and JPEG_STALLEN. `[zone D–C 3–2]`

### Sheets 5–6: VRAM `[ND-SCH sheets 5, 6]`
- 32 VRAM chips in two banks (sheet 5: U62–U77, "A" bank; sheet 6: U36–U51, "B" bank), each with A(8:0), DQ(3:0) on MBUS(63:0), serial SDQ(3:0) on CBUS(95:0) or WTBUS(15:0), and RAS, CAS, DTOE, WE, DSF, SE, SC. AM29827 buffers drive address and control (U76, U55 on sheet 5; U35, U33 on sheet 6). `[sheets 5–6]`
- **Our note:** CBUS(95:0) is four 24-bit pixels; WTBUS(15:0) carries 4-bit-per-pixel window tags. This fits the BT463's 4:1 multiplexed pixel ports on sheet 8.

### Sheet 7: DRAM `[ND-SCH sheet 7]`
- Eight 72-pin SIMM sockets M1–M8 (SIMM72_DRAM), on MBUS(63:32) and MBUS(31:0), in four address groups (ADRAM, BDRAM, CDRAM, DDRAM). AM29827 buffers U31, U24, U25, U19 (address) and U9, U20, U14 (RAS/CAS/WE). `[sheet 7]`

### Sheet 8: RAMDAC and sync `[ND-SCH sheet 8]`
- U91 is a Brooktree **BT463**: pixel ports PIXA–PIXD(23:0) from CBUS(95:0), overlay ports OLA–OLD(3:0), window tag ports WTA–WTD(3:0) from WTBUS(15:0), microprocessor port D(7:0) on LBUS(31:24) with CE (_LBUS_BTCS), R/W and C0/C1 (HBUS(2), HBUS(3)) through 21.5 Ω resistors. JTAG on board. `[zone C–A 5–4]`
- Pixel clock: crystal Y4 drives an MC10H640 (U99) producing differential CLK100/_CLK100 to the BT463, and CLK25. `[zone D2–1]` **Our note:** a 100 MHz clock fits 1120 x 832 at about 68 Hz.
- Outputs IOR, IOG, IOB to connector J10 with 75 Ω terminations (R101, R110, R122), 27 pF caps and MMBD7000L clamp diodes; "PLACE AS CLOSE TO BT463 AS POSSIBLE, OR CLOSER". Voltage reference from a TL431 with 100 Ω resistors. `[zone B–A 3–1]`
- Sync generation: three EP910 PLDs U15 and U10 (EP910_SYNCGEN1/2) and U2 (EP910_SYNCGEN3) produce VID_HSYNC/VSYNC/HBLANK, _VID_CSYNC, DMA sync and JPEG blanking from CLK20D and VID_CLK. `[zone D 8–4]`

### Sheet 9: compression coprocessor connector `[ND-SCH sheet 9]`
- 74F652 registered transceivers U58–U61 bridge LBUS(31:0) to HBUS(31:0). `[zone D–A 7–6]`
- Connector J11 (rows A, B, C): A1–A24 VBUS(23:0); B1–B32 HBUS(0)–HBUS(31); row C carries VID_CLKENP2, VID_CLK2XC, JPEG_FIELD, VID_HSYNC/VSYNC, JPEG_HBLANK/VBLANK, VBUS_MODE(1:0), DMA_READ, JPEG_STALLEN, _JPEG_INTERRUPT, _JPEG_DETECT, _LBUS_RESET, _LBUS_STERM, JPEG_TM(1), JPEG_START, CLK10A. `[zone C 3–1]`

### Sheet 10: video decode and video clock `[ND-SCH sheet 10]`
- Inputs: pin jacks J7, J8 (composite) and J9 (S-Video) with 75 Ω terminations and LC filters. `[zone B–A 8]`
- TDA8708T (U23) and TDA8709 (U30) video ADCs; SAA7191 (U26) digital multistandard decoder with a 26.8 MHz crystal Y2; SAA7157 (U27) clock generator; SAA7192 (U17) colour space converter to VBUS(23:0); IIC control. `[sheet 10]`
- Video clocks VID_CLK2XA–E, VID_CLKP1A–C, VID_CLKENP2 and VID_CREF are buffered by AM29827 U18 with 22 Ω series resistors. `[zone C–B 2–1]`

### Sheet 11: video encode `[ND-SCH sheet 11]`
- SAA7192 (U5) converts VBUS to RGB; three TDA8702T DACs (U6, U12, U1) feed a Sony CXA1145 RGB-to-NTSC/PAL encoder (U4) with a 3.579545 MHz crystal Y1, a 200 ns delay line and a 3.57 MHz trap. `[sheet 11]`
- Outputs: composite pin jack J6, S-Video J5 (luma/chroma via MMBT3906 buffers), RGB on J4 (9-pin). `[zone D–A 2–1]`

### Sheets 12–13 `[ND-SCH sheets 12, 13]`
- Sheet 12 lists test points TP1–TP310 and their nets (clocks, DRAM/VRAM control, video buses). `[sheet 12]`
- Sheet 13: analogue supplies VCCA1/2/3 and VPP_12V derived from VCC and P12V through inductors (L13 150 µH, L15/L16 10 µH) and R135 21.5 Ω; about 130 bypass capacitors, mostly 0.1 µF 50 V; and a no-load test circuit (NL parts). `[sheet 13]`

---

## [ND-FAQ] Facts from the FAQ (secondary sources)
- NeXTanswers (quoted): "Neither the DRAM nor the VRAM on the NeXTdimension can be memory mapped by the application. When it becomes necessary, the i860 pages to disk via the host 68040—it does not write directly to disk itself." The VRAM can't be expanded. `[ND-FAQ lines 618–629, §ND memory]`
- User report: the ND goes in slot 2, it needs at least four SIMMs to function, and SIMMs fill the slots on the leading edge first. `[ND-FAQ lines 1442–1452, §4.4 ND Slots]`
- NeXT upgrade notes (quoted): a 68030 NeXT Computer needs an NBIC (N7008, $35) to use an ND; a 68040 NeXTcube needs neither an NBIC nor a power supply upgrade. A 68030 computer with serial number below AAK0016370 running only a colour display needs the Power Supply Upgrade Kit (N7029). ND upgrade prices: 8 MB N7014-08 $3,995; 16 MB N7014-16 $5,495; 32 MB N7014-32 $8,485. `[ND-FAQ lines 1630–1700]`
- **Our note:** the slot-2 placement and the "host pages for the i860" model matter for our emulation plan: NDserver on the 68040 drives the board, and the board never masters host memory (consistent with the CPU-board-is-not-a-slave constraint in the Dev Kit errata).
