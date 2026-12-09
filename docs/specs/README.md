# Full extractions of the NeXT hardware documents

One file per source. Each file transcribes every design-relevant fact, table, timing value, pinout and register in text, and cites the PDF file, PDF page, printed page and section for each. Tables marked **(checked against scan)** were transcribed from the page image. Our own inferences are marked **Our note** and kept apart from cited facts. The PDFs themselves are not in this repo; each file links to them.

| File | Source |
|---|---|
| [nextbus-specification.md](nextbus-specification.md) | *NextBus Specification*, NeXT N6010 |
| [nbic-specification.md](nbic-specification.md) | *NextBus Interface Chip Specification*, NeXT N6011 |
| [nextbus-development-kit.md](nextbus-development-kit.md) | *NeXTbus Development Kit Installation Guide*, NeXT N6024, with the design limitations and errata for both specs |
| [nbic-breadboard-and-digital-io.md](nbic-breadboard-and-digital-io.md) | NBIC breadboard schematic (1308.AA) and fab drawing (1310.AA); DIT *Cube Digital I/O* notes and schematic |
| [nextdimension.md](nextdimension.md) | NeXTdimension datasheet, schematics (1507.AD, 13 sheets) and FAQ |

Where an erratum in the Development Kit guide changes a value in one of the specs, the errata win. [../SUMMARY.md](../SUMMARY.md) is the short list of the facts that most constrain our design.
