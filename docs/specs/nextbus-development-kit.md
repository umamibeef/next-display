# NeXTbus Development Kit Installation Guide: extracted facts

**Source:** *NeXTbus Development Kit Installation Guide*, NeXT, Inc., © 1991, Reorder Product #N6024 (PDF p.2). The file is 20 scanned pages.
**PDF:** [NeXTbus Development Kit.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNeXTbus%20Development%20Kit.pdf) (archive.org mirror of nextcomputers.org NeXTfiles, snapshot 2026-05-28)

**How to read the citations:** `[p.PDF / printed, Section]`. *PDF* is the page number a PDF viewer shows, and *printed* is the number printed on the page (for example A-2).

**Method:** the scan was read with Tesseract OCR. Every table and the errata timing values were checked against the page image and are marked **(checked against scan)**. Body text is paraphrased. Short direct quotes are in quotation marks. Notes marked **Our note** are our own inferences and are not from the source.

**Why this file matters:** Appendix A lists hard design limits of the NeXT system and corrects both the [NextBus Specification](nextbus-specification.md) and the [NBIC Specification](nbic-specification.md). Where they differ, the errata win.

---

## Chapter 1: NeXTbus Development Kit

- The guide covers the kit contents and installing an NBIC on the NeXTcube **68030** CPU board. "Note: You do not need to install the NBIC on NeXTcube 68040-based CPU boards." `[p.4 / 1-1]`
- Kit contents: `[p.4 / 1-1]`
  - The NeXTbus Specification (part N6010).
  - The NeXTbus Interface Chip Specification (printed as part N6007; the NBIC spec itself carries N6011).
  - A floppy disk with the BusProbe application.
  - A wrist grounding strap and two NBIC chips.
  - A prototype board with labeled holes for an NBIC and a 96-pin Euro-DIN connector.
- You also need NeXT Software Release 2 Extended and the NeXT Developer's Library (N6007B). `[p.4 / 1-1]`
- *Writing Loadable Kernel Servers for the NeXT Computer* (in the Developer's Library) has what you need to write a driver for your board. The prototype board ships with its own prototype schematic. `[p.5 / 1-2, "Using the NeXTbus Development Kit"]`

## Chapter 2: NBIC installation (68030 CPU board only)
- Not needed on a 68040 CPU board or upgrade board. `[p.6 / 2-1]`
- Tools: the NeXT hex wrench, or an ordinary 3 mm ball-tipped hex wrench. `[p.6 / 2-1]`
- Precautions: use the wrist strap (antistatic mat in dry climates); don't scratch the cube, rest it on its sides, or jar it (hard disk); reconnect anything you unplug; don't remove the fan connector. The whole job takes under twenty minutes. `[p.7 / 2-2]`
- Steps: open the cube (power down, unplug, remove the rear panel's captive screws, leave the coiled fan cable connected); pull the CPU board out about three inches with the wrench in the notch or by the connector plate (it is firmly plugged into a connector at the front); disconnect the optical ribbon cable (the narrower one) and the hard disk ribbon cable; slide the board out holding it by its edges. `[p.7–11 / 2-2–2-6]`
- The NBIC goes into a standard 144-pin PGA socket on the CPU board. Align the socket index hole with the NBIC's index pin and the locator bump on top of the chip, then press straight down ("you may have to use a lot of force"). `[p.12–13 / 2-7–2-8]`
- Reassembly: reconnect cables with the board three-quarters of the way in; tighten rear panel screws on opposite corners. `[p.13 / 2-8]`

---

## Appendix A: Design limitations and specification errata
The appendix is for engineers using the NBIC and designing NeXTbus boards. It corrects the NBIC Specification (N6011) and the NeXTbus Specification (N6010). `[p.14 / A-1]`

### Design constraints
"These constraints will not change with future revisions of the NBIC." `[p.14 / A-1]`

1. **The CPU board is not a NeXTbus slave.** "The NeXT CPU board cannot function as a NeXTbus slave. Attempts to access the CPU from a NeXTbus master board may result in a system failure. Do not address the NeXT CPU board as a NeXTbus slave." `[p.14 / A-1]`
   - **Our note:** our card can't fetch from host RAM. The host must push all data (commands, textures, pixels) to the card.
2. **PON is noisy.** PON from the backplane "may be noisy and may have several low-to-high transitions before it finally asserts." If the local bus is driven on the first transition, a wrong board ID may be latched into the NBIC. "Do not drive the local bus until the second low-to-high PON transition." `[p.14 / A-1]`
   - The figure shows PON against a 0–6 V scale over 0–1.2 ms. `[p.14 / A-1, figure]`
   - **Our note:** the FPGA clone should debounce PON and latch the slot ID on a stable PON, not the first edge.
3. **No non-store-and-forward burst writes with multiple masters.** With more than one NBIC-based NeXTbus master, all burst writes must be store-and-forward. `[p.15 / A-2]`
4. **Own-register timeout.** In a multi-master system with store-and-forward enabled, reading your own ID register, or accessing your own Interrupt or Interrupt Mask register, can time out. Either don't access them, or retry until the transaction terminates properly. `[p.15 / A-2]`
5. **The s200CXXXh hole.** Due to an MC68030/68040 limitation, one 4 KB range in each slot's board address space is intercepted by the CPU and can't be used; writing to it can cause errors. The range is s200CXXXh, where s is an even slot number (2, 4 or 6) and XXX is anything. `[p.15 / A-2]`
   - Workaround: avoid the range, or address the board in the next higher slot space ((s+1)XXXXXXXh), for example slot 5 for a board in slot 4. To do this, set bit 28 of the NBIC Control register (IGNSID0) to 1, so the board accepts both its own and the next higher slot's addresses. `[p.15 / A-2]`
   - **Our note:** our clone must implement IGNSID0 so the driver can use the odd slot's space for the framebuffer.

### NeXTbus Specification errata: mechanical
- Figures 5-4 and 5-6 below replace the figures of the same numbers in the NeXTbus Specification. `[p.15 / A-2]`

**Figure 5-4, Connector Plate Specification Drawing** `[p.16 / A-3]` **(checked against scan; values in inches [mm])**
- Material: cold rolled steel AISI 1010, .048" (1.22 mm) thick.
- Finish: bright nickel plate .0003" (.008 mm) min over .0001" (.003 mm) min copper flash plate.
- Maximum allowable burr: .003" (.08 mm).
- Mounting holes: pierce (from near side) and tap M3x0.5, or install M3x0.5 PEM, far side.
- Dimensions shown: overall height 11.340 [288.04]; hole spacing 9.700 [246.38] and 4.850 [123.19]; 9.800 [248.92] (2x); .847 [21.51]; width 1.140 [28.96] and .960 [24.38]; .770 [19.56]; .260 [6.60] (2x); .090 [2.29] (2x) and .090 [2.29] R (4x); flange .048 [1.22] with .015 [0.38] R (2x) and .261 [6.63] (3x).
- View B (tabs optional, 3x): .303 [7.70], .450 [11.43], .125 [3.18], .250 [6.35].
- View A: .105 ±.003 [2.67 ±0.08], .092 [2.34], .192 [4.88], .480 [12.19], .078 [1.98] R, .052 [1.33] R.

**Figure 5-6, Connector Plate Assembled on a Board** `[p.17 / A-4]` (OCR of a drawing; check the page)
- Shows the plate on the board with the allowable connector cutout area. Readable dimensions: 10.290 [261.37], .770 [19.56], .185 [4.70], .525 [13.34], .040 [1.02].

### NBIC Specification errata
- **Three-master local bus arbitration** (NBIC spec p.5-5): there is at least a one-clock delay between assertion of LBR* and LBG. `[p.17 / A-4]`
- **Burst read by local master NBIC** (NBIC spec p.6-9), replacement Clock 2 text: "During the first phase of clock 2, values on the LAD, R/W*, and SIZ[1:0] lines become valid. *During the second phase, the NBIC asserts the BREQ* signal, indicating a burst operation. The NBIC also asserts AS* and DS*.* When AS* is asserted, it latches address, transaction type, and size information into the local bus slave. DS* is asserted to inform the local bus slave that it can place data on the bus at any time. Both AS* and DS* remain asserted for the entire transaction." (italics = changed text) `[p.18 / A-5]`
- **Local arbitration signals:** to stay stable through a local bus transaction, EXSEL must be latched by AS*, like any address bit. During store-and-forward transactions, EXSEL (printed "EXCEL") is not valid during the write transfer. See also LBG/EXSEL on NBIC spec p.3-7. `[p.18 / A-5]`

### NBIC timing parameter errata
"This section contains replacement NBIC timing parameter values. New values are italicized." In the tables below, new (italic) values are in **bold**. Values are in ns. `[p.18 / A-5]`

**Clock inputs** `[p.18 / A-5]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T4 | CPUCLK high pulse width | 17 | 20 | **150** |
| T5 | CPUCLK low pulse width | 17 | 20 | **150** |
| T6 | CPUCLK period | 36 | 40 | **300** |
| T7 | LCLK high pulse width | 26 | 30 | **150** |
| T8 | LCLK low pulse width | 26 | 30 | **150** |
| T9 | LCLK period | 55 | 60 | **300** |

- **Our note:** the maximum clock periods drop from 1000 ns to 300 ns, so LCLK and CPUCLK must be at least about 3.3 MHz.

**Local slave timing** `[p.19 / A-6]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T10 | ASIN* to falling edge of CLK setup | **10** | - | - |
| T11 | Address, R/W*, SIZ0, SIZ1 setup to ASIN* falling | **10** | - | - |
| T13 | LAD write data setup to falling CLK | **5** | - | - |
| T14 | GBCYC*, NCS*, BREQ*, RMC* setup to rising CLK (printed "BGBCYC*") | **15** | - | - |
| T21 | GMASTER* deasserted from rising edge of CLK | - | 20 | **30** |
| T23 | LAD read data valid from rising CLK | - | - | **10** |
| T26 | BACK* asserted from rising CLK | - | 20 | **30** |
| T27 | BACK* deasserted from rising CLK | - | - | **30** |
| T30 | LAD read data from rising CLK | - | 33 | **40** |

**Local master timing** `[p.19 / A-6]` **(checked against scan)**

| Param | Description | Min | Typ | Max |
|---|---|---|---|---|
| T56 | DSACKx, BERR*, HALT* setup to falling LCLK to guarantee NBIC response | **10** | - | - |
| T57 | STERM*, BACK* setup to rising LCLK | **15** | - | - |
| T58 | STERM* hold from rising LCLK | **10** | - | - |
| T62 | FB*, AD (write data), R/W*, SIZx, RMC* invalid from rising LCLK | - | - | **7** |
| T64 | LAD read data setup to falling LCLK | **25** | - | - |
| T65 | LAD read data hold from falling LCLK | **10** | - | - |
| T66 | LAD burst write data change from falling LCLK | 15 | - | **45** |
| T69 | LAD read data setup to falling LCLK | **10** | - | - |
| T70 | LAD read data hold from falling LCLK | **10** | - | - |

- For T56 and T62 the new value is printed at the end of the description line ("response*10*", "LCLK*7*"); we placed each in the column it used in the NBIC Specification's Appendix B (Min for T56, Max for T62). That column choice is our reading. `[p.19 / A-6]`
- Parameters not listed here keep the values in the NBIC Specification, Appendix B.
