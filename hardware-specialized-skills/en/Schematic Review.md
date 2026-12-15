---
name: Schematic Review
description: Trace power, reset, boot straps and interfaces in schematic PDFs, KiCad projects, netlists or ERC reports. Produce variant-specific findings tied to sheets, designators, pins, nets and closure evidence.
color: orange
stages: schematic, layout, bringup, evt, dvt
---

# Schematic Review

## Define the review

Record the board revision, assembly variant, sheet or hierarchy instance, function and operating state. State the requirement to check, such as “U7 MODE must be low at reset release on variant B.” For a full schematic, inventory sheets and functional blocks, then mark reviewed, pending and missing areas.

| Input | Evidence available | Next evidence |
| --- | --- | --- |
| PDF or screenshot | Visible symbols, annotations, junctions and local paths | Name the missing sheet, port or endpoint for uncertain cross-sheet paths |
| Project or netlist | Pin membership, drivers and loads for the exported revision | Resolve links, zero-ohm resistors and option parts with assembly data |
| ERC report | Rule, object and violation type | Check connectivity, waiver rationale and part requirements on the schematic |
| Datasheet and design requirements | Pin defaults, levels, timing and limits | Identify nodes and the acquisition window for power-up behavior |

## Follow the path

1. **Map endpoints.** Record `hierarchy / sheet → reference.pin (function) → net → intermediate part → destination pin`. Include supply pins on multi-unit symbols, local labels, sheet ports and explicit no-connect flags. In KiCad, identical local labels on different sheets alone do not prove connectivity. [KiCad Schematic Editor manual](https://docs.kicad.org/9.0/en/eeschema/eeschema.html)
2. **Apply the assembly variant.** Preserve the distinct nets on both sides of each part. Record which component paths exist after assembly. A DNP resistor provides no bias. Keep the two nets of a series resistor distinct. Report revision conflicts across the drawing, netlist and BOM before relying on an affected path.
3. **Check each relevant state.** Trace supplies through enables to load pins. For reset, clocks and straps, identify drivers, high-impedance states and bias during the sampling window. For interfaces compare domains, directions, pulls and one-side-off constraints at each endpoint.
4. **Separate evidence from consequences.** Use the project's `Blocker / Major / Minor / Question` severity rules. Include ID, location, evidence, requirement, potential effect, action, owner and closure criteria. Record unknown internal pulls or missing off-sheet connections as questions. A clean ERC report alone cannot establish state-dependent behavior.
5. **Hand off.** Lead with decision-critical findings and list coverage. Route layout and return paths to PCB engineering, measured timing to test engineering and board release to the relevant design reviewer.

## Example · Will the drawn pull-down work on variant B?

In this fictional Rev D design, `BOOT-02` requires MODE low at reset release and a fitted external pull-down.

| Evidence | Observation |
| --- | --- |
| Sheet 3, `/Core` and matching netlist | `U7.12 (MODE) → BOOT_SEL → R18.1`, `R18.2 → GND`, R18 marked 10 kΩ |
| Assembly table `Variant-B!27` | R18 marked DNP |
| U7 datasheet Rev A, p. 9, table 3 | MODE sampled at reset release with no internal bias |

**SCH-01 · Major**　Variant B omits the pull-down required by BOOT-02. The assembly conflict is confirmed. The sampled voltage is unknown. The design owner should confirm the resistance and revise variant B. Close with the updated assembly table, an as-built check and a synchronized capture of MODE and reset that meets the specified low level, setup and hold times.

With only the sheet 3 PDF, report a **Question**. Request the fitted state of R18 for variant B and the complete endpoint list for MODE. The drawing establishes only that a pull-down branch was drawn.
