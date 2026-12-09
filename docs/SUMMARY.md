# NeXT hardware docs: cited facts for next-display

Every fact below cites its source document, the PDF page (as counted by a PDF viewer), the printed page number, and the section. The PDFs are not stored in this repo. They are linked from the archive.org mirror of nextcomputers.org's NeXTfiles (snapshot 2026-05-28).

This is the short version. The full extraction of each document, one file per source, is in [specs/](specs/README.md).

The NeXTbus Specification and Development Kit guide are scans. Their text was read with OCR, so check any number against the cited page before relying on it.

## Sources

| Key | Document | Link |
|---|---|---|
| **[SPEC]** | *NextBus Specification*, NeXT product N6010, 81 pages | [NeXTbus_Specification.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNeXTbus_Specification.pdf) |
| **[NBIC]** | *NextBus Interface Chip Specification*, NeXT product N6011, © 1990, 142 pages | [NextBus_Interface_Chip_Specification.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNextBus_Interface_Chip_Specification.pdf) |
| **[DEVKIT]** | *NeXTbus Development Kit Installation Guide*, NeXT product N6024, © 1991, 20 pages | [NeXTbus Development Kit.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNeXTbus%20Development%20Kit.pdf) |
| [NBIC-SCH] | NBIC reference schematics | [NBIC_Schematic.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNBIC_Schematic.pdf), [NBIC_Breadboard_Schematic.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNBIC_Breadboard_Schematic.pdf) |
| [ND-SCH] | NeXTdimension schematics, 13 sheets (ND-01 … ND-13) | [ND-01.jpg](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FSchematics%2FNeXTdimension%2FND-01.jpg) (change the number for the other sheets) |
| [ND-FAQ] | NeXTdimension FAQ | [nd-faq.txt](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FFAQ%2FHardware%2FNeXT_Dimension%2Fnd-faq.txt) |

## Bus architecture

| # | Fact | Source |
|---|---|---|
| F1 | "The NextBus is a synchronous (12.5 MHz), multiplexed, multimaster bus that provides a strictly fair arbitration mechanism." It has "a small pin count (51 active lines)." | [SPEC] PDF p.13, printed 1-1, Ch. 1 "Overview" |
| F2 | "The NextBus is a superset of the NuBus, which is defined by IEEE Standard 1196." The three differences are clocks, data transfer rate and electrical interface. | [SPEC] PDF p.13, printed 1-1, Ch. 1 "Overview" |
| F3 | The basic cycle rate is 12.5 MHz, and bursts run at 25 MHz, giving "a NextBus peak data transfer rate of 100 Mbytes/second." | [SPEC] PDF p.13, printed 1-1, Ch. 1 "Overview"; repeated PDF p.61, printed A-1, App. A |
| F4 | "Although the NextBus address space supports 15 slot IDs, the NeXT Computer only supports slots 0, 2, 4, and 6." The NeXT CPU board is in slot 0 and provides the bus clock and timeout functions. | [SPEC] PDF p.13, printed 1-1, Ch. 1 "Overview" |
| F5 | The signal groups are Utility (RESET*, SID[3:0], INT*, PON, PUP), Control (BUSCLK, MCLKSEL*, START*, ACK*, TM[1:0]*, DSTB*, DRQ*), Arbitration (ARB[3:0]*, RQST*), Address/Data (AD[31:0]*), Parity (SP[3:0]*, SPV*), Power and Reserved. | [SPEC] PDF p.22, printed 2-1/2-2, Ch. 2, Table 2-1 "NextBus Signals" |
| F6 | Slot IDs are hard-wired on SID[3:0]: slot 0 = all GND, slot 2, 4 and 6 = combinations of +5 V and GND. | [SPEC] PDF p.23–24, printed 2-3–2-4, Ch. 2 "Utility Signals" |
| F7 | "BUSCLK is a 25 MHz clock that directly provides timing for burst transfers." MCLKSEL* is a 12.5 MHz signal driven only by the board in slot 0. | [SPEC] PDF p.25, printed 2-5, Ch. 2 "Control Signals" |
| F8 | BUSCLK has a 50/50 duty cycle. MCLK* (derived, not on the backplane) has a 75/25 duty cycle and corresponds to NuBus CLK. | [SPEC] PDF p.61, printed A-1, App. A "NextBus/NuBus Differences" |
| F9 | Arbitration "takes three 80 ns clock cycles." Bursts are 4, 8, 16 or 32 words, at two words per cycle. Both master and slave can apply flow control. There is one parity bit per byte (four in total). | [SPEC] PDF p.62, printed A-2, App. A |
| F10 | "NextBus follows the NuBus conventions of byte ordering. It is little-endian." | [SPEC] PDF p.37, printed 4-3, Ch. 4 "Byte Ordering" |
| F11 | Open-drain lines are pulled up by 220 Ω on the backplane. RESET* is pulled up with 470 Ω in the power supply. | [SPEC] PDF p.22–23, printed 2-2–2-3, Ch. 2, Fig. 2-1 and "Signal Line Determinacy" |
| F12 | The backplane pinout is in Appendix D. | [SPEC] PDF p.75–76, printed D-1–D-2, App. D "NextBus Backplane Pinout" |

## Electrical

| # | Fact | Source |
|---|---|---|
| F13 | "All NextBus signals are active-low." High (deasserted) is ">2.0V at the receiver" and low (asserted) is "<0.8V at the receiver". | [SPEC] PDF p.63, printed B-1, App. B, Table B-1 |
| F14 | Line drive (driver impedance ±30%): clock lines are 30 Ω, 6 mA, 20 pF max, with no hysteresis. Address/data and control lines are 30 Ω, 6 mA, 20 pF, with 400 mV hysteresis. Open-collector lines are 15 Ω, 24 mA (I<sub>OL</sub> only), 20 pF, with 400 mV hysteresis. Input leakage is ±10 µA. The 20 pF includes package, trace and connector. | [SPEC] PDF p.64, printed B-2, App. B, Table B-2 (checked against the scan) |
| F15 | NextBus "uses CMOS drivers and receivers," with "low-power drivers that don't require external termination," unlike NuBus's TTL. | [SPEC] PDF p.13, printed 1-1, Ch. 1 "Overview" |
| F16 | Supply limits: +5 V is 4.90–5.20 V. +12 V is 11.50–12.80 V. −12 V is −12.90 to −11.40 V. | [SPEC] PDF p.64, printed B-2, App. B, Table B-3 |
| F17 | Power budget: "NextBus boards should not draw more than 25 watts," made up of +5 V at 4 A (20 W), +12 V at 0.2 A (2.4 W) and −12 V at 0.2 A (2.4 W). | [SPEC] PDF p.64, printed B-2, App. B, Table B-4; also PDF p.53, Ch. 5 |
| F18 | EMI: use "at least four layers," and buffer bus signals "as close to the NextBus connector as possible," limiting each line to one LS load and 20 pF. | [SPEC] PDF p.65, printed B-3, App. B "EMI Guidelines for NextBus Boards" |

## Mechanical

| # | Fact | Source |
|---|---|---|
| F19 | The board is 10.840 in (275.33 mm) high by 10.637 in (270.17 mm) long, 0.062 in (1.57 mm) thick nominal and 0.079 in (2.00 mm) maximum. Components can be at most 0.85 in (21.59 mm) tall. | [SPEC] PDF p.51, printed 5-1, Ch. 5 "Board Specification" |
| F20 | "All NextBus boards must use a 96-pin Euro-DIN connector." | [SPEC] PDF p.54, printed 5-3, Ch. 5 "NextBus Connector Specification", Fig. 5-3 |
| F21 | The connector-plate drawings (Figs. 5-4 and 5-6) are replaced by errata drawings. | [DEVKIT] PDF p.15–16, printed A-2–A-3, App. A "NeXTbus Specification Errata" |

## NBIC (NextBus Interface Chip)

| # | Fact | Source |
|---|---|---|
| F22 | The NBIC "is a 144-pin CMOS device that can be used on any board made for the NeXT Computer," sitting between the local bus and the NextBus. | [NBIC] PDF p.14, printed 1-1, Ch. 1 "Overview" |
| F23 | It "Connects directly to the 25 MHz NextBus clock (GBUSCLK)," "Performs byte swapping as necessary between the little-endian NextBus and boards that contain big-endian processors," and has an internal FIFO for "up to two four-word (burst) transfers." | [NBIC] PDF p.15, printed 1-2, Ch. 1 "NBIC Features" |
| F24 | Slave-only boards "do not drive or receive NextBus arbitration lines." | [SPEC] PDF p.15, printed 1-3, Ch. 1 "NextBus Elements" |
| F25 | Full NBIC transaction timing is in Ch. 6, the electrical spec in Ch. 7, detailed timing parameters in App. B, and the pinout in App. C. | [NBIC] Contents / "About This Specification" |

## Design constraints (Development Kit errata)

| # | Fact | Source |
|---|---|---|
| F26 | "The NeXT CPU board cannot function as a NeXTbus slave. Attempts to access the CPU from a NeXTbus master board may result in a system failure." | [DEVKIT] PDF p.14, printed A-1, App. A "Design Constraints" |
| F27 | "The PON signal from the NeXT backplane may be noisy and may have several low-to-high transitions." "Do not drive the local bus until the second low-to-high PON transition." | [DEVKIT] PDF p.14, printed A-1, App. A "Design Constraints" |
| F28 | One 4 KB range per slot is intercepted by the 68030/68040: "s200CXXXh, where s is an even slot number (2, 4, or 6)." The workaround is to "set bit 28 of the NBIC Control register to 1" and address the board as slot s+1. | [DEVKIT] PDF p.15, printed A-2, App. A "Design Limitations" |
| F29 | "The NBIC does not support non-store and forward write burst transactions in systems with multiple NeXTbus masters." | [DEVKIT] PDF p.15, printed A-2, App. A "Design Limitations" |
| F30 | "You do not need to install the NBIC on NeXTcube 68040-based CPU boards." | [DEVKIT] PDF p.4, printed 1-1, Ch. 1 |

## Design conclusions (ours, not from the documents)

These are inferences for next-display, each tied to the facts above.

- **The FPGA must implement the NBIC's NeXTbus side.** NBIC parts are no longer obtainable, so the NBIC spec [F22–F25] is the reference design for an FPGA clone.
- **Slave-only.** A display card only needs to answer the host, and slave-only boards skip arbitration [F24]. The F29 errata then don't apply.
- **No DMA from host memory.** The CPU board can't be a slave [F26], so the 68040 must write commands and textures into card memory.
- **5 V interface.** The bus has TTL thresholds on 5 V CMOS [F13, F15, F16], so put 5 V-tolerant transceivers next to the connector [F18] and match the 30 Ω and 6 mA drive [F14].
- **Address map.** Answer at slot s+1, or avoid the s200Cxxx range [F28]. Wait for the second PON edge [F27].
- **Power.** The FPGA SoC, DDR, HDMI and regulators must fit in about 20 W from +5 V [F17].
