# NextBus Interface Chip (NBIC) Specification: extracted facts

**Source:** *NextBus™ Interface Chip™ Specification*, NeXT, Inc., © 1990, Reorder Product #N6011. The file is 142 scanned pages with a text layer.
**PDF:** [NextBus_Interface_Chip_Specification.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNextBus_Interface_Chip_Specification.pdf) (archive.org mirror of nextcomputers.org NeXTfiles, snapshot 2026-05-28)

**How to read the citations:** `[p.PDF / printed, Section]`. *PDF* is the page number a PDF viewer shows, and *printed* is the number printed on the page (for example 2-5 or B-19).

**Method:** body text comes from the PDF's own text layer, paraphrased. Short direct quotes are in quotation marks. The text layer scrambles tables, so every table here was transcribed from the page image and is marked **(checked against scan)**. Waveform figures are described and listed, not redrawn. Look at the cited page for waveforms.

**Why this file matters:** NBIC chips can't be bought today, so the card's FPGA must implement the NBIC's NextBus behaviour itself. This spec is the reference for that clone. Notes marked **Our note** are our own inferences and are not from the source.

Errata for this spec are printed in the NeXTbus Development Kit guide, Appendix A. See [nextbus-development-kit.md](nextbus-development-kit.md).

---

## Chapter 1: Introduction

### Overview
- The NBIC is a 144-pin CMOS chip. It interfaces the NextBus to a local bus that is optimized for the Motorola 68030. `[p.14 / 1-1, Ch. 1]`

### Features (as listed)
`[p.15 / 1-2, "NBIC Features"]`
- GBUSCLK (NextBus clock) at 25 MHz.
- Byte swapping between the big-endian local bus and the little-endian NextBus.
- Store-and-forward writes.
- A FIFO holding two 4-word transfers in each direction.
- CPU clock up to 25 MHz.
- Local bus clock up to 16.66 MHz.
- Supports 8-, 16- and 32-bit local devices.

### Board types
- On a slave-only board, the NBIC does no NextBus arbitration. `[p.16 / 1-3]`
- The NBIC has five registers: ID, Control, Configuration, Interrupt and Interrupt Mask. At power-up, software must write the ID register and set its VALID bit. `[p.20 / 1-7]`
- Local access to the NBIC's own registers uses NCS* instead of GBCYC*. The Configuration register is written only at power-up. `[p.23 / 1-10]`
- NextBus bursts through the NBIC are 4 words only. The NBIC transfers 32-bit words and does not recognize local size information, so data may be lost with smaller devices. `[p.23 / 1-10]`
- A slave-only board needs only local-master transactions, where a NextBus master reaches the board's local bus through the NBIC. `[p.23 / 1-10]`

---

## Chapter 2: NBIC functional description

### Functional blocks
- The NBIC has four functional blocks. The NextBus-master / local-slave path has a FIFO that holds two transactions and supports bus parking. `[p.24–25 / 2-1–2-2]`
- The local-master / NextBus-slave logic controls transactions where the NBIC is a NextBus slave and master of the local bus. "On a slave only board, this is the only transaction control logic that is used." It contains local bus arbitration logic and a FIFO that "can store the address and data for two transactions." `[p.27 / 2-4, "Local Master/NextBus Slave"]`

### Clocks
- LCLK (up to 16.66 MHz) is used when the NBIC is local master. CPUCLK (up to 25 MHz) is selected when BGACK* is deasserted. A slave-only board supplies only LCLK; if one clock rate is used, tie LCLK to CPUCLK. `[p.26 / 2-3; Fig. 2-3 p.27 / 2-4]`

### Timeout
- A transaction may last at most 255 MCLK cycles. An 8-bit counter starts at GSTART*; at cycle 256 the NBIC asserts GTM0* and GACK* (timeout). The CPU board also times out. `[p.28 / 2-5]`

### Reset
- GRESET* and LRESET* have Schmitt-trigger inputs, are sensitive to the negative edge, and are ORed with PON. When one reset is asserted, a pulse generator asserts the other for 1.28 µs. `[p.29–30 / 2-6–2-7]`

### Transaction type and size on the NextBus
**Table 2-1. NextBus Encoding of Transaction Type and Size** `[p.31 / 2-8]` **(checked against scan)**

| GTM1* | GTM0* | GAD1* | GAD0* | Type of cycle |
|---|---|---|---|---|
| L | L | L | L | Write byte 3 |
| L | L | L | H | Write byte 2 |
| L | L | H | L | Write byte 1 |
| L | L | H | H | Write byte 0 |
| L | H | L | L | Write halfword 1 |
| L | H | L | H | Write burst |
| L | H | H | L | Write halfword 0 |
| L | H | H | H | Write word |
| H | L | L | L | Read byte 3 |
| H | L | L | H | Read byte 2 |
| H | L | H | L | Read byte 1 |
| H | L | H | H | Read byte 0 |
| H | H | L | L | Read halfword 1 |
| H | H | L | H | Read burst |
| H | H | H | L | Read halfword 0 |
| H | H | H | H | Read word |

- NextBus data transfers are unjustified: a byte always travels on the same byte lane, whatever the transfer mode. The same holds for halfword lanes. `[p.31 / 2-8]`
- As printed: bytes at address 0 mod 4 travel on GAD[7:0]*, 1 mod 4 on GAD[15:8]*, "2 modulo 4 on GAD[24:16]*, and bytes 3 modulo 4 on GAD[31:25]*". `[p.31 / 2-8]` **Our note:** the last two ranges look like typos for GAD[23:16]* and GAD[31:24]*; Figure 2-7 and Figure 2-8 show 8-bit lanes.
- Figure 2-7: a NextBus word (AD31…AD0) is halfword 1 (high) and halfword 0 (low), and byte 3, byte 2, byte 1, byte 0 from high to low. `[p.31 / 2-8, Fig. 2-7]`
- For a burst, the burst size is encoded on GAD[6:2]*. All bursts are aligned to the burst size. `[p.31 / 2-8]`

**Table 2-2. NextBus Burst Size Encoding** `[p.32 / 2-9]` **(checked against scan)**

| AD6* | AD5* | AD4* | AD3* | AD2* | Words | Starting address |
|---|---|---|---|---|---|---|
| X | X | X | X | H | illegal: 2-word bursts not supported | — |
| X | X | X | H | L | 4 | A[31:4]0000 |
| X | X | H | L | L | 8 | A[31:5]00000 |
| X | H | L | L | L | 16 | A[31:6]000000 |
| H | L | L | L | L | 32 | A[31:7]0000000 |

### Byte ordering and byte swapping
- The NextBus follows NuBus byte ordering and is little-endian: byte 0 is on AD bits 7:0. 68030 boards such as the NeXT CPU board are big-endian: byte 0 is on local bus bits 31:24. `[p.32 / 2-9, Figs. 2-8, 2-9]`
- The NBIC performs byte swapping so that byte transfers between the big-endian CPU board and the little-endian NextBus are correct. "All boards with big-endian internal buses must perform byte swapping." `[p.33 / 2-10]`
- As printed: "Each of the four bytes of the 68030 word are connected to the corresponding NextBus byte lane … Byte 3 of a 68030 word (bits 7:0), for example, is connected to byte lane 3 of the NextBus (bits 31:24)". Swapping moves bytes within a word and leaves bit order within a byte unchanged. `[p.33 / 2-10, Fig. 2-10]`
- Consequence: bytes arrive correctly in byte, halfword, word or burst transfers, but a 32-bit word 1234 5678h written by a little-endian board is read by the 68030 as 7856 3412h. `[p.33 / 2-10; Fig. 2-11 p.34 / 2-11]`
- **Our note:** for our card, the FPGA's local side should keep 68k (big-endian) byte numbering so that the host sees framebuffer bytes in natural order.

### Single-word transactions
- A single-word transaction is a start cycle and an acknowledge cycle. The master asserts GSTART* while driving GTM[1:0]* and GAD[1:0]* for the cycle type, with the address on GAD[31:2]*. The slave completes it by asserting GACK* with status on GTM[1:0]*. `[p.34 / 2-11]`
- On writes the master drives data on GAD[31:0]* from the second clock until GACK*. On reads the slave drives data while asserting GACK*. `[p.34 / 2-11]`
- "D" marks the driving (rising) edge and "S" the sampling (falling) edge, matching the NextBus Specification. `[p.34 / 2-11]`

### Bursts
- The NBIC supports only 4-word bursts. `[p.35 / 2-12]`
- On the local bus, bursts use BREQ*/BACK*. BACK* stays asserted until the third word. A local master that does not support bursts answers with BERR*. `[p.36–37 / 2-13–2-14]`

### Store-and-forward
- With store-and-forward on, STERM* is returned immediately if the FIFO has room. In non-store-and-forward burst writes, the first three STERM* are immediate and the last is delayed. Store-and-forward writes do not report write errors. `[p.37 / 2-14]`
- As local master, the NBIC does not retry. A local retry becomes a NextBus error acknowledge. `[p.38 / 2-15]`

### Local master transaction types
**Table 2-3. Local master transaction types** `[p.38 / 2-15]` **(checked against scan)**

| SIZ1 | SIZ0 | LA1 | LA0 | Type |
|---|---|---|---|---|
| L | H | H | H | byte 3 |
| L | H | H | L | byte 2 |
| L | H | L | H | byte 1 |
| L | H | L | L | byte 0 |
| H | L | L | L | halfword 1 |
| L | L | L | L | burst |
| H | L | L | L | halfword 0 |
| L | L | L | L | word |

- Rows are as printed (halfword 1/halfword 0 and burst/word show identical codes; bursts are told apart by BREQ*). Byte 3 is bits 7:0 and halfword 0 is bits 31:16. Bursts assert BREQ*. `[p.38–39 / 2-15–2-16]`

**Table 2-4. Local master termination** `[p.39 / 2-16]` **(checked against scan)**

| STERM* | DSACK0* | DSACK1* | BERR* | HALT* | Result |
|---|---|---|---|---|---|
| H | H | H | H | H | insert wait |
| L | H | H | H | H | sync 32-bit ack |
| L | H | H | L | L | sync bus error |
| L | H | H | L | L | sync retry |
| H | H | H | L | L | async bus error |
| H | H | H | L | L | async retry |
| H | L | L | H | H | async 32-bit ack |
| H | L | H | H | H | async 16-bit ack |
| H | H | L | H | H | async 8-bit ack |

- Error rows are as printed. STERM* is synchronous to the rising clock edge. The other terminations may be asynchronous and must be stable for one cycle. BERR*/HALT* produce a NextBus error acknowledge (GACK* with TM1*, no TM0*) unless store-and-forward is on. `[p.39 / 2-16]`

### NBIC as local slave
- **Table 2-5 (read from NBIC):** every SIZ1/SIZ0/LA0/LA1 combination returns 32 bits. `[p.40 / 2-17]`

**Table 2-6. Write to NBIC** `[p.41 / 2-18]` **(checked against scan)**

| SIZ1 | SIZ0 | LA0 | LA1 | Type | Bits | Supported? | NextBus size |
|---|---|---|---|---|---|---|---|
| L | H | L | L | byte | 31:24 | yes | byte |
| L | H | L | H | byte | 23:16 | yes | byte |
| L | H | H | L | byte | 15:8 | yes | byte |
| L | H | H | H | byte | 7:0 | yes | byte |
| H | L | X | L | halfword | 31:16, 15:0 | yes | halfword |
| H | L | L | H | halfword | 23:8 | no | byte |
| H | H | L | L | 3 bytes | 31:8 | no | halfword |
| H | H | L | H | 3 bytes | 23:0 | no | byte |
| H | H | H | L | 3 bytes | 15:0 | yes | halfword |
| H | H | H | H | 3 bytes | 7:0 | yes | byte |
| L | L | L | L | word | 31:0 | yes | word |
| L | L | L | H | word | 23:0 | no | byte |
| L | L | H | L | word | 15:0 | yes | halfword |
| L | L | H | H | word | 7:0 | yes | byte |

**Table 2-7. NBIC as slave: termination** `[p.41 / 2-18]` **(checked against scan)**

| STERM* | DSACK0* | DSACK1* | BERR* | HALT* | Result |
|---|---|---|---|---|---|
| H | H | H | H | H | insert wait |
| L | H | H | H | H | sync 32-bit ack |
| L | H | H | L | H | sync bus error |
| L | H | H | L | L | sync retry |
| H | L | H | H | H | async 16-bit ack |

- Unsupported or misaligned writes are answered with DSACK1* (16-bit port size). `[p.40, 42 / 2-17, 2-19]`

---

## Chapter 3: Signal descriptions

### Signal list
**Table 3-1. NBIC signals** `[p.45 / 3-2]` **(checked against scan)**

| Group | Signal | Type | Pins | Note |
|---|---|---|---|---|
| Global | GAD[31:0]* | I/O | 32 | |
| Global | GARB[3:0]* | I/O | 4 | open drain |
| Global | GRQST* | I/O | 1 | open drain |
| Global | GDRQ* | I/O | 1 | |
| Global | GSTART* | I/O | 1 | |
| Global | GACK* | I/O | 1 | |
| Global | GTM[1:0]* | I/O | 2 | |
| Global | GDSTB* | I | 1 | |
| Global | GDSTBO* | O | 1 | |
| Global | GSP[3:0]* | I/O | 4 | |
| Global | GSPV* | I/O | 1 | |
| Global | GRESET* | I/O | 1 | open drain |
| Global | GINT* | O | 1 | open drain |
| Global | PON | I | 1 | |
| Global | GBUSCLK | I | 1 | |
| Global | GBUSCLKO | O | 1 | |
| Global | GMCLKSEL* | I | 1 | |
| Global | GMCLKSELO* | O | 1 | |
| Local | LAD[31:0] | I/O | 32 | |
| Local | BR* | O | 1 | open drain |
| Local | BG* | I | 1 | open drain |
| Local | BGACK* | I/O | 1 | |
| Local | LBR* | I | 1 | |
| Local | LBG/EXSEL | O | 1 | |
| Local | NCS* | I | 1 | |
| Local | GBCYC* | I | 1 | |
| Local | GMASTER* | O | 1 | |
| Local | GSLAVE*/SINT* | I/O | 1 | |
| Local | FB* | O | 1 | |
| Local | SIZ[1:0] | I/O | 2 | |
| Local | DS* | I/O | 1 | |
| Local | AS* | O | 1 | |
| Local | ASIN* | I | 1 | |
| Local | R/W* | I/O | 1 | |
| Local | RMC* | I/O | 1 | |
| Local | BREQ* | I/O | 1 | |
| Local | BACK* | I/O | 1 | |
| Local | DSACK[1:0]* | I/O | 2 | |
| Local | STERM* | I/O | 1 | |
| Local | HALT* | I/O | 1 | |
| Local | BERR* | I/O | 1 | |
| Local | LRESET* | I/O | 1 | open drain |
| Local | OE | I | 1 | |
| Local | BUSCLKIN | I | 1 | |
| Local | CPUCLK | I | 1 | |
| Local | LCLK | I | 1 | |
| Power | +5V | | 10 | |
| Power | GND | | 14 | |
| Power | RSVD[5:0] | | 5 | as printed |

### Global (NextBus) signals
**GARB[3:0]* arbitration ID by slot** `[p.47 / 3-4]` **(checked against scan)**

| Slot | GARB3 | GARB2 | GARB1 | GARB0 |
|---|---|---|---|---|
| 0 | +5V | +5V | +5V | +5V |
| 2 | +5V | +5V | GND | +5V |
| 4 | +5V | GND | +5V | +5V |
| 6 | +5V | GND | GND | +5V |

- The NBIC does not support NextBus parity. `[p.49 / 3-6]`
- GRESET* has a 470 Ω pull-up on the backplane. GINT* is asserted when SINT* is asserted and the interrupt mask is enabled. `[p.49 / 3-6]`

### Local signals
`[p.50–53 / 3-7–3-10]`
- LBR* has a 100 kΩ pull-up.
- LBG/EXSEL: its function is chosen by Configuration bit 25. As EXSEL it decodes Fs000000–FsFFFFFF, is invalid for writes, and must be qualified with AS*.
- NCS* selects the NBIC's own registers: the Control register is in word 0 and the ID register in word 1.
- GMASTER*, GSLAVE*/SINT* (function chosen by Configuration bit 26) and FB* are local status/control outputs.
- STERM* is asserted once per word in bursts. BERR* and HALT* use STERM* timing.
- OE tristates all NBIC outputs (used for testing).

**SIZ[1:0] encoding** `[p.51 / 3-8]` **(checked against scan)**

| Size | SIZ1 | SIZ0 |
|---|---|---|
| 32 bits | L | L |
| 24 bits | H | H |
| 16 bits | H | L |
| 8 bits | L | H |

### Clock and power pins
- BUSCLKIN, GBUSCLKO and GMCLKSELO* are driven only by the slot-0 board (the CPU board). All power pins must be connected. `[p.54 / 3-11]`

---

## Chapter 4: NBIC registers

### Register map
- The Configuration register is loaded from resistors on LAD at power-up, so local LAD drivers must be tristated while PON is deasserted. `[p.56 / 4-1]`
- Locally (with NCS*), the Control register is at 0h and the ID register at 4h. `[p.56 / 4-1]`
- From the NextBus, the ID register reads at FsFFFFF0–FsFFFFFC (LSB at …FC). The Interrupt register is one bit, set by SINT*, read-only from the NextBus. The Interrupt Mask register is read/write from the NextBus. Figure 4-1 shows that the ID register may instead live in board memory. `[p.57 / 4-2, Fig. 4-1]`
- Interrupt register: FsFFFFE8, read-only. Interrupt Mask register: FsFFFFEC, read/write. Mask = 1 passes SINT* through to GINT*. `[p.63–64 / 4-8–4-9]`

### ID register
`[p.58–59 / 4-3–4-4]`
| Bits | Field |
|---|---|
| 31 | VALID |
| 30:16 | Manufacturer ID (15 bits, assigned by NeXT) |
| 15:0 | Board ID |

- Written locally as one word. On the NextBus each byte appears in byte 0 of a separate word, which suits a byte-wide ROM.
- If the ID register is external, set Configuration bit 23 (EXIDREGEN).
- VALID is 0 at power-on and must be set by software.

### Control register
`[p.60 / 4-5]`
| Bit | Name | Meaning |
|---|---|---|
| 28 | IGNSID0 | Ignore SID0: the board responds to two slots' space (512 MB) |
| 27 | STFWD | Store-and-forward. 1 (enabled) at power-up. Buffers up to 8 words. No write error is reported. |
| 26 | RMCOL | Read-modify-write collision status. Write 1 to clear. |

- Control bits may be changed only when the NextBus is idle.

### Configuration register
`[p.61–63 / 4-6–4-8]` **(slot table checked against scan)**
- Bits 31:28: slot ID latched from LAD31..28 at PON. LAD31 = SID3, LAD30 = SID2, LAD29 = SID1, LAD28 = SID0.

| Slot | LAD31 (SID3) | LAD30 (SID2) | LAD29 (SID1) | LAD28 (SID0) |
|---|---|---|---|---|
| 0 | GND | GND | GND | GND |
| 2 | GND | GND | +5V | GND |
| 4 | GND | +5V | GND | GND |
| 6 | GND | +5V | +5V | GND |

- The slot ID is brought from the connector's SID pins through 10 kΩ resistors to LAD[31:28]. The NBIC has internal 50 kΩ pull-downs. Resistors on LAD also set bits 23–27.
- This confirms that backplane pin SID28 is SID0.

| Bit | Name | Meaning |
|---|---|---|
| 27 | DISRMCERR | Disable RMC deadlock error (default 0) `[p.62 / 4-7]` |
| 26 | SINTEN | 0: pin is GSLAVE* output. 1: pin is SINT* input, driving GINT*. |
| 25 | EXSEL | Pin LBG/EXSEL is EXSEL. |
| 24 | SSDECODE | Pass slot space Fs000000–FsFFFFE4 through to the local bus. If 0, those accesses time out. |
| 23 | EXIDREGEN | Pass the ID addresses to the local bus (external ID register). Requires bit 24 = 1. `[p.63 / 4-8]` |

### Errors
- Retry (BERR* + HALT*) is used on deadlock. Bus error is used on timeout or RMC deadlock; RMC deadlock also sets RMCOL. `[p.64–65 / 4-9–4-10]`

### Power-on sequence
- At PON, LAD31..23 are latched. Software then writes the ID and sets VALID, and may clear STFWD. `[p.66 / 4-11]`

---

## Chapter 5: Local bus arbitration
- Slave-only board: no local arbitration. The NBIC is always local master. LBR* is held high (100 kΩ pull-up) and BR* is tied to BG*. `[p.70 / 5-3]`
- Two local masters: the NBIC gives a 3-clock bus-release delay. `[p.71 / 5-4]`
- Three local masters: LBR*/LBG are used. Master 2 wins if it requests within one clock. `[p.72–74 / 5-5–5-7]`
- The Dev Kit errata replace the three-master arbitration description. `[Dev Kit A-4]`

---

## Chapter 6: Local bus transactions
- The NBIC uses LCLK as local master. Each clock has phase 1 and phase 2. `[p.80 / 6-5]`

### Single-word read by local master NBIC
`[p.81–82 / 6-6–6-7]`
- Clock 1: BGACK*, FB* and GSLAVE* asserted; LAD and SIZ driven; R/W* high.
- Clock 2: AS* and DS* asserted.
- Clock 5: slave terminates with DSACK (phase 1) or STERM*.
- Clock 6: NBIC latches data on the falling edge.
- Clock 9: lines released and BGACK* deasserted.

### Single-word write by local master NBIC
- Data on LAD and DS* in clock 3 phase 2; termination in clock 5; latched at the falling edge of clock 6. `[p.82–83 / 6-7–6-8]`

### Burst by local master NBIC
- BREQ* in clock 2. BACK* and STERM* in clock 5 phase 2. Words latched on the falling edges of clocks 6, 7, 8 and 9. BREQ* deasserted in clock 8. Release in clock 12. DSACK is not used. `[p.84–87 / 6-9–6-12]`
- Read-modify-write: RMC* is asserted with GBCYC*. `[p.87 / 6-12]`

### Local slave transactions
- When a local master accesses the NextBus through the NBIC, transactions take 7–13 clocks and use GMASTER*, ASIN* and GBCYC*. `[p.88–97 / 6-13–6-22]`
- **Our note:** our card is slave-only, so this path is not needed unless the card ever masters the NextBus.

---

## Chapter 7: Electromechanical design specifications

### Package
- Figures 7-1 and 7-2 give the 144-pin grid package outline (15 × 15 grid, rows A–R, columns 1–15, bottom view), with body dimensions of about 1.551–1.571 in (39.40–39.90 mm) and 0.100 in (2.54 mm) pin pitch. `[p.98–99 / 7-1–7-2, Figs. 7-1, 7-2]` Dimensions are approximate readings of the drawing; use the page for exact values.

### Logic levels
- All NextBus signals are active-low. High (deasserted) is >2.0 V at the receiver; low (asserted) is <0.8 V at the receiver. `[p.99 / 7-2]`
- The 20 pF loading in Table 7-1 includes package, trace and connector capacitance. `[p.99 / 7-2]`

### DC characteristics
**Table 7-1. NBIC DC Electrical Characteristics** `[p.100 / 7-3]` **(checked against scan)**

| Characteristic | Condition | Pins | Symbol | Min | Max | Unit |
|---|---|---|---|---|---|---|
| Input high voltage | | | VIH | 2.0 | VCC | V |
| Input low voltage | | | VIL | −0.5 | 0.8 | V |
| Input low leakage current | Vin = GND (nominal 50K pull-up) | BG*, LBR*, NCS*, GBCYC*, ASIN*, PON, OE, GMCLKSEL*, BUSCLKIN, GBUSCLK, GDSTB*, CPUCLK, LCLK | IIL | −0.2 | −0.03 | mA |
| Input high leakage current | Vin = VCC (nominal 50K pull-up) | BG*, LBR*, NCS*, GBCYC*, ASIN*, PON, OE, GMCLKSEL*, BUSCLKIN, GBUSCLK, GDSTB*, CPUCLK | IIH | −10 | 10 | µA |
| Pin low Hi-Z leakage | Vin = GND | LAD[31:0], GMASTER*, BR*, LBG*, AS*, GDSTBO*, FB*, GBUSCLKO, GMCLKSELO* | ITSIL | −0.01 | +0.01 | mA |
| Pin low Hi-Z leakage | Vin = GND, nominal 50K pull-up | GAD[31:0]*, DS*, R/W*, RMC*, SIZ[1:0], GSLAVE*, BREQ*, GSPV*, GTM[1:0]*, BGACK*, STERM*, DSACK[1:0]*, BERR*, HALT*, GDRQ*, GSTART*, GACK*, GRESET*, GRST*, GSP[3:0] | ITSIL | −.2 | −0.03 | mA |
| Pin low Hi-Z leakage | Vin = GND, nominal 25K pull-up | GARB[3:0]*, GRQST*, GINT* | ITSIL | −0.4 | −0.06 | mA |
| Pin high Hi-Z leakage | Vin = VCC | GMASTER*, BR*, LBG*, GDSTBO*, GSLAVE*, AS*, FB*, GINT*, GMCLKSELO*, BACK, GAD[31:0]*, DS*, R/W*, RMC*, SIZ[1:0], BREQ*, BGACK*, STERM*, DSACK[1:0]*, BERR*, HALT*, GACK*, GTM[1:0]*, GDRQ*, GRESET*, GSRST*, GSPV*, GSTART*, GSP[3:0]*, GARB[3:0]*, GRQST*, GBUSCLKO | ITSIH | −0.01 | +0.01 | mA |
| Pin high Hi-Z leakage | Vin = VCC, nominal 50K pull-down | LAD[31:0] | ITSIH | +0.03 | +0.2 | mA |
| Output high voltage | IOH = −400 µA (open drain not included) | GAD[31:0]*, GSTART*, GDRQ*, GACK*, GTM[1:0]*, GDSTBO*, GSPV*, LBG*, GSLAVE*, GMASTER*, FB*, SIZ[1:0], R/W*, GSP[3:0]*, GMCLKSELO*, RMC*, DSACK[1:0]*, BREQ*, BACK*, STERM*, GBUSCLKO, DS*, AS* | VOH | 2.4 | — | V |
| Output low voltage | IOL = 4 mA | LAD[31:0], GSLAVE*, GMASTER*, BR*, BACK*, LBR*, AS*, R/W*, RMC*, SIZ[1:0], BREQ*, BACK, FB*, BG*, STERM*, DS*, DSACK[1:0]*, BERR*, HALT* | VOL | — | 0.5 | V |
| Output low voltage | IOL = 8 mA | GAD[31:0]*, GSTART*, GACK*, GTM[1:0]*, GDSTBO*, GRESET*, GDRQ*, GSPV*, GSP[3:0]*, GSRST* | VOL | — | 0.5 | V |
| Output low voltage | IOL = 16 mA | GINT*, GBUSCLKO, GMCLKSELO*, GRQST*, GARB[3:0]*, GDSTBO, GRESET* | VOL | — | 0.5 | V |
| Power dissipation | TA = 0 °C | | PD | | 0.5 | W |
| Power dissipation | TA = 70 °C | | PD | | 0.4 | W |
| Capacitance | Vin = 0 V, TA = 25 °C, f = 1 MHz | | Cin | | 20 | pF |

- Pin names are as printed, including GRST*/GSRST*, which do not appear in Table 3-1 or the pinout. `[p.100 / 7-3]`
- **Our note:** the 50K/25K pull-ups on GAD/GARB/GRQST are internal to the NBIC. A 3.3 V FPGA behind level shifters must provide equivalent pull-ups, and must meet the 8 mA (GAD) and 16 mA (GARB, GRQST, GINT) sink currents.

### Power
**Table 7-2. NextBus board power supply voltage limits** `[p.101 / 7-4]` **(checked against scan)**

| Supply | Minimum | Vsup | Maximum |
|---|---|---|---|
| +5V | 4.90 | +5V | 5.20 Vdc |
| +12V | 11.50 | +12V | 12.80 Vdc |
| −12V | −12.90 | −12V | −11.40 Vdc |

**Table 7-3. NextBus board power budget** `[p.101 / 7-4]` **(checked against scan)**

| Rail | Current | Power |
|---|---|---|
| +5V | 4 A | 20 W |
| +12V | 0.200 A | 2.4 W |
| −12V | 0.200 A | 2.4 W |
| **Total** | | **24.8 W** |

- "NextBus boards should not draw more than 25 watts of power." `[p.101 / 7-4]`

### EMI guidelines
`[p.101–103 / 7-4–7-6]`
- The board developer is responsible for FCC authorization.
- Use boards with at least four layers (power and ground on two), or very low-impedance power and ground.
- Buffer high-speed signals and separate them from lower-speed logic.
- Follow the NBIC placement guidelines: buffer signals from the 96-pin connector as close to the connector as possible.
- "Limit the drive to one LS load with a maximum of 30 pF capacitance."
- Keep clock oscillators and their lines away from the NextBus connector.
- Provide good high-frequency decoupling and supply filtering at power connectors.
- With external I/O: filter every I/O and power line at the connector (RC/LC packs or common-mode chokes); shape signal spectra, "especially video"; use a quality plated connector that takes a shielded plug, bonded to the metal I/O fence; shield all external cables with the braid bonded around the whole connector; keep cables short and don't bundle fast with slow signals. Test the whole system as it will be operated.

### Product safety
`[p.103–104 / 7-6–7-7]`
- The NeXT Computer is UL- and CSA-approved with one CPU board and three dummy NextBus boards. Every NextBus board must obtain UL and CSA listing as a component subassembly.
- Stay within the connector's maximum power. Use safety-agency-approved components.
- PCB material 94V-0 or better; wire UL/CSA listed and flame-rated "VW-O" (as printed); plastic parts 94V-2 or better.
- Secure wiring against chafing. Connectors must be safe if plugged in backwards or into the wrong place. Avoid soldering; no tack soldering. Provide installation instructions.

---

## Appendix A: NBIC implementation notes (sample slave-only memory board)
- The example is a 4 MB slave-only memory board: byte, halfword and word transfers; bursts at 20 MB/s; no parity or ECC. "The sample in this appendix has not been built." `[p.106 / A-1]`
- Parts: the NBIC, a 16 MHz oscillator, a PLE memory controller, a 16L8 PAL holding the manufacturer and board ID, an address latch and multiplexer for DRAM addresses, and four 32-bit 1 MB SIMMs. `[p.106 / A-1]`
- **Clocks:** the whole board runs at 16 MHz, the maximum LCLK. LCLK and CPUCLK are tied together and driven by the local oscillator. BUSCLKIN is not connected; only the CPU board in slot 0 uses it. `[p.106 / A-1]`
- **Local arbitration:** BR* is looped back to BG*. BGACK* is ignored. LBR is pulled up. LBG is ignored. BG* and BGACK* are open drain and pulled up with 1 kΩ. `[p.107 / A-2]`
- **Transaction control:** the local interface is identical to a 68030's. AS* is tristated when the NBIC doesn't own the local bus, so it has a 1 kΩ pull-up. STERM* terminates transactions. DSACK0*/DSACK1* are unused and pulled up with 10 kΩ. The board never asserts BERR* or HALT*, never masters the NextBus, and so never uses GBCYC* or ASIN*; all of these share the 10 kΩ pull-up. `[p.107 / A-2]`
- **Power-on:** the rising edge of PON loads the SID and Configuration values into the NBIC and clocks the SID into the memory-controller PAL. GSRST* resets the PAL; it is open drain with a 330 Ω pull-up. OE is unused. `[p.107 / A-2]`

**Table A-1. Configuration register settings for the sample slave memory board** `[p.108 / A-3]` **(checked against scan)**

| LAD bus bit | Function | Default | Action |
|---|---|---|---|
| 23 | External ID register disable | 1 | (use external ID register) |
| 24 | Slot space decode enable | 1 | (allow slot space access) |
| 25 | External slot space select | 0 | (disable SSEL output) |
| 26 | Global interrupt enable | 0 | (enables GSLAVE as output) |
| 27 | Disable RMC deadlock error | 0 | (not required) |

- Figure A-1 is the sample board schematic (underscore prefix = active-low). It has not been built or tested. `[p.108–110 / A-3–A-5, Fig. A-1]`
- Figures A-2 to A-5 show memory-controller timing against NBIC outputs (GSLAVE*, AS*, R/W*, AD, STERM*, ALEN*, OE(1:0)*, MADR(8:0), RAS(1:0), CAS(3:0), WE(3:0)), with clocks 1–14. The row address is A(21:13) and the column address A(12:4). `[p.111–112 / A-6–A-7]`
  - A-2: single-word read by local master NBIC (9 clocks).
  - A-3: burst read by local master NBIC (14 clocks, CAS stepping through 4 words).
  - A-4: single-word write by local master NBIC.
  - A-5: burst write by local master NBIC, WE(0)…WE(3) per word.

---

## Appendix B: NBIC timing parameters
- All diagrams assume 30 pF loads on all signals except buses, which are assumed to be 100 pF. "Single-Word" means any transfer of one 32-bit word or less. `[p.114 / B-1]`
- "While NeXT has attempted to provide accurate timing relationships in this appendix, all parameters are still preliminary and subject to change." `[p.114 / B-1]`
- The Dev Kit errata give corrected NBIC timing parameters (clock inputs, local slave, local master). See [nextbus-development-kit.md](nextbus-development-kit.md).
- Values below are in nanoseconds (the unit is not printed; the clock periods confirm it).

### Figures
| Figure | Title | Page |
|---|---|---|
| B-1 | NBIC Clock Timing (BUSCLKIN, CPUCLK, LCLK) | p.114 / B-1 |
| B-2 | NBIC Control Register Read from the Local Bus | p.115 / B-2 |
| B-3 | NBIC Control Register Write from the Local Bus | p.116 / B-3 |
| B-4 | Single-Word Read from Local Slave NBIC | p.117 / B-4 |
| B-5 | Single-Word Write to Local Slave NBIC | p.118 / B-5 |
| B-6 | Burst Read from Local Slave NBIC | p.119 / B-6 |
| B-7 | Burst Write to Local Slave NBIC | p.120 / B-7 |
| B-8 | Read-Modify-Write Cycle to Local Slave NBIC | p.121 / B-8 |
| B-9 | Retry on Local Slave NBIC during a Single-Word Transaction | p.122 / B-9 |
| B-10 | Retry on Local Slave NBIC during a Burst Transaction | p.123 / B-10 |
| B-11 | Single-Word Read by Local Master NBIC | p.124 / B-11 |
| B-12 | Single-Word Write by Local Master NBIC | p.125 / B-12 |
| B-13 | Burst Read by Local Master NBIC | p.126 / B-13 |
| B-14 | Burst Write by Local Master NBIC | p.127 / B-14 |
| B-15 | Error during Single-Word Transaction by Local Master NBIC | p.128 / B-15 |
| B-16 | Error during Burst Transaction by Local Master NBIC | p.129 / B-16 |
| B-17 | Detailed Arbitration Timing | p.130 / B-17 |
| B-18 | Reset Signal Timing | p.131 / B-18 |

### Notes printed on the figures
- The NBIC Control and ID registers must be accessed as 32-bit registers. `[p.115–116 / B-2–B-3]`
- DS* is not required for slave operation. `[p.115–121 / B-2–B-8]`
- "If BGACK* and GBCYC* are asserted before ASIN* falls, GMASTER* is asserted earlier than shown. When this happens, GMASTER* is combinatorially driven from the falling edge of ASIN*." `[p.116–123 / B-3–B-10]`
- The local slave diagrams show minimal access times; the NBIC may insert extra wait cycles where shown. `[p.117–123 / B-4–B-10]`
- DSACK1* and STERM* are mutually exclusive. DSACK1* is asserted in response to unaligned accesses. `[p.118 / B-5]`
- In bursts to the local slave NBIC: BREQ* only needs to be held until the first STERM*. When BGACK* is asserted, BACK* is driven combinatorially from GBCYC* and BREQ*, so it comes earlier than shown. `[p.119–120 / B-6–B-7]`
- When BGACK* is asserted and the NBIC generates a retry, HALT* and BERR* are asserted for four LCLK cycles instead of one. `[p.122–123 / B-9–B-10]`
- In local master diagrams, the slave may insert wait cycles where shown, and DSACK[1:0]* and STERM* are mutually exclusive. `[p.124–125, 128 / B-11–B-12, B-15]`
- "The NBIC Master does not retry transactions." `[p.128 / B-15]`
- Arbitration: the diagram shows timing only. The falling edge of BR* is generated from BUSCLK and is asynchronous to LCLK. BG* is synchronized by the NBIC and can be delivered asynchronously. `[p.130 / B-17]`
- Reset: LRESET* and GRESET* are both open drain. Initial reset must be asserted for at least T90 + T91 ns. The NBIC does not assert the other reset until the end of T91. `[p.131 / B-18]`

### Clock inputs
`[p.132 / B-19]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T1 | BUSCLKIN high pulse width | 17 | 20 | 23 |
| T2 | BUSCLKIN low pulse width | 17 | 20 | 23 |
| T3 | BUSCLKIN period | 36 | 40 | 44 |
| T4 | CPUCLK high pulse width | 17 | 20 | 500 |
| T5 | CPUCLK low pulse width | 17 | 20 | 500 |
| T6 | CPUCLK period | 36 | 40 | 1000 |
| T7 | LCLK high pulse width | 26 | 30 | 500 |
| T8 | LCLK low pulse width | 26 | 30 | 500 |
| T9 | LCLK period | 55 | 60 | 1000 |

### Local slave timing
`[p.132 / B-19]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T10 | ASIN* to falling edge of CLK setup | 25 | - | - |
| T11 | Address, R/W*, SIZ0, SIZ1 setup to ASIN* falling | 15 | - | - |
| T12 | LAD (address) hold from ASIN* falling | 15 | - | - |
| T13 | LAD write data setup to falling CLK | 15 | - | - |
| T14 | GBCYC*, NCS*, BREQ*, RMC* setup to rising CLK | 20 | - | |
| T15 | GBCYC*, NCS*, ASIN*, R/W*, SIZx, RMC* hold from falling CLK | 10 | - | - |
| T16 | STERM*, BERR*, HALT* asserted from falling edge of CLK | - | 16 | 20 |
| T17 | STERM*, BERR*, HALT* deasserted from falling edge of CLK | - | 16 | 20 |
| T18 | DSACK1* asserted from rising edge of CLK | - | 18 | 24 |
| T19 | DSACK1* deasserted from rising edge of ASIN* | - | 15 | 20 |
| T20 | GMASTER* asserted from rising edge of CLK | - | 25 | 35 |
| T21 | GMASTER* deasserted from rising edge of CLK | - | 25 | 35 |
| T22 | LAD write data hold from falling CLK | 15 | - | - |
| T23 | LAD read data valid from rising CLK | - | - | 25 |
| T24 | LAD read data goes Hi-Z from falling CLK | - | - | 25 |
| T26 | BACK* asserted from rising CLK | - | 35 | 45 |
| T27 | BACK* deasserted from rising CLK | - | - | 45 |
| T30 | LAD read data from rising CLK | - | 33 | 45 |
| T31 | LAD read data hold from rising CLK | 10 | - | - |
| T32 | ASIN* asserted from falling CLK | 5 | - | - |

(T25, T28 and T29 are not printed.)

### Local master timing
`[p.133 / B-20]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T50 | BGACK*, AS*, DS*, FB*, R/W*, RMC*, SIZx, GSLAVE* driven from falling LCLK | - | - | 20 |
| T51 | LAD (address), R/W*, RMC*, SIZx valid from rising LCLK | - | 30 | 38 |
| T52 | AS* asserted from falling LCLK | 15 | 28 | 36 |
| T52A | BREQ* asserted from falling LCLK | - | - | 25 |
| T53 | LAD (address) hold from rising LCLK | 10 | - | - |
| T54 | DS* asserted from falling LCLK | 15 | 25 | 33 |
| T55 | LAD write data valid from rising LCLK | - | 40 | 50 |
| T56 | DSACKx, BERR*, HALT* setup to falling LCLK to guarantee NBIC response | 15 | - | - |
| T57 | STERM*, BACK* setup to rising LCLK | 20 | - | - |
| T58 | STERM* hold from rising LCLK | 20 | - | - |
| T60 | AS*, DS* deasserted from falling LCLK | - | - | 33 |
| T61 | DSACKx, BERR*, HALT* hold time from AS* deasserted | - | - | 15 |
| T62 | FB*, AD (write data), R/W*, SIZx, RMC* invalid from rising LCLK | - | - | 10 |
| T63 | BGACK*, AS, DS, FB*, R/W*, RMC*, SIZx tristate from falling LCLK | - | - | 20 |
| T63A | GSLAVE* deasserted from falling LCLK | - | - | 25 |
| T64 | LAD read data setup to falling LCLK | 30 | - | - |
| T65 | LAD read data hold from falling LCLK | 30 | - | - |
| T66 | LAD burst write data change from falling LCLK | 15 | - | 50 |
| T67 | BREQ* deasserted from third STERM* at falling LCLK | - | - | 20 |
| T68 | BACK* deasserted from BREQ* deasserted | 0 | - | - |
| T69 | LAD read data setup to falling LCLK | 20 | - | - |
| T70 | LAD read data hold from falling LCLK | 20 | - | - |

- Note as printed: T7 + T52 − T51 > 15 ns, and T8 + T53 − T52 > 15 ns. `[p.133 / B-20]`
- **Our note:** this is the timing that matters most for a slave-only clone, because on our card the NBIC role is always local master. In the FPGA the "local bus" becomes an internal interface, so these numbers describe NBIC behaviour, not hard constraints we must meet.

### Local arbitration timing
`[p.134 / B-21]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T80 | BR* deasserted from falling LCLK | - | - | 30 |
| T81 | BG* setup to falling LCLK (first synchronizer flip-flop) | 20 | - | 30 |
| T82 | BR* hold from falling LCLK | Asynchronous | | |
| T83 | BGACK* asserted from falling LCLK | - | - | 30 |
| T84 | BGACK* deasserted from falling LCLK | - | - | 30 |
| T85 | LBR* setup to falling LCLK | - | - | 30 |
| T86 | LBR* hold from falling LCLK | 10 | - | - |
| T87 | LBG asserted from falling LCLK | - | - | 30 |
| T88 | LBG deasserted from falling LCLK | - | - | 30 |

### Reset timing
`[p.134 / B-21]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T90 | LRESET*(i) → GRESET*(o) or GRESET*(i) → LRESET*(o) delay | 240 | - | - |
| T91 | GRESET*(o) → LRESET*(i) or LRESET*(o) → GRESET*(i) delay | 240 | - | - |
| T92 | NBIC-asserted LRESET* or GRESET* pulse width | 1200 | - | 1360 |

- "If ASIN* is asserted and then deasserted in an aborted transaction attempt, when ASIN* is deasserted GBCYC* must remain deasserted and held through the next rising edge of CPUCLK or LCLK." `[p.134 / B-21, Note]`

---

## Appendix C: NBIC pinout
**144-pin grid, rows A–R (no I, O, Q), columns 1–15. Inner pins exist only in rows A–C and N–R, and in columns 1–3 and 13–15.** `[p.136 / C-1]` **(checked against scan)**

| Pin | Signal | Pin | Signal | Pin | Signal | Pin | Signal |
|---|---|---|---|---|---|---|---|
| A1 | GTM1* | C7 | GND | H13 | VCC | N10 | SIZ0 |
| A2 | GAD18* | C8 | GSTART* | H14 | LAD17 | N11 | GND |
| A3 | spare | C9 | VCC | H15 | LAD16 | N12 | STERM* |
| A4 | GAD20* | C10 | GND | J1 | GMCLKSEL* | N13 | NCS* |
| A5 | GDSTB* | C11 | GAD29* | J2 | GAD9* | N14 | LAD30 |
| A6 | spare | C12 | LAD0 | J3 | GND | N15 | LAD26 |
| A7 | GAD23* | C13 | LAD3 | J13 | GND | P1 | GAD5* |
| A8 | GAD24* | C14 | LAD5 | J14 | LAD20 | P2 | GAD4* |
| A9 | GAD25* | C15 | LAD8 | J15 | LAD18 | P3 | GAD2* |
| A10 | GBUSCLKO | D1 | GARB3* | K1 | GMCLKSELO* | P4 | GAD0* |
| A11 | GAD26* | D2 | GAD15* | K2 | GINT* | P5 | GMASTER* |
| A12 | GAD27* | D3 | GND | K3 | VCC | P6 | LBG/EXSEL |
| A13 | GAD28* | D13 | GND | K13 | LAD23 | P7 | GSLAVE*/SINT* |
| A14 | GAD30* | D14 | LAD7 | K14 | LAD22 | P8 | BR* |
| A15 | LAD1 | D15 | LAD9 | K15 | LAD19 | P9 | RMC* |
| B1 | GRESET* | E1 | GARB2* | L1 | GAD8* | P10 | R/W* |
| B2 | GAD17* | E2 | GAD14* | L2 | GTM0* | P11 | AD* (as printed; AS* in Fig. C-2) |
| B3 | GSPV* | E3 | GND | L3 | VCC | P12 | DSACK1* |
| B4 | GAD19* | E13 | LAD6 | L13 | LAD27 | P13 | BACK* |
| B5 | GDSTBO* | E14 | LAD10 | L14 | LAD25 | P14 | OE |
| B6 | spare | E15 | LAD11 | L15 | LAD21 | P15 | LAD29 |
| B7 | GAD22* | F1 | GARB1* | M1 | GAD7* | R1 | GSP0* |
| B8 | spare | F2 | GAD13* | M2 | GAD6* | R2 | GAD1* |
| B9 | GBUSCLK | F3 | VCC | M3 | GND | R3 | LCLK |
| B10 | GSP2* | F13 | GND | M13 | LAD31 | R4 | GBCYC* |
| B11 | GSP3* | F14 | LAD12 | M14 | LAD28 | R5 | LBR* |
| B12 | BUSCLKIN | F15 | LAD14 | M15 | LAD24 | R6 | HALT* |
| B13 | GAD31* | G1 | GAD11* | N1 | GACK* | R7 | BERR* |
| B14 | LAD2 | G2 | GAD12* | N2 | spare | R8 | BG* |
| B15 | LAD4 | G3 | GND | N3 | GSP1* | R9 | DS* |
| C1 | GRQST* | G13 | VCC | N4 | GAD3* | R10 | FB* |
| C2 | GAD16* | G14 | LAD13 | N5 | CPUCLK | R11 | SIZ1 |
| C3 | GDRQ* | G15 | LAD15 | N6 | GND | R12 | ASIN* |
| C4 | VCC | H1 | GAD10* | N7 | BGACK* | R13 | DSACK0* |
| C5 | GND | H2 | GARB0* | N8 | BREQ* | R14 | PON |
| C6 | GAD21* | H3 | GND | N9 | VCC | R15 | LRESET* |

- Figure C-2 is the same pinout drawn as a bottom view, with an index mark at D4. `[p.137 / C-2]`
- Differences between C-1 and C-2 as printed: P11 is "AD*" in the list and "AS*" in the drawing; A13 and A14 lack the "*" in the drawing. `[p.136–137 / C-1–C-2]`
- **Our note:** the list has 8 VCC and 14 GND pins and 5 spares, while Table 3-1 says 10 × +5V. We count from the pinout.

---

## Appendix D: Glossary (selected definitions with design impact)
`[p.138–141 / D-1–D-4]`
- **Asserted / deasserted:** driven low / high for an active-low line. All NextBus signals except SID[3:0], PON and PUP are active-low.
- **Deadlock:** a local-bus master and a NextBus master try to transfer through the NBIC at the same time.
- **Driving edge:** the rising edge of MCLK*, the start of a NextBus cycle. **Sampling edge:** the falling edge of MCLK*, the 75% point of the cycle.
- **Period:** the 80 ns MCLK* cycle, 60 ns high and 20 ns low.
- **Parked:** a master has finished and released GRQST* before any other board asserted GRQST*; it may use the bus again without a new arbitration contest.
- **Open drain:** any driver may pull the line low; with none active it is pulled high by an external resistor. There is no active deassertion.
- **Slot:** four physical slots in the NeXT Computer; the CPU board is always in slot 0. **Slot ID:** software provides for 15 slot IDs, NeXT hardware for up to 8 concurrent IDs.
- **Slot space:** the upper 1/16 of the address space, divided into 16 pieces assigned to boards.
- **Start cycle:** the first period of a transaction, with GSTART* asserted; transfer mode and address are valid for that one MCLK*.
- **Burst:** more than one word, typically four. **Word:** 32 bits; halfword 16 bits; byte 8 bits.
- **Resource lock:** attention cycles used to lock resources on slave cards, typically with bus lock.
