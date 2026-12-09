# NextBus Specification: extracted facts

**Source:** *NextBus™ Specification*, NeXT, Inc., © 1990, Reorder Product #N6010 (PDF p.2). The file is 81 scanned pages.
**PDF:** [NeXTbus_Specification.pdf](https://archive.org/download/nextcomputers.org_NeXTFiles_Archive_20260528/NeXTfiles.20260528.zip/NeXTfiles%2FDocs%2FHardware%2FNeXTbus-NBIC%2FNeXTbus_Specification.pdf) (archive.org mirror of nextcomputers.org NeXTfiles, snapshot 2026-05-28)

**How to read the citations:** `[p.PDF / printed, Section]`. *PDF* is the page number a PDF viewer shows, and *printed* is the number printed on the page (for example 2-5 or B-1).

**Method:** the scan was read with Tesseract OCR. Every table in this file was then checked against the page image, and those are marked **(checked against scan)**. Body text is paraphrased from the OCR. Short direct quotes are in quotation marks. Figures that are only drawings are described, not redrawn. Look at the cited page for waveforms.

---

## Chapter 1: Overview

### Bus summary
- The NextBus is "a synchronous (12.5 MHz), multiplexed, multimaster bus that provides a strictly fair arbitration mechanism." `[p.13 / 1-1, Ch. 1 Overview]`
- Slots are addressed geographically. Arbitration is not daisy-chained, so the bus uses no switches or jumpers. `[p.13 / 1-1]`
- It has 51 active lines. `[p.13 / 1-1]`
- The NextBus is a superset of NuBus (IEEE Std 1196). It differs in three areas: clocks, data transfer rate, and electrical interface. `[p.13 / 1-1]`
- The basic cycle rate is 12.5 MHz, and bursts transfer at 25 MHz. That gives a peak of 100 MB/s, against 40 MB/s for NuBus. `[p.13 / 1-1]`
- Drivers and receivers are CMOS, which are low-power and need no external termination. NuBus uses TTL with high-current drivers and termination. This makes a single-chip interface (the NBIC, product N6011) possible. `[p.13 / 1-1]`
- The bus is synchronous: every transition and sample is referenced to a central clock. Transactions can last a variable number of clock periods. `[p.13 / 1-1]`
- The NeXT Computer takes up to four boards, with the NeXT CPU board in slot 0. The CPU board provides the bus clock and the timeout function. The address space supports 15 slot IDs, but the NeXT Computer supports only slots 0, 2, 4 and 6. `[p.13 / 1-1; Fig. 1-1 p.14 / 1-2]`

### Features (as listed)
`[p.14 / 1-2, "NextBus Features"]`
- The clock is cycled at 12.5 MHz.
- Arbitration takes 3 clocks.
- Store-and-forward write operations are supported.
- Each burst cycle transfers two words.
- The implementation is CMOS.
- Either the master or the slave can control the rate of a burst transfer.
- No external terminations are used.
- NeXT offers a single-chip interface, the NBIC.

### Board types
- Master/slave boards can act as bus master or slave, initiate transactions and arbitrate. Slave-only boards never act as master, and they "do not drive or receive NextBus arbitration lines." `[p.14–15 / 1-2–1-3, "NextBus Elements"; Fig. 1-2]`
- There are six signal classes: Utility, Control, Address/Data, Arbitration, Parity and Power. `[p.15 / 1-3, "Signal Classes"]`

### Address space
`[p.16 / 1-4, "Address Space"; Fig. 1-3]`
- The 32-bit address space is 4 GB, split into 16 sections of 256 MB.
- Each of the 15 valid slot IDs *s* gets 256 MB of **board address space** from `s0000000h` to `sFFFFFFFh`.
- The top 256 MB (`F0000000h`–`FFFFFFFFh`) is the **slot address space**, split into 16 pieces. Each board gets 16 MB there, from `Fs000000h` to `FsFFFFFFh`.

### Slot space ID and interrupt registers
`[p.16–17 / 1-4–1-5; Fig. 1-4 (checked against scan)]`

Six words at the top of each slot space (`sFFFFE8h`–`sFFFFFFh`) are reserved for board identification and interrupt control. Each item sits in byte lane 3 of its word:

| Offset in slot space | Contents |
|---|---|
| `FFFFFCh` | ID LSB |
| `FFFFF8h` | ID (byte 2) |
| `FFFFF4h` | ID (byte 1) |
| `FFFFF0h` | ID MSB |
| `FFFFECh` | MASK: bit 7 = M, read/write |
| `FFFFE8h` | INT: bit 7 = I, read-only |

- The 32-bit slot ID has two 16-bit fields. The upper 16 bits are the NeXT-issued manufacturer's code, and the lower 16 bits are the developer's board ID. The four ID bytes are spread across four words so that a byte-wide ROM can supply them. `[p.17 / 1-5]`
- The two interrupt words coordinate the shared INT* line between boards. `[p.17 / 1-5]`
- The rest of the 16 MB slot space can be controlled through the NBIC (see the NBIC Specification). `[p.17 / 1-5]`

### Clocks and data strobe
- All timing derives from BUSCLK, the 25 MHz system clock, including MCLK* and DSTB*. MCLK* is generated on each board and is not on the backplane. `[p.18 / 1-6, "Clocks and Data Strobe"]`
- MCLK* is the logical OR of BUSCLK and MCLKSEL*, which selects every other low phase of BUSCLK. MCLK* corresponds to NuBus CLK and times the control signals and single-word transfers. `[p.18 / 1-6; Fig. 1-5]`
- DSTB* is the timing reference for burst data. The sender drives it with the data, and the receiver captures data on its rising edge. DSTB* is the NAND of BUSCLK and an internal SendData signal, which means two words move in the current major cycle. `[p.18–19 / 1-6–1-7; Fig. 1-6]`

### General terminology
`[p.19–20 / 1-7–1-8, "General Terminology"]`
- An asterisk marks an active-low signal (`SIGNAL*`).
- **The AD bus is inverted.** The value 0 is driven as `FFFFFFFFh`, and 2³²−1 is driven as `00000000h`.
- Signals typically change on the **rising** edge of MCLK* (the *driving edge*) and are sampled on the **falling** edge (the *sample edge*).
- A **major bus cycle** is the 80 ns between driving edges. The sample edge falls at the 75% point.
- There are three cycle types:
  - **Start:** START* is asserted and ACK* is not. TM[1:0]* and AD[1:0]* give the transaction type.
  - **Acknowledge:** ACK* is asserted and START* is not. This is the last cycle.
  - **Attention:** both START* and ACK* are asserted. TM[1:0]* encode four types, two used for resource lock/unlock and two reserved.

### Example transfers
- **Single word** `[p.20 / 1-8]`
  1. The master arbitrates by asserting RQST* and putting its ID on ARB*.
  2. Once it owns the bus, it asserts START*, encodes the type and size on TM[1:0]* and AD[1:0]*, and puts the word address on AD[31:2]*.
  3. The slave returns data on AD and asserts ACK*.
- **Burst** `[p.20 / 1-8]`
  - The start cycle encodes a burst, and AD[6:2]* gives the burst size.
  - After the first two words, the master paces the transfer with DRQ* and the slave with TM0*. Data moves at 25 MHz, two words per major cycle.
  - DSTB* is a gated BUSCLK and must come from the same chip as AD[31:0]* to keep skew low. NeXT credits this skew limit for the 25 MHz rate.
  - The transfer runs while both DRQ* and TM0* are asserted, or until the burst size is reached.
  - The slave deasserts TM0* if it can't supply two words in the current cycle. The master deasserts DRQ* if it lacks room for four words. After DRQ* is deasserted, the slave may still send two more words.
  - The slave asserts ACK* after the final two words.

---

## Chapter 2: Signal description

### Signal list
`[p.21 / 2-1; Table 2-1 p.22 / 2-2]`. The bus carries 96 signals in six classes, plus Reserved and Ground lines.

| Class | Signal | Name | Lines |
|---|---|---|---|
| Utility | RESET* | Reset | 1 |
| | SID[3:0] | Slot ID | 4 |
| | INT* | Interrupt | 1 |
| | PON | Power On | 1 |
| | PUP | Power Up | 1 |
| Control | BUSCLK | 25 MHz clock | 1 |
| | MCLKSEL* | Major Clock Select | 1 |
| | START* | Start | 1 |
| | ACK* | Acknowledge | 1 |
| | TM[1:0]* | Transfer Mode | 2 |
| | DSTB* | Data Strobe | 1 |
| | DRQ* | Data Request | 1 |
| Arbitration | ARB[3:0]* | Arbitration Number | 4 |
| | RQST* | Bus Request | 1 |
| Address/Data | AD[31:0]* | Address/Data | 32 |
| Parity | SP[3:0]* | System Parity | 4 |
| | SPV* | System Parity Valid | 1 |
| Power | +5V | | 10 |
| | GND | | 14 |
| | +12V | | 4 |
| | −12V | | 4 |
| Reserved | RSVD[5:0] | Reserved | 6 |

*The OCR read BUSCLK's line count as "4". The Appendix D pinout (checked against the scan) shows one BUSCLK pin (A27), and the 10 VCC and 14 GND pins match this table.*

### Signal line determinacy
`[p.22–23 / 2-2–2-3; Fig. 2-1]`
- Each board's interface has high-value pull-ups on data and control lines. Fig. 2-1 (checked against scan) shows a 50 kΩ pull-up to +5 V on the CPU board's data/control lines. The open-drain arbitration lines have 220 Ω pull-ups on the backplane.
- Rules:
  - A signal driven in cycle *n* is determinate in cycle *n*.
  - A tristate line driven *deasserted* in cycle *n* and then released stays deasserted in *n+1*, held by the interface pull-ups.
  - A tristate line driven *asserted* and then released is **not** determinate until driven again, because the weak pull-ups may take several cycles.
  - An open-drain line asserted in *n* and released is guaranteed deasserted in *n+1*, thanks to the 220 Ω backplane pull-ups.

### Utility signals
- **RESET\***: open-drain and asynchronous to the clock, with a 470 Ω pull-up in the NeXT power supply. It resets all boards and is asserted at power-up. `[p.23 / 2-3]`
- **SID[3:0]**: the slot ID, binary-coded and used for arbitration. `[p.24 / 2-4 (checked against scan)]`

  | Slot | SID3 | SID2 | SID1 | SID0 |
  |---|---|---|---|---|
  | 0 | GND | GND | GND | GND |
  | 2 | GND | GND | +5V | GND |
  | 4 | GND | +5V | GND | GND |
  | 6 | GND | +5V | +5V | GND |

  The backplane pinout labels these pins SID28–SID31 (C29–C32, Appendix D). The spec doesn't state which of them is SID0. These are not active-low (see Glossary).
- **INT\***: wire-ORed to every board with no set protocol, so slave-only boards have an interrupt mechanism. It has a 220 Ω pull-up. `[p.24 / 2-4]`
- **PON** (Power On) `[p.24 / 2-4]`:
  - Active-high, asynchronous, open-drain, sinking 12 mA including its pull-up.
  - It is deasserted as the supply ramps, before +5 V reaches 2.0 V.
  - It asserts 0.1–0.5 s after +5 V stabilizes above the power-on threshold, held by a 470 Ω pull-up in the supply.
  - If +5 V dips below threshold for more than 10 µs, PON deasserts until 0.1–0.5 s after recovery. Dips shorter than 1.0 µs are ignored.
- **PUP** (Power Up) `[p.24 / 2-4]`:
  - An active-high input to the power supply, driven by the CPU board. The supply starts within 1.5 s of 2.4–5.0 V being applied, and keeps running while PUP stays above 2.2 V. Interruptions up to 1.0 ms are ignored. The supply shuts down only after PUP has been below 1.0 V for 1.0–100 ms.
  - Initial assertion is 2.4–3.0 V, drawing up to 50 mA, dropping to a 20 mA peak within 20 ms, and to at most 3 mA once the supply is running.
  - The input must never be dragged below −0.2 V or above 5.25 V.

### Address/data signals
- **AD[31:0]\***: multiplexed and bidirectional, carrying the address in the start cycle and then data. The bus is inverted (0 = `FFFFFFFFh`). AD1*/AD0* together with TM[1:0]* encode the transfer mode in the start cycle (Table 4-1). `[p.25 / 2-5]`

### Control signals
`[p.25–26 / 2-5–2-6]`
- **BUSCLK**: 25 MHz, directly timing bursts, and gated with MCLKSEL* for control and single transfers. Only the board nearest the backplane center (slot 0) drives it.
- **MCLKSEL\***: 12.5 MHz, ORed with BUSCLK to make the internal 12.5 MHz MCLK* at a 75% duty cycle. Only slot 0 drives it.
- **DSTB\***: during bursts, the sender (the master on writes, the slave on reads) gates BUSCLK to make it. The sender asserts DSTB* as it puts data on the bus, and the receiver captures on DSTB*'s rising edge.
- **START\***: asserted for one clock by the master at the start of a transaction, meaning AD carries a valid address. Together with ACK*, it starts an attention cycle.
- **ACK\***: asserted for one clock by the addressed slave to complete a transaction, except at the start of an attention cycle.
- **TM[1:0]\***
  - The master drives them in the start cycle to give the operation, and the slave drives them in the acknowledge cycle to give the status.
  - During a burst, TM0* is a handshake. On writes, the slave asserts it when it can sink four words. On reads, the slave asserts it when it puts data on AD.
  - The sink signal affects only following cycles, not the current one, and is assumed asserted at the start of every burst.
- **DRQ\***: on burst writes, the master asserts it when supplying two words in the current cycle. On burst reads, the master asserts it when it can sink four words. It affects only following cycles and is assumed asserted at the start.

### Arbitration signals
`[p.26 / 2-6]`
- **ARB[3:0]\***: open-drain, binary-coded IDs driven by contending masters. When the contest ends they hold the highest contender's ID. Pull-ups are 220 Ω on the backplane.
- **RQST\***: open-drain, asserted by masters that want the bus.

### Parity signals
`[p.26 / 2-6]`
- **SP[3:0]\***: odd parity per byte lane, meaning the count of asserted lines in the lane plus the parity bit is odd. SP3* covers AD[31:24]*, SP2* covers AD[23:16]*, SP1* covers AD[15:8]* and SP0* covers AD[7:0]*.
- **SPV\***: asserted when parity has been generated for the active byte lanes.

---

## Chapter 3: Arbitration

`[p.27 / 3-1; Fig. 3-1]`
- A board may assert RQST* only if RQST* is currently deasserted. Every requester puts its ID on ARB* and withdraws if it sees a higher ID. After **three clock cycles** the highest ID wins.
- If a transaction is in progress, the winner takes over after that transaction's acknowledge cycle, so arbitration overlaps transactions.
- The remaining requesters then contest again, until all have won. A board keeps RQST* asserted until it wins and asserts START*.
- Fairness: boards that requested together all win before any new board can join. A high ID can't starve lower IDs, but it does get lower average latency. `[p.28 / 3-2]`

### Bus ownership
`[p.28–29 / 3-2–3-3]`
- There is always a bus owner, except between reset and the first request. The owner stays owner, "parked", until someone else requests.
- **Owner responsibilities:**
  - START* must be determinate in every cycle, and ACK* determinate in the start cycle and between transactions. If either was asserted in cycle *n*, the owner must drive it in *n+1*.
  - In the start cycle, the master drives TM[1:0]*, START*, ACK*, DRQ*, AD[31:0]* and parity.
  - After the start cycle, AD is driven by the master for writes and by the responder for reads. The master does not drive ACK*, TM0* or TM1* after the start cycle. The responder may drive them in any later cycle and must drive them in the acknowledge cycle.
  - The owner deasserts DSTB* in the start cycle. Afterwards the master drives DSTB* on block writes and the slave on block reads. DSTB* must be deasserted before being released.
  - A parked or locking owner should drive AD[31:0]*, START*, ACK*, TM[1:0]*, SP*, SPV* and DRQ* to known levels between transactions. Weak pull-ups would otherwise leave CMOS inputs floating and dissipating power.

### Locking
`[p.29–30 / 3-3–3-4; Fig. 3-2]`
- **Bus locking:** the owner keeps asserting RQST* and keeps taking part in contests, so it keeps winning. NextBus requires bus and resource locking to be done together. Lock as briefly as possible.
- **Resource locking:** an attention-resource-lock cycle opens a locked sequence and an attention-null cycle closes it. Slaves with lockable resources watch for these, and a resource addressed in between stays locked to other masters until the attention-null. The overhead is two cycles.

### Parking and transfer of ownership
`[p.30–31 / 3-4–3-5]`
- **Parking:** while RQST* is deasserted, the owner may keep using the bus without contests. Once RQST* is asserted, the owner must not start another transaction. If another board asserts RQST* in the same cycle that a parked master asserts START*, the contest restarts on the cycle after the start cycle.
- **When ownership passes:**
  - If a transaction is in progress and the contest is done, the new owner takes over on the cycle after the acknowledge cycle.
  - If the owner was parked, the new owner takes over on the cycle after the contest.
  - If the acknowledge cycle comes before the contest is done, the new owner takes over on the cycle after the contest.
  - After an attention-null cycle with RQST* asserted, the new owner takes over on the cycle after the contest.
  - If a transaction completes and no one is requesting, the owner keeps the bus.

### Arbitration contest
`[p.31–33 / 3-5–3-7; Figs. 3-3, 3-4]`
- A contest starts when RQST* becomes asserted, or when a start or attention-null cycle completes while RQST* is asserted. It takes **three cycles**.
- ARB* and RQST* are driven and released after the **sample** edge of MCLK*, unlike other control signals.
- Edge-by-edge (D = driving/rising edge, S = sampling/falling edge):
  - **S(1):** if RQST* is not asserted, every would-be owner starts driving its ID on ARB[3:0]* and asserts RQST*.
  - **By S(4):** ARB settles to the highest ID.
  - The winner waits for the handover. On that cycle it must drive START* and ACK* to determinate states, and it must start a transaction within **255 cycles**.
  - The winner releases RQST* as it asserts START*, unless it is locking.
  - The winner stops driving ARB[3:0]* unless it is locking. The next contest among the remaining requesters starts at S(n).
- The arbitration mechanism: each board drives its ID open-drain on ARB[3:0]* and removes lower bits when it sees a higher code. Locally, the board has an ARB* signal (contending) and GRANT (ARB lines match its ID). `[p.33 / 3-7; Fig. 3-4]`

---

## Chapter 4: Transactions

### Transaction type and size
`[p.35 / 4-1; Table 4-1 (checked against scan)]`. The master drives TM[1:0]* and AD[1:0]* in the start cycle:

| TM1* | TM0* | AD1* | AD0* | Cycle |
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

(L/H are electrical levels; the lines are active-low.)

### Byte lanes
`[p.36 / 4-2; Fig. 4-1]`
- Transfers are **unjustified**: a byte always travels on its own lane, whatever the transfer size.
- Byte addresses 0 mod 4 use AD[7:0]*, 1 mod 4 use AD[15:8]*, 2 mod 4 use AD[23:16]*, and 3 mod 4 use AD[31:24]*.
- Halfword 0 is AD[15:0]* and halfword 1 is AD[31:16]*.

### Burst size
`[p.36 / 4-2; Table 4-2 (checked against scan)]`. The size is encoded on AD[6:2]* in the start cycle, and bursts are aligned to their size:

| AD6* | AD5* | AD4* | AD3* | AD2* | Words | Address alignment |
|---|---|---|---|---|---|---|
| X | X | X | X | H | — | illegal: 2-word bursts not supported |
| X | X | X | H | L | 4 | A[31:4] 0000 |
| X | X | H | L | L | 8 | A[31:5] 00000 |
| X | H | L | L | L | 16 | A[31:6] 000000 |
| H | L | L | L | L | 32 | A[31:7] 0000000 |

### Byte ordering
`[p.37–39 / 4-3–4-5; Figs. 4-2 to 4-5]`
- NextBus follows NuBus byte order and is **little-endian**: byte 0 is on AD[7:0]*. The 68030 CPU board is big-endian, with byte 0 on local bits 31:24.
- The NBIC does **byte mapping**: each 68030 byte connects to the matching NextBus byte lane, so 68030 local bits 7:0 (byte 3) go to NextBus lane 3 (bits 31:24). Bit order within a byte is unchanged. Every board with a big-endian internal bus must do this mapping.
- With byte mapping, byte data comes out right at every transfer size. Word data from a little-endian board appears byte-swapped to the 68030: `12345678h` reads as `78563412h`. Little-to-big-endian word exchange needs a mechanism that detects word accesses and swaps them.

### Parity
`[p.39–40 / 4-5–4-6]`
- Parity is optional cycle by cycle. SPV* must be driven whenever a device drives AD: asserted if it generates parity, deasserted if not.
- With SPV* asserted, SP3*…SP0* carry odd parity for the four byte lanes, with the same timing as AD.
- Byte and halfword transfers need parity only for the driven lanes. However, bus memories should be 32 bits wide and supply a full word, so with parity in use the memory generates all four bits and the master checks the lanes it stores.
- On a parity error:
  - In the address cycle, the slave must not respond.
  - In read data, the master completes the transaction and treats the data as corrupt.
  - In write data, the slave must acknowledge with error status.

### Attention cycles
`[p.40–41 / 4-6–4-7; Table 4-3 (checked against scan)]`. A single major cycle in which the master asserts both START* and ACK*. AD is ignored.

| TM1* | TM0* | Type |
|---|---|---|
| L | L | Attention-null |
| L | H | Reserved |
| H | L | Attention-resource-lock |
| H | H | Reserved |

- **Attention-null** restarts arbitration. A master that won the bus but transfers nothing, while someone else asserts RQST*, must issue one. It also ends a resource-locked sequence.
- **Attention-resource-lock** starts a bus-locked sequence: slaves lock any resource addressed until the attention-null.
- **Reserved** types: boards should restart arbitration without changing resource-lock state.

### Acknowledge cycle
`[p.41–42 / 4-7–4-8; Table 4-4]`. The last cycle of a transaction. The slave asserts ACK* and gives status on TM[1:0]*:

| TM1* | TM0* | Status |
|---|---|---|
| L | L | Bus transfer complete |
| L | H | Error |
| H | L | Bus timeout error |
| H | H | Try again later |

- **Complete:** normal end. If a burst ends with "complete" and no intermediate TM0* acknowledgements, the slave doesn't support bursts, no data moved, and it is **not** an error.
- **Error:** read data may be invalid, or the write may not have completed.
- **Bus timeout:** "If no acknowledge cycle occurs 256 clock cycles after a start cycle, the NeXT CPU board assumes the role of bus slave and generates an acknowledge cycle with a bus timeout error code."
- **Try again later:** the master should retry, and slaves shouldn't need many retries. It must not occur on any burst data cycle except the first, and is treated as an error if it does.

### Single-word transactions
`[p.42–44 / 4-8–4-10; Figs. 4-6, 4-7]`
- These are a start cycle followed by an acknowledge cycle. They carry bytes, halfwords or words, with the address on AD[31:2]*.
- **Read:**
  - D(1): the master asserts START*, drives the address on AD and the mode on TM.
  - S(1): bus modules sample AD and TM.
  - D(2): the master releases AD and TM and deasserts START*.
  - D(n): the slave drives data on AD and status on TM, and asserts ACK*.
  - S(n): the master samples.
  - D(n+1): the slave releases AD and TM, and the current or new owner drives ACK* determinate (this may be the next D(1)).
- **Write:**
  - D(1): as for a read.
  - D(2): the master drives the data and keeps it until ACK*. The slave may sample data in any cycle from after the start cycle through the acknowledge cycle.
  - D(n): the slave drives status and ACK*.
  - D(n+1): the slave releases TM, the master releases AD, and the owner drives ACK* determinate.
- **Event transaction:** a write used to post an interrupt.
  - The address selects a word, halfword 0 or byte 0, the data has AD0* asserted, and the other driven AD lines are all asserted or all deasserted.
  - Any master can interrupt a board by writing to a location that board defines. The spec doesn't define the monitoring method or the response. `[p.44–45 / 4-10–4-11]`

### Burst transactions
`[p.45 / 4-11]`
- A burst is a start cycle, several data cycles to sequential addresses, and an acknowledge cycle. Two words move per major cycle, so one word every 40 ns.
- Sizes are 4, 8, 16 or 32 words, chosen by the master in the start cycle, and words only.
- Any encoding of AD[6:2]* other than those in Table 4-2 gives an indeterminate slave response.
- The data source asserts DSTB*, and its rising edge samples the data. The acknowledge may come in the cycle after the last two words or later. In single-word transactions, the acknowledge can coincide with the data.

### Flow control
`[p.45–46 / 4-11–4-12; Fig. 4-8]`

| | Master (DRQ*) | Slave (TM0*) |
|---|---|---|
| Read | sink ready | source ready |
| Write | source ready | sink ready |

- The sink signal affects the following cycles, not the current one. Every board must accept at least two words as sink, so the sink signal is assumed asserted in the start cycle, and two words always transfer at the start of a burst. If the sink then deasserts, the source waits.

### Burst read, 4 words
`[p.46–48 / 4-12–4-14; Fig. 4-9]`
- **D1:** the master drives the address, TM and START*, asserts DRQ* (it can take four words), and deasserts ACK* and DSTB*.
- **S1:** potential slaves sample.
- **D2:** the master releases the address, ACK* and TM, deasserts START*, and waits for an intermediate acknowledge.
- **Dn:** the slave keeps TM1* and ACK* deasserted, drives data, asserts TM0*, and generates DSTB* from BUSCLK. The master keeps DRQ* asserted.
- **Sn:** the master samples TM and ACK*.
- **Dn+1:** the slave drives the last two words with DSTB* and keeps TM0* asserted. The master deasserts DRQ* (only two more words).
- **Dn+2:** the slave asserts ACK* with status. **Sn+2:** the master samples it.
- **Dn+3:** the slave releases AD, ACK*, TM and DSTB*. The master releases START* and DRQ*. The owner drives START* and ACK* determinate.
- Fig. 4-10 shows a slave throttling a read to two words at a time with TM0*. `[p.48 / 4-14]`

### Burst write, 4 words
`[p.48–50 / 4-14–4-16; Fig. 4-11]`
- **D1:** the master drives the address, TM and START*, and deasserts ACK* and DSTB*.
- **S1:** potential slaves sample.
- **D2:**
  - The master releases ACK* and TM, drives the data with DSTB* (from BUSCLK), asserts DRQ* (two words available) and deasserts START*.
  - The slave asserts TM0* and keeps TM1* and ACK* deasserted (it can sink four).
- **S2:** the master samples TM and ACK*.
- **D3:** the master drives the next two words with DSTB* and keeps DRQ* asserted. The slave deasserts TM0* (only two more words).
- **D4:** the master releases AD and DSTB*.
- **Dn:** the slave drives status and ACK*. **Sn:** the master samples it.
- **Dn+1:** the slave releases TM and ACK*, and the owner drives START*, ACK* and DSTB* determinate.
- Fig. 4-12 shows master flow control by deasserting DRQ* between transfers. `[p.50 / 4-16]`

### Early termination and read-modify-write
`[p.50 / 4-16]`
- A slave that can't burst acknowledges with no intermediate data cycles. The one word moved is ignored, and this is not an error.
- A slave that hits an error mid-burst ends with an acknowledge carrying error status, and the data isn't guaranteed.
- Read-modify-write is a read followed by a write while the bus is locked.

---

## Chapter 5: Board physical design

### Board
`[p.51 / 5-1, "Board Specification"; Figs. 5-1, 5-2 p.52–53]`
- The board is 10.840 in (275.33 mm) high by 10.637 in (270.17 mm) long.
- Thickness is 0.062 in (1.57 mm) nominal and 0.079 in (2.00 mm) maximum. Warpage must not exceed 0.050 in (1.27 mm).
- The NBIC must sit **within ½ inch of the Euro-DIN connector**, oriented as in Fig. 5-1, "for proper electrical termination of the NextBus."
- Components go in the unshaded area of Fig. 5-1 and can't extend past the edges (except rear connectors).
- Component height is at most 0.85 in (21.59 mm). Nothing may extend more than 0.15 in (3.81 mm) beyond the solder side.
- The CPU board has a stiffener. Boards with similar component counts may need one.
- Fig. 5-1 dimensions read from the scan include: 10.643 [270.33], 10.463 [265.76], 10.100 [256.54], 5.250 [133.35], 3.700 [93.98] (NBIC location), and a card-guide clearance area of 0.200 [5.08], ×2. Check against the drawing before using any of these.

### Airflow, heat and environment
`[p.53–54 / 5-3–5-4; Table 5-1]`
- Air flows top to bottom, averaging about 50 ft/min. Developers should measure their own.
- Boards should not dissipate more than **25 W**.
- The machine is tested at an external 0–40 °C. Table 5-1 values assume 50 °C inside at 40 °C outside.

| Parameter | Operating | Non-operating |
|---|---|---|
| Temperature | 0 °C to 50 °C (32–122 °F) | −20 °C to +60 °C (−4–140 °F) |
| Humidity (24 h) | 10–95% RH at 50 °C | 90% RH at 60 °C |
| Altitude (at 45 °C) | to 15,000 ft (4.6 km) | to 50,000 ft (15.3 km) |

### Connector
`[p.54–55 / 5-4–5-5; Fig. 5-3]`
- All boards must use a **96-pin Euro-DIN** connector (rows A, B and C, positions 1–32, 0.100 in [2.54 mm] pitch). It must sit parallel to the board within 0.020 in (0.50 mm).
- NeXT uses **AMP 531797-1**.

### Connector plate
`[p.56–58 / 5-6–5-8; Figs. 5-4 to 5-6]`
- The plate carries a removal keyhole for the NeXT hex tool.
- Material: cold-rolled steel AISI 1010, 0.048 in (1.22 mm) thick, with a bright nickel finish of at least 0.0003 in over at least 0.0001 in copper flash. Maximum burr is 0.003 in. The tabs are M3×0.5 (tapped or PEM).
- Label color is "NeXT black", Hunterlab L* = 27.8, a* = −0.25, b* = −1.39, with gloss 13° ± 3° (OCR).
- With no external connectors, the plate fixes to the board with three tabs. Otherwise it fixes to the connectors, or to both.
- **The Fig. 5-4 and 5-6 drawings are superseded by the Development Kit errata** (see `nextbus-development-kit.md`).

### NBIC physical specification
`[p.58–60 / 5-8–5-10; Figs. 5-7, 5-8; Table 5-2]`
- The NBIC package is a 144-position grid (rows A–R, columns 1–15) at 0.100 in pitch. The "G" prefix in Table 5-2 marks a NextBus (global) signal.
- The pin assignments in Table 5-2 are poorly reproduced by OCR. Use the NBIC Specification's Appendix C pinout instead (see `nbic-specification.md`).

---

## Appendix A: NextBus vs NuBus

`[p.61–62 / A-1–A-2]`

| NextBus | NuBus |
|---|---|
| Burst at 25 MHz, 100 MB/s peak | Burst at 10 MHz, 40 MB/s peak |
| Single-chip CMOS implementation | Multi-chip, bipolar bus interface |
| Source series termination | External termination |
| Master and slave flow control | Slave flow control |
| Store-and-forward write | NuBus write only |
| Three system clock signals | One system clock signal |
| Three-clock arbitration | Two-clock arbitration |
| One parity bit per byte | One parity bit per word |

- NuBus CLK is 10 MHz at 75/25. NextBus BUSCLK is 25 MHz at 50/50, with MCLK* (75/25) and DSTB* derived from it.
- NuBus arbitration takes two 100 ns cycles. NextBus takes three 80 ns cycles, and the extra cycle lets the backplane pull-ups settle. ARB* and RQST* are driven off the MCLK* sample edge, and RQST* must be determinate in every cycle.
- Bursts: NuBus does 2, 4, 8 and 16 words, NextBus 4, 8, 16 and 32. DSTB* is sourced with the data, so clock skew is insignificant.
- NextBus uses impedance-controlled drivers and receivers instead of termination.
- Store-and-forward writes come from the NBIC, not the bus itself. The master doesn't wait for the acknowledge, which allows more than twice NuBus speed.

---

## Appendix B: Electrical specifications

### Logic levels
`[p.63 / B-1; Table B-1]`
- All NextBus signals are active-low (SID, PON and PUP are exceptions; see Glossary, p.77).

| Logical state | Electrical level |
|---|---|
| High (deasserted) | > 2.0 V at the receiver |
| Low (asserted) | < 0.8 V at the receiver |

### Line types
`[p.63 / B-1]`
- **Clock:** BUSCLK, MCLKSEL*, DSTB*
- **Control:** START*, ACK*, TMx*
- **Address/Data:** AD[31:0]*, SP[3:0]*, SPV*
- **Open drain:** RESET*, RQST*, ARB[3:0]*, INT*
- **Power control:** PON

### Line drive
`[p.64 / B-2; Table B-2 (checked against scan)]`

| Line type | Driver impedance (±30%) | DC drive I<sub>OL</sub> & I<sub>OH</sub> | AC load C<sub>L</sub> max | Input leakage | Hysteresis |
|---|---|---|---|---|---|
| Clock | 30 Ω | 6 mA | 20 pF | ±10 µA | none |
| Address/Data and Control | 30 Ω | 6 mA | 20 pF | ±10 µA | 400 mV |
| Open collector | 15 Ω | 24 mA (I<sub>OL</sub> only) | 20 pF | ±10 µA | 400 mV |

The 20 pF load includes the package, trace and connector. `[p.63 / B-1]`

### Supply voltages
`[p.64 / B-2; Table B-3]`

| Supply | Minimum | Maximum |
|---|---|---|
| +5 V | 4.90 V | 5.20 V |
| +12 V | 11.50 V | 12.80 V |
| −12 V | −12.90 V | −11.40 V |

### Power budget
`[p.64 / B-2; Table B-4]`. "NextBus boards should not draw more than 25 watts of power."

| Rail | Current | Power |
|---|---|---|
| +5 V | 4 A | 20 W |
| +12 V | 0.200 A | 2.4 W |
| −12 V | 0.200 A | 2.4 W |
| **Total** | | **24.8 W** |

### EMI guidelines
`[p.65–66 / B-3–B-4]`
- The board developer is responsible for FCC certification.
- **Without external I/O:**
  - Use at least 4 layers, with power and ground on two of them.
  - Buffer fast signals and separate them from slow logic.
  - Follow the NBIC placement (Fig. 5-1) so bus signals are buffered near the connector, and limit drive to one LS load and at most 20 pF.
  - Keep oscillators and other fast parts away from the bus connector and the connector plate.
  - Decouple well and filter power.
- **With external I/O:**
  - Filter every I/O and power line at the connector (RC/LC networks or common-mode chokes).
  - Limit spectrum, "especially video", to reduce harmonics from fast edges.
  - Use well-plated shielded connectors (for example tin-plated steel DB) bonded to the plate.
  - Shield every external cable, bonding the braid all the way around.
  - Keep cables short and don't bundle fast and slow lines together.
  - Test the whole system: computer, board, internal cables, external cables and peripherals.

### Product safety
`[p.66–67 / B-4–B-5]`
- The machine is UL/CSA approved with one CPU board and three dummy boards, so every NextBus board needs UL/CSA listing as a component subassembly.
- Guidelines:
  - Stay within connector power ratings and use agency-approved components.
  - PCB material must be 94V-0 or better, wire UL/CSA listed and flame-rated "VW-0" (as printed), and plastics 94V-2 or better.
  - Secure wiring and protect it from chafing.
  - Connectors must not create a hazard if plugged in reversed or into the wrong place.
  - Avoid soldering, or secure the joint mechanically first, with no tack soldering.
  - Ship installation instructions.
  - Additional rules apply to high-voltage boards.

---

## Appendix C: Timing

### Basic timing (control and single-word data; not burst data)
`[p.69 / C-1; Fig. C-1 (checked against scan)]`
- BUSCLK has a 40 ns period with a 50/50 to 60/40 duty cycle. MCLKSEL* gates every other clock to form MCLK* at half the frequency.

| Parameter | Value |
|---|---|
| T<sub>on</sub> (driving edge to valid at driver) | 30 ns max |
| T<sub>off</sub> | 20 ns max |
| T<sub>setup</sub> (at receiver, before sample edge) | 20 ns min |
| T<sub>hold</sub> | 10 ns min |

### Arbitration timing
`[p.70–71 / C-2–C-3; Fig. C-2 (checked against scan)]`
- The contest runs from an MCLK* sample edge to the same edge three periods later. It begins on the sample edge just before RQST* asserts, or if RQST* is already asserted, on the sample edge of the start cycle. If RQST* and START* go active in the same cycle, the contest restarts at the sample edge of the start cycle.
- The worst case is the current master at `1XXX` with contenders `001X` and `0101`.
- Worked example: boards #2 (0010) and #5 (0101) contend after a start cycle by #8 (1000).
  1. #8 releases ARB3*, and the bus briefly reads 0111.
  2. #2 drops ARB1* on seeing ARB2*, while #5 drops ARB0* on seeing ARB1*.
  3. #5 then re-asserts ARB0*, and the contest is complete.

| Parameter | Description | Min | Max |
|---|---|---|---|
| T<sub>off</sub> | Turn-off time | — | 30 ns |
| T<sub>en</sub> | Arbitration enable time | — | 30 ns |
| T<sub>ds</sub> | Arbitration disable time | — | 30 ns |
| T<sub>r</sub> | Bus rise time | — | 30 ns |
| T<sub>f</sub> | Bus fall time | — | 15 ns |
| T<sub>su</sub> | Arbitration sleep time | 30 ns | — |

### Burst transfer timing
`[p.71–72 / C-3–C-4; Figs. C-3, C-4 (checked against scan)]`
- Data words are enabled and clocked in pairs. The source makes DSTB* to minimize data-to-clock skew.

| Parameter | Value (ns) |
|---|---|
| TD<sub>valid</sub> (driver: data valid relative to DSTB*) | 10 |
| TD<sub>hold</sub> (driver) | 10 |
| TR<sub>setup</sub> (receiver, to DSTB* rising) | 5 |
| TR<sub>hold</sub> (receiver) | 5 |

### Clock transmission
`[p.73 / C-5; Fig. C-5]`
- The board nearest the backplane center drives BUSCLK and MCLKSEL*. CMOS drivers without terminators can't deliver a symmetric clock, so the recovered clock is 50/50 to 60/40 (high/low). The asymmetry comes from the TTL threshold (about 1.4 V) against the swing (centered around 2.0–2.5 V).
- Sample delivery and recovery:
  - A **20 Ω** source resistor within 2 inches of the driver raises its output impedance toward the backplane's.
  - A **150 Ω** input resistor within 0.5 inch of the receiver forms an RC with the pin capacitance to filter reflections.
- DSTB* is an inverted, gated copy of BUSCLK, driven like BUSCLK. The inversion corrects the transmission duty-cycle distortion.

---

## Appendix D: Backplane pinout

`[p.75 / D-1 (checked against scan)]`. † marks a 220 Ω pull-up resistor.

| Pin | Signal | Pin | Signal | Pin | Signal |
|---|---|---|---|---|---|
| A1 | +12V | B1 | AD0* | C1 | −12V |
| A2 | +12V | B2 | AD1* | C2 | −12V |
| A3 | +12V | B3 | AD2* | C3 | −12V |
| A4 | +12V | B4 | AD3* | C4 | −12V |
| A5 | SP0* | B5 | AD4* | C5 | GND |
| A6 | SP1* | B6 | AD5* | C6 | GND |
| A7 | Reserved | B7 | AD6* | C7 | VCC |
| A8 | ACK* | B8 | AD7* | C8 | GND |
| A9 | TM0* | B9 | AD8* | C9 | VCC |
| A10† | INT* | B10 | AD9* | C10 | GND |
| A11 | MCLKSEL* | B11 | AD10* | C11 | VCC |
| A12† | ARB0* | B12 | AD11* | C12 | GND |
| A13† | ARB1* | B13 | AD12* | C13 | VCC |
| A14† | ARB2* | B14 | AD13* | C14 | GND |
| A15† | ARB3* | B15 | AD14* | C15 | VCC |
| A16† | RQST* | B16 | AD15* | C16 | GND |
| A17† | Reserved | B17 | AD16* | C17 | VCC |
| A18 | TM1* | B18 | AD17* | C18 | GND |
| A19 | DRQ* | B19 | AD18* | C19 | VCC |
| A20 | SPV* | B20 | AD19* | C20 | GND |
| A21 | Reserved | B21 | AD20* | C21 | VCC |
| A22 | DSTB* | B22 | AD21* | C22 | GND |
| A23 | RESET* | B23 | AD22* | C23 | VCC |
| A24 | Reserved | B24 | AD23* | C24 | GND |
| A25 | START* | B25 | AD24* | C25 | GND |
| A26 | Reserved | B26 | AD25* | C26 | VCC |
| A27 | BUSCLK | B27 | AD26* | C27 | GND |
| A28 | SP2* | B28 | AD27* | C28 | GND |
| A29 | SP3* | B29 | AD28* | C29 | SID28 |
| A30 | Reserved | B30 | AD29* | C30 | SID29 |
| A31 | PON | B31 | AD30* | C31 | SID30 |
| A32 | PUP | B32 | AD31* | C32 | SID31 |

---

## Appendix E: Glossary (selected definitions with design impact)

`[p.77–79 / E-1–E-3]`
- **Arbitration contest:** three bus cycles (120 ns), and it can overlap transactions.
- **Asserted/deasserted:** all NextBus signals are active-low **except SID[3:0], PON and PUP**.
- **Cycle:** one MCLK* period, which is two BUSCLK periods.
- **Period:** "The 80 ns cycle of MCLK*, consisting of a 60 ns high state and a 20 ns low state."
- **Driving edge:** the rising edge of MCLK*, at the start of the cycle. **Sampling edge:** the falling edge, at the 75% point.
- **Parked:** the last owner, after releasing RQST* and before anyone else asserts it, can use the bus without a contest.
- **Slot ID:** "Software provides for 15 slot ID numbers, and NeXT hardware up to 8 concurrent IDs."
- **Slot space:** the upper 1/16 of the address space, divided into 16 pieces, one per board.
- **Sink / source:** the sink receives data (the slave on writes, the master on reads), and the source sends it.
- **Start cycle:** one MCLK* long, with both transfer mode and address valid.
- **Word:** 32 bits. A halfword is 16 bits and a byte 8 bits.
