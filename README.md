# next-display

**Status:** draft scope, nothing built yet.

An FPGA-based NeXTBus card for the 68040 NeXTcube. It adds full-color output over HDMI and, in a later phase, 3D acceleration. The card leaves the built-in MegaPixel/monochrome video as it is.

## Goals

1. **Color over HDMI.** Show a 24-bit color NeXTSTEP desktop on a modern HDMI monitor.
2. **Works with stock NeXTSTEP 3.x.** The card should need no changes to the 68k operating system for the first milestone.
3. **3D acceleration.** Add a hardware rasterizer that applications can use.
4. **FPGA does the work.** Keep as much as possible in one FPGA/SoC, so the card is easy to revise.

## Why NeXTdimension compatibility comes first

The 68k NeXTSTEP has no plug-in framebuffer driver model. DriverKit display drivers exist only for Intel and other non-68k ports. The only color framebuffer the 68k Window Server can drive in a Cube is the NeXTdimension (ND). So the shortest path to color under stock NeXTSTEP is a card that looks like an ND to the host.

The ND is a NeXTBus card with an Intel i860 at 33 MHz, 8 to 64 MB of RAM, and 4 MB of VRAM. Its framebuffer is 1120×832 with 24-bit color plus an 8-bit alpha channel. NeXTSTEP loads its own i860 kernel onto the card and talks to it through shared memory. Real ND cards are rare, and their video output is DB13W3 RGB.

## Drivers

The 68k Window Server loads its screen drivers as plug-ins. NeXT's own notes say the NeXTdimension driver is split in two. One part is a bundle the Window Server loads, `/usr/lib/NextStep/Displays/NeXTdimension.psdvr`. The other part is code loaded onto the i860 by the `NDserver` process. A Mach loadable driver in the host kernel ties the two together. ([NeXTanswers 2645](https://www.nextop.de/NeXTAnswers/2645.html))

So a new card can have its own `.psdvr` driver. Screens are listed by NeXTbus slot in NetInfo under `/localconfig/screens` ([WindowServer release notes](https://www.nextop.de/NeXTstep_3.3_Developer_Documentation/ReleaseNotes/WindowServer.htmld/index.html)). The kernel side, a loadable kernel server for a NeXTbus board, is documented in the 3.3 developer docs (see References). I haven't yet found NeXT's documentation for the `.psdvr` interface itself. If it isn't in the NeXT hardware library, we'll work it out from the drivers in `/usr/lib/NextStep/Displays`.

- **Path A, NeXTdimension emulation:** color on stock NeXTSTEP with no driver work, fixed at 1120×832. Kept as the bring-up and fallback mode.
- **Path B, custom `.psdvr` plus a loadable kernel driver for a plain 32-bit framebuffer:** a native HD desktop (e.g. 1920×1080) and direct 3D into windows. Needs reverse-engineering of the `.psdvr` ABI, ideally from the simplest existing framebuffer driver.
- **3D:** A `libGL` stub on the host, with RasterIX on the card (see below).

## Proposed architecture## Proposed architecture

```
 NeXTBus (96-pin DIN 41612, 5 V TTL)
        │  level shifters (74LVT/LVC16245-class)
 ┌──────▼─────────────────────────────── FPGA SoC ─────────────┐
 │  NeXTBus slave + master (NBIC-compatible)                   │
 │        │                                                    │
 │  Shared "ND" RAM window ◄──► ARM cores: run an i860         │
 │        │                     emulator (derived from the     │
 │        │                     Previous emulator) that runs   │
 │        │                     the stock ND kernel            │
 │  DDR: ND RAM + 1120×832×32 framebuffer + 3D buffers         │
 │        │                                                    │
 │  Video pipeline: scaler → 1920×1080@60 → HDMI TX            │
 │  (phase 3) 3D rasterizer: setup, Z-buffer, Gouraud, texture │
 └─────────────────────────────────────────────────────────────┘
```

- **Bus interface (FPGA fabric):** A NeXTbus slave that clones the NBIC's bus side, since NBIC chips can't be bought today. The NeXTbus is synchronous and multiplexed (AD[31:0]*), with a 25 MHz BUSCLK, a 12.5 MHz cycle and a 100 MB/s burst peak. It uses 5 V CMOS with TTL thresholds, so it needs 5 V-tolerant transceivers in front of the FPGA. The CPU board can't act as a NeXTbus slave, so the card can't DMA from host RAM. The host pushes all data to the card. See [docs/SUMMARY.md](docs/SUMMARY.md).
- **i860 replacement (ARM cores):** No open i860 FPGA core seems to exist. Instead, the SoC's ARM cores run the i860 emulator from the Previous NeXT emulator. Previous already boots the real ND kernel. Note: Previous is GPL, so this firmware would be GPL too.
- **Video (FPGA fabric):** The card scans out the ND framebuffer from DDR, scales 1120×832 to fit 1080p (or uses 1:1 pixels with a border), and drives HDMI.
- **3D (phase 3):** Based on [RasterIX](https://github.com/ToNi3141/Rasterix), an open fixed-function rasterizer (GPL-3.0). It implements an OpenGL ES 1.1 / OpenGL 1.x subset, already runs on Zynq, and has played Tux Racer and Quake 3. Its C++17 driver does transform, lighting, clipping and setup, and the FPGA does the per-pixel work. On this card the RasterIX driver runs on the ARM cores, because the 68040 is too slow and NeXTSTEP's old gcc can't build C++17. The 68040 links a thin C `libGL` stub that streams GL calls into a command ring in card memory. The card renders straight into the framebuffer region of the app's window. The old Mesa OpenStep port (which renders offscreen and shows the result in a View) is a precedent for the NeXTSTEP side, and a software fallback.

## FPGA candidates

| Option | Why | Watch out for |
|---|---|---|
| **AMD Zynq UltraScale+ (Kria K26 SOM)** — recommended | 4× Cortex-A53 at up to 1.5 GHz for i860 emulation, DDR4, large fabric for the rasterizer, plenty of I/O, buyable SOM on a carrier you design | Cost, carrier PCB complexity, power on a NeXTBus card |
| Intel Cyclone V SoC (as on the DE10-Nano) | Cheap and well known, with a large retro-FPGA community. The DE10-Nano pairs it with an ADV7513 HDMI transmitter | Its 2× Cortex-A9 at 800 MHz may be too slow for i860 emulation. Its fabric is small for 3D |
| Lattice ECP5 / AMD Artix-7 + external MCU | Open toolchains (ECP5) and low cost | No hard ARM cores, so the i860 path is much harder |

For HDMI, use a parallel-RGB transmitter chip (ADV7511/ADV7513 class), or TMDS straight from the fabric with a retimer.

## Milestones

1. **Bus bring-up:** Implement a slave-only NBIC clone in the FPGA from the NeXTbus and NBIC specs (see `docs/SUMMARY.md`). Check it against real traffic with a passive breakout and a logic analyzer.
2. **Slave card:** The FPGA answers a NeXTBus slot address range and exposes RAM to the 68040.
3. **HDMI framebuffer:** Write a test pattern from the host and see it on HDMI.
4. **ND compatibility:** The i860 emulator on ARM boots the ND kernel, and NeXTSTEP shows a color desktop over HDMI.
5. **3D rasterizer:** Hardware triangle engine and a host library/demo.

## Open questions

- Can ARM emulation of the i860 run fast enough for a usable desktop?
- How large is the `.psdvr` ABI, and which existing driver is the easiest to reverse-engineer? Could Path B make the i860 emulation unnecessary?
- Power budget: at most about 25 W per board (+5 V at 4 A, ±12 V at 0.2 A).
- License: CERN-OHL-S for hardware. Previous (GPL) and RasterIX (GPL-3.0+) mean GPL firmware. Check that their GPL versions are compatible.
- NeXTBus bandwidth for the GL command stream and for texture uploads.

## References

NeXT published hardware documentation for NeXTbus boards:
- NeXTbus Specification (N6010), NBIC Specification (N6011), NeXTbus Development Kit guide with errata (N6024), NBIC reference schematics, and NeXTdimension schematics. Links and design notes: [docs/SUMMARY.md](docs/SUMMARY.md). Full cited extractions, one file per source: [docs/specs/](docs/specs/README.md). Source: archive.org mirror of nextcomputers.org NeXTfiles, https://archive.org/details/nextcomputers.org_NeXTFiles_Archive_20260528
- NeXTbus Development Kit (manual, BusProbe app, prototype board): http://www.nextcomputers.org/forums/index.php?topic=5.0
- Writing loadable kernel servers for NeXTbus boards (slots, address spaces, NBIC registers, interrupts): https://www.nextop.de/NeXTstep_3.3_Developer_Documentation/OperatingSystem/Part2_WritingLKSs/07_NeXTbus/NeXTbus.htmld/index.html
- NeXT hardware docs archive: http://www.nextcomputers.org/NeXTfiles/Docs/Hardware/
- NeXTdimension driver structure (`.psdvr`, `NDserver`): https://www.nextop.de/NeXTAnswers/2645.html

Other:

- NeXTdimension overview: https://en.wikipedia.org/wiki/NeXTdimension
- NeXTdimension brochure/specs: https://www.levenez.com/NeXTSTEP/NeXTdimension.pdf
- NeXTBus breakout board (pinout notes from NBIC schematic): https://github.com/itomato/NeXTBus-Dev-Board
- Previous emulator, ND/i860 emulation: https://virtuallyfun.com/2016/02/19/previous-1-4-features-nextdimension-emulation/
- RasterIX open FPGA rasterizer: https://github.com/ToNi3141/Rasterix
- Mesa OpenStep/NeXTSTEP port notes: https://cgit.freedesktop.org/mesa/mesa/plain/docs/README.OpenStep?h=mesa_4_0
- Vortex RISC-V GPGPU with 3D extensions (heavier alternative): https://arxiv.org/abs/2110.10857
- NeXT video to HDMI via scalers (1120×832 @ ~68 Hz): https://videogameperfection.com/forums/topic/next-support
