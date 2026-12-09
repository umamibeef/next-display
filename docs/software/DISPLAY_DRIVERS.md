# NeXTSTEP 3.3 display drivers (`.psdrvr`): reverse-engineered facts

This page records how the 68k NeXTSTEP 3.3 WindowServer finds, loads and talks to screen drivers. It is the starting point for writing our own driver for a plain 32-bit framebuffer on the next-display card.

All facts come from reading the binaries on the NeXTSTEP 3.3 installer CDs. No binary from those CDs is stored in this repo. Each fact cites the file (its path on the CD), the architecture slice, and the symbol or address it was read from. Section 6 holds inferences, kept apart from the facts.

> Note on the name: the bundles on the CD use the suffix **`.psdrvr`**, not `.psdvr` as some web pages spell it.

## 1. Sources

| Key | What | Where |
|---|---|---|
| **[USER]** | *NeXTSTEP 3.3 User* CD (i386 + m68k), 373,768,192 bytes, MD5 `f7a33bfd43e67c6fc7ae02c8e999fd17` | [archive.org item NeXTSTEP33CISC](https://archive.org/details/NeXTSTEP33CISC), file `NeXTSTEP_3.3_User_(i386_m68k).iso` |
| **[DEV]** | *NeXTSTEP 3.3 Developer* CD, 403,111,936 bytes, MD5 `c437e996f5256676b492a51f6d295deb` | same item, file `NeXTSTEP_3.3_Developer.iso` |
| **[WS]** | `/usr/lib/NextStep/WindowServer` from [USER]. Fat binary: m68k slice at file offset 8192, plus an i486 slice. 2,581,436 bytes, MD5 `77be3b0a369b5273639cde232f472662`. Not stripped: the m68k slice has 5,343 symbol-table entries. | [USER] |
| **[ND]** | `/usr/lib/NextStep/Displays/NeXTdimension.psdrvr/reloc`, m68k `MH_OBJECT`, 49,860 bytes, MD5 `818ca58d16bf5ddd2204f9f4708cfb72` | [USER] |
| **[ND-K]** | `.../NeXTdimension.psdrvr/ND_MachDriver_reloc`, m68k `MH_PRELOAD` (kern_loader server), 50,732 bytes, MD5 `538caf1a250d3b1c7feefc4a649348dd` | [USER] |
| **[ND-S]** | `.../NeXTdimension.psdrvr/NDserver`, m68k `MH_EXECUTE`, 835,584 bytes, MD5 `232487e2c7f5654adbee2d0ddc58605a` | [USER] |
| **[SVGA]** | `/usr/lib/NextStep/Displays/SVGA_psdrvr`, i386 `MH_OBJECT`, 12,624 bytes, MD5 `84d203d953527a0a71c9e9a3135cacd2` | [USER] |
| **[DK-EX]** | `/NextDeveloper/Examples/DriverKit/{TsengLabsET4000,CirrusLogicGD542X}/*_psdrvr.tproj` (source) | [DEV] |
| **[DK-H]** | `/NextDeveloper/Headers/driverkit/svgaPSExtension.h` | [DEV] |

Addresses below are virtual addresses. For [WS] they are the m68k slice's own addresses: `__TEXT` starts at 0x2000 with file offset 0 inside the slice, so slice offset = address − 0x2000. For [ND] (an object file) they are section-relative addresses as stored in the file.

How these were read: the CDs are NeXT UFS images (NeXT disk label `dlV3`, 2048-byte sectors, UFS superblock magic 0x011954 at image offset 163,840 + 8,192). `tools/nextstep-re/ufsx.py` lists and extracts files without mounting; `macho.py` parses NeXT-era Mach-O (sections, symbols, relocations); `dis.py` disassembles with Capstone and labels calls with symbol names and relocation targets.

## 2. What is in `/usr/lib/NextStep/Displays` on the 3.3 CD

| # | Fact | Source |
|---|---|---|
| D1 | The directory holds exactly two drivers: the bundle `NeXTdimension.psdrvr/` (files `.dir.tiff`, `ND_MachDriver_reloc`, `NDserver`, `reloc`) and the single file `SVGA_psdrvr`. | [USER] directory listing |
| D2 | `NeXTdimension.psdrvr/reloc` is an m68k relocatable object (`MH_OBJECT`, cputype 6) with sections `__text` 0x8562 bytes, `__const` 0x688, `__cstring` 0x783, `__data` 0x100, `__bss` 0x2c. Its only exported (global, defined) symbol is `_Start` at 0x398. | [ND] header and symbol table |
| D3 | `SVGA_psdrvr` is an i386 relocatable object. It exports `_Start` (same address as `_SVGAStart`, 0x158) and keeps its other symbols, e.g. `_VGAInitScreen`, `_VGARegisterScreen`, `_VGAGenDrvComposite`, `_VGASetCursor`. | [SVGA] symbol table |
| D4 | There is no MegaPixel (built-in 2-bit/NeXTstation) driver in the directory. The MegaPixel driver is compiled into the WindowServer as `_MPStart` and friends. | [WS] m68k symbols `_MPStart` 0xe2c8a, `_MPInitScreen` 0xe2a4e |

## 3. How the WindowServer finds and loads a driver

| # | Fact | Source |
|---|---|---|
| L1 | The driver directory is the string `/usr/lib/NextStep/Displays`, held in a pointer at 0xfc1b8. | [WS] m68k, data word at 0xfc1b8 → 0xfa0f3 |
| L2 | `_DriverInit` (0x6fb98) builds the list of drivers. It always tries `MegaPixel` first, then scans the directory with `scandir(…, filter, alphasort)` (call at 0x70144, filter function 0x6ff52). | [WS] m68k 0x6fbf6–0x6fc02, 0x7012e–0x70144 |
| L3 | The filter at 0x6ff52 skips names that start with `.`, requires the name to contain `.psdrvr` (via `strstr`) and requires the entry to be a directory (`stat`, mode & 0x4000). | [WS] m68k 0x6ff5c–0x6ffbe |
| L4 | The WindowServer also reads screen layout from `/localconfig/screens` (and `/localconfig/screens/MegaPixel`). On bad entries it prints "PS found corrupt entries in /localconfig/screens. Continuing using default layout." With no active screen it logs "No active screens? Using MegaPixel display by default." | [WS] m68k strings at slice offsets 0xf81a1, 0xf81b6, 0xf825e, 0xf82b2; code at 0x70046–0x7009c |
| L5 | The per-driver loader is the function at 0x701e6, called as `load(dir, name)`. If `name` is `MegaPixel` it uses the built-in `_MPStart`. Otherwise it first tries `"%s/%s/reloc"` (a bundle) and, if that does not exist, `"%s/%s"` as a plain regular file. | [WS] m68k 0x701fe–0x70288 |
| L6 | If `"%s/%s/debugflag"` exists, the loader passes `"%s/%s/debug"` as the debug output file to the dynamic loader and prints `PS: %s loaded.` | [WS] m68k 0x7028a–0x7031a |
| L7 | The object is linked into the running WindowServer with `_DynaLoadFile(path, debugfile, "_Start", &header)`. `_DynaLoadFile` (0x68436) calls `rld_load` and then `rld_lookup` for the entry symbol, and returns the entry address. So a driver is resolved against the WindowServer's own symbol table at load time. | [WS] m68k 0x702ca–0x702e0; `_DynaLoadFile` 0x68436–0x6851a (calls to 0x5003a76 `_rld_load`, 0x5003a82 `_rld_lookup`) |
| L8 | Before calling the entry, the loader allocates a 0x18-byte driver record with `os_sureCalloc(1, 0x18)` and stores the `rld` header pointer at record+4. It then calls `Start(record)`. | [WS] m68k 0x702f0–0x7032e |
| L9 | Return value of `Start`: 0 means success and the record is pushed onto `_driverList` (`_driverCount` += 1). Non-zero means the record is freed; a negative value also logs "Problem starting the %s driver. Continuing." A non-zero result for a loaded file also unloads it (`_DynaUnloadFile`). | [WS] m68k 0x70330–0x7037a |
| L10 | `_NXStartDriver` (0x7066a) is an empty function (`link`/`unlk`/`rts`). The loader calls it only in the debug path, which makes it a debugger breakpoint hook. | [WS] m68k 0x7066a, call at 0x70322 |
| L11 | If no driver registered a screen, the server exits with "PS error: No screen drivers were loaded. Exiting." | [WS] m68k 0x6feca |

## 4. The driver ABI

### 4.1 Driver record (passed to `Start`)

| # | Fact | Source |
|---|---|---|
| A1 | Record layout used by the loader and drivers: +0x0 next pointer (`_driverList` link), +0x4 rld header, +0x8 driver name (C string), +0xc pointer to the driver's operations table. | [WS] 0x70300 (+4), 0x7035a (+0); [ND] `_Start` 0x444–0x44c (+8, +0xc); [WS] `_MPStart` 0xe2d90–0xe2d98 |
| A2 | `NeXTdimension`'s `_Start` sets name = "NeXTdimension" and ops = its `__const` table at 0x8562. `_MPStart` sets name = "MegaPixel" and ops = 0xfc1dc. | [ND] 0x444–0x44c; [WS] 0xe2d90–0xe2d98 |
| A3 | `NeXTdimension`'s `_Start` returns 1 (not present, quietly) if it cannot load its kernel server or finds no boards, −1 on errors, and 0 after registering one screen per board. | [ND] `_Start` 0x3a8–0x498 |

### 4.2 Registering screens

| # | Fact | Source |
|---|---|---|
| R1 | Signature as called: `NXRegisterScreen(driverRecord, slot, unit, width, height)`. NeXTdimension calls `NXRegisterScreen(rec, slot, 0, 1120, 832)` once for each bit set in its board mask, slot counting 0…31. MegaPixel calls `NXRegisterScreen(rec, 0, 0, width, height)` with sizes read from `/dev/vid0`. | [ND] 0x45c–0x472; [WS] `_MPStart` 0xe2da4–0xe2db6 |
| R2 | `_NXRegisterScreen` (0x70606) allocates a 0x1e-byte screen entry, appends it to the array at 0xfe320 (count at 0xfe328), and fills: +0x0 = record→name, +0x4 slot (word), +0x6 unit (word), +0x8 width (word), +0xa height (word), +0x14 = driver record. Arguments are taken as 16-bit words. | [WS] 0x70606–0x70668 |
| R3 | `_DriverInit` then makes a 0x58-byte *device* for each active screen, links it on `_deviceList`, stores the driver record at device+0x4, copies slot to device+0x30 and unit to device+0x31, and calls `ops[0x0c](device)` (the driver's `InitScreen`). | [WS] 0x6fcb0–0x6fd10 |
| R4 | After `InitScreen`, `_DriverInit` ORs `ops[0x20]` into `_asyncDriversExist`, caps device+0x2c at 0x2000, and runs the PostScript string at device+0x54 followed by `0 setframebuffertransfer`. On failure it prints "DriverInit(): error setting default framebuffer transfer, driver `%s', slot %d, unit %d, transfer string `%s'". | [WS] 0x6fd72–0x6fea6 |
| R5 | A device whose depth code (device+0x24) is 5, or exceeds `_initialDepthLimit`, may become the `_holeDevice`. | [WS] 0x6fd36–0x6fd6c |

### 4.3 Operations table (22 longwords)

The built-in MegaPixel driver's table at [WS] 0xfc1dc has a symbol for every entry, which gives the meaning of each slot. NeXTdimension's table at [ND] 0x8562 fills the same slots with its own (unnamed, `static`) functions.

| Offset | MegaPixel entry ([WS] 0xfc1dc) | NeXTdimension entry ([ND] 0x8562) | i386 SVGA name ([SVGA]) |
|---|---|---|---|
| +0x00 | `_MPComposite` 0x11868 | 0x4a6 | `_VGAGenDrvComposite` |
| +0x04 | `_MPFreeWindow` 0x2fc56 | 0x7b2 | `_VGAGenDrvFreeWindow` |
| +0x08 | NULL | 0x6d0 | — |
| +0x0c | `_MPInitScreen` 0xe2a4e | 0x7f2 | `_VGAInitScreen` |
| +0x10 | `_MPMark` 0xa184 | 0xa2c | `_VGAGenDrvMark` |
| +0x14 | `_MPMoveWindow` 0x41ec6 | 0xa60 | `_VGAGenDrvMoveWindow` |
| +0x18 | `_MPNewAlpha` 0x2c296 | 0xa96 | `_VGAGenDrvNewAlpha` |
| +0x1c | `_MPNewWindow` 0x25ee4 | 0xaba | `_VGAGenDrvNewWindow` |
| +0x20 | NULL (no async) | 0xb28 | — |
| +0x24 | `_MPPromoteWindow` 0x5d282 | 0xb42 | `_VGAGenDrvPromoteWindow` |
| +0x28 | `_MPRegisterScreen` 0xe2b90 | 0xbdc | `_VGARegisterScreen` |
| +0x2c | `_MPWindowSize` 0xe2dca | 0xbfc | `_VGAGenDrvWindowSize` |
| +0x30 | `_MPSetCursor` 0x36a36 | 0xc30 | `_VGASetCursor` |
| +0x34 | `_MPHideCursor` 0xe2f7e | 0xc7a | `_VGAHideCursor` |
| +0x38 | `_MPShowCursor` 0xe307e | 0xc94 | `_VGAShowCursor` |
| +0x3c | `_MPObscureCursor` 0x48e4c | 0xcae | `_VGAObscureCursor` |
| +0x40 | `_MPRevealCursor` 0xe304e | 0xcc8 | `_VGARevealCursor` |
| +0x44 | `_MPShieldCursor` 0x22e34 | 0xce2 | `_VGAShieldCursor` |
| +0x48 | `_MPUnshieldCursor` 0x22d5a | 0xd06 | `_VGAUnshieldCursor` |
| +0x4c | NULL | 0x778 | — |
| +0x50 | `_MPSetDeviceTransfer` 0xe2bb6 | 0xd64 | `_VGASetDeviceTransfer` |
| +0x54 | `_MPDeviceAccessTokens` 0xee1a8 | NULL | `_VGADeviceAccessTokens` |

Sources: [WS] m68k data words 0xfc1dc–0xfc230 matched to the symbol table; [ND] `__const` words 0x8562–0x85b6 (each is a relocated pointer into `__text`); [SVGA] symbol names. The SVGA column matches by name only; the SVGA table order was not read.

### 4.4 Device fields set by `InitScreen`

| # | Fact | Source |
|---|---|---|
| I1 | device+0x10 holds the screen bounds as four 16-bit words. `_MPInitScreen` computes the height as word(+0x16) − word(+0x14), which fits NeXT's `Bounds {short minx, maxx, miny, maxy}`. | [WS] `_MPInitScreen` 0xe2a7a–0xe2a84 |
| I2 | device+0x0c holds the framebuffer *bitmap* object. MegaPixel makes it by calling the bitmap class's constructor at class+0x38: `ctor(class, &device->bounds, vramAddr, 0, height*rowBytes, rowBytes, 1, 0)`. The class is `__bm12` (2-bit gray), `__bm18` (8-bit) or `__bm34` (16-bit RGB) depending on the monitor type. | [WS] 0xe2a6c–0xe2aa4, 0xe2ade–0xe2b16, 0xe2b2a–0xe2b62 |
| I3 | device+0x24 is a depth code: MegaPixel writes 1 (2-bit), 2 (8-bit) or 3 (16-bit). NeXTdimension writes 4 (32-bit color). | [WS] 0xe2aaa, 0xe2b1c, 0xe2b68; [ND] 0x9f0–0x9f2 |
| I4 | device+0x34, +0x38, +0x3c hold per-channel level counts and +0x40 is cleared: 16/16/16 for 16-bit MegaPixel, 256/256/256 for NeXTdimension, 0 for gray modes. | [WS] 0xe2ab6–0xe2ac4, 0xe2b74–0xe2b80; [ND] 0x9fe–0xa16 |
| I5 | device+0x54 is the default transfer-function PostScript string, `{1 2.2 div exp } dup dup {}` for both color devices, NULL for gray. | [WS] 0xe2ac8; [ND] 0xa1a |
| I6 | device+0x20: MegaPixel clears it; NeXTdimension sets 0x400. device+0x2c: MegaPixel sets 0x48 plus 0x240/0x900/0xa00 by depth; NeXTdimension sets 0. Meaning not yet known. | [WS] 0xe2a58–0xe2a5e, 0xe2aae, 0xe2b20, 0xe2b6c; [ND] 0x9e8, 0x9fa |
| I7 | The 68k WindowServer has a 32-bit RGBA bitmap class `__bm38` (data 0xfc364) whose constructor at class+0x38 is 0x77a1e. It calls the common constructor and then sets 8 bits per sample, 3 color samples, 4 bytes per pixel. Converters `_BM38Convert2to32`, `_BM38Convert8to32`, `_BM38Convert16to32` exist. | [WS] 0xfc364+0x38 → 0x77a1e; 0x77a46–0x77a6c; symbol table |
| I8 | NeXTdimension does **not** use `__bm38` for its screen. Its `InitScreen` builds the bitmap through its own class pointer in its `__data` (call through 0x940e), after forking `NDserver -NDSlot <n>` and looking up its `ps_server` port. | [ND] 0x81c–0x9e4 |
| I9 | NeXTdimension's `InitScreen` calls `NXRegisterOps` once with its own PostScript operator table, so a driver can add PostScript operators. `_NXRegisterOps` walks a NULL-terminated array of `{name, proc}` pairs and calls `_PSRegisterStatusDict` for each. | [ND] 0x7fe–0x814; [WS] 0x705dc–0x70604 |

### 4.5 Functions a driver may call

| # | Fact | Source |
|---|---|---|
| X1 | NeXTdimension's `reloc` leaves these WindowServer symbols undefined (resolved by `rld` at load): `_NXRegisterScreen`, `_NXRegisterOps`, `_NXSetHookMask`, `_NXGetWindowInfo`, `_NXWID2Bag`, `_NXPromoteLayer`, `_Mark`, `_LAddToDirty`, `_LFlushBits`, `_FindDiffBounds`, `_FindRCacheFor`, `_SetCellMarkProc`, `_ResetCellMarkProc`, `_ConvertColor`, `_CIEABCImageInit`, `_CIEASampleProc`, `_CrCMYKAdjustParams`, `_PSPushBoolean`, `_PSPopBoolean`, `_CantHappen`, `__bm12`, `__bm18`, `__bm34`, `__bm38`, `__bmClass`, `__Exc_Header`, `_os_getExceptIndex`, `_os_raise`, `_os_printf`, `_eprintf`, plus libc/Mach calls (`malloc`, `fork`, `execl`, `msg_send`, `msg_rpc`, `netname_look_up`, `vm_allocate`, …). | [ND] symbol table, undefined entries |
| X2 | All of these are defined in the 68k WindowServer's symbol table, e.g. `_NXRegisterScreen` 0x70606, `_NXRegisterOps` 0x705dc, `_NXSetHookMask` 0x6f1d8, `_NXGetWindowInfo` 0x6f10c, `_NXWID2Bag` 0x6f21e, `_NXPromoteLayer` 0x71aa6. | [WS] m68k symbol table |

## 5. The NeXTdimension pieces

| # | Fact | Source |
|---|---|---|
| N1 | `ND_MachDriver_reloc` is a kern_loader server (sections `Server Name`, `Load Commands`, `Unload Commands` in segment `Loaded Server`). It exports `_ND_init`, `_ND_instance`, `_ND_msg`, `_ND_port_death`, `_ND_signoff`. | [ND-K] header and symbols |
| N2 | The kernel server calls `_ev_register_screen` / `_ev_unregister_screen` (the event driver's screen list, used for cursor and mouse limits) and NeXTbus helpers `_slot_id`, `_nbic_present`, `_probe_rb`. | [ND-K] undefined symbols |
| N3 | The psdrvr loads that server through kern_loader, reading `/etc/kern_loader.conf` and the path `/usr/lib/NextStep/Displays/NeXTdimension.psdrvr/ND_MachDriver_reloc`. | [ND] strings 0x90b3, 0x91c8 |
| N4 | `NDserver` carries the i860 program in its own segment `__I860` (802,816 bytes) and advertises the port `ps_server`. Its strings include `ND_BootKernelFromSect`, `ND_MapFramebuffer`, `NDPingKernel`, "No NextDimension board in Slot %d." | [ND-S] load commands and strings |
| N5 | The WindowServer itself opens `/dev/ev0` and sets the event driver's screen list with ioctl `EVIOSSCR`; failure is fatal ("PS: Can't set ev screens (EVIOSSCR). Exiting."). | [WS] strings at slice offsets 0xf7fdc, 0xf8010 |

## 6. Inferences (not read directly from the binaries)

1. **A plain-framebuffer driver looks feasible without an i860-style co-processor.** MegaPixel shows the simple path: map the VRAM, build a bitmap object over it with a WindowServer bitmap class, register the screen, and let the WindowServer's generic code draw. The 68k WindowServer already has a 32-bit class, `__bm38` (I7), even though no shipping 68k driver used it for a screen. So our driver could call `__bm38`'s constructor over the card's NeXTbus-mapped framebuffer, the way `_MPInitScreen` does with `__bm34` (I2).
2. The 32-bit pixel layout would follow `__bm38`: 8 bits per sample, RGB plus alpha, 4 bytes per pixel, big-endian on the 68040. The exact byte order (RGBA vs ARGB) still needs to be confirmed from `__bm38`'s routines. The FPGA scan-out can adapt to whichever it is.
3. Many ops-table entries (Composite, Mark, NewWindow, MoveWindow, …) in MegaPixel are thin wrappers around the generic bitmap code. A first driver can probably copy MegaPixel's behaviour slot by slot and point cursor slots at simple software-cursor routines. This needs checking routine by routine.
4. To get the VRAM mapped, the driver will most likely need a small kernel piece too (like `ND_MachDriver_reloc`) or an existing slot-space mapping device; MegaPixel used `/dev/vid0` and ioctl 0xc0047600 (I2 context, [WS] 0xe2cc2–0xe2cd4). This is open.
5. The cursor and mouse limits across screens come from the event driver (`EVIOSSCR`, `ev_register_screen`), so the screen must also be registered there.
6. Building: the 3.3 DriverKit examples link SVGA extensions with `ld -r -nostdlib -x -S` and strip with `-s extern_symbols` keeping only the entry symbol ([DK-EX] `Makefile.preamble`, `Makefile.postamble`, `extern_symbols`). A `.psdrvr/reloc` can be built the same way, keeping `_Start`.

## 7. Open questions / next steps

- Read `__bm38`'s routines to pin down the 32-bit pixel byte order and the constructor's argument meanings (args 4, 7, 8).
- Decode device+0x20, +0x2c, and the 0x58-byte device layout fully, plus the window "bag" structure used by `Composite`/`NewWindow`.
- Decode the ops at +0x08, +0x20 and +0x4c, which MegaPixel leaves NULL.
- Work out how `/localconfig/screens` chooses which screens are active, and how a second screen is arranged next to the built-in monitor.
- Test a minimal driver in the Previous emulator before touching hardware.
