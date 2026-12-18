---
name: hw-datasheet-substitution-en
description: Extracts guaranteed limits from datasheets and compares substitute parts. Use for pin mapping, operating margins or drop-in decisions with PDFs, KiCad, JLCEDA or LCSC.
metadata:
  display-name: Datasheet Extraction and Component Substitution
  color: teal
  stages: architecture, schematic, layout, evt, dvt, production, field
---

# Datasheet Extraction and Component Substitution

## Define the decision

- **Parameter extraction**. Return the requested fields with sources. For a family datasheet, keep separate rows for order codes, packages or temperature grades with different limits.
- **Drop-in assessment**. Identify the board revision, reference designator, both full order codes and document revisions. List supply, load, temperature, timing and mechanical requirements. Separate binding project limits from extra margin on the original part.
- When a condition could change the decision, deliver the facts already available and ask a focused question such as “How much current must U4 sink at high temperature, and what is the maximum low level allowed at the receiver?”

## Resolve a designator to a datasheet

For extraction from a supplied document, read it directly. When starting from a reference, use the matching design source to collect `revision / variant / sheet instance / reference / manufacturer / full MPN / footprint / pin-to-net mapping`. Keep original fields and distinguish manufacturer part numbers from LCSC product codes. Label tool results and supplied evidence separately.

- **KiCad CLI**. Export XML from the saved root schematic. Match the `comp` fields and footprint by instance and reference, then join `node` entries by reference and pin number to identify nets. This [KiCad 10](https://docs.kicad.org/10.0/en/cli/cli.html) example uses variant A. Use the actual root file, variant and a fresh output path. Check supported options with `kicad-cli sch export netlist --help`. A default export covers only the default build.

```sh
kicad-cli sch export netlist --format kicadxml --variant "A" --output "controller-A.xml" "controller.kicad_sch"
```

- **JLCEDA Pro MCP**. Use the connected tools to identify the project session and schematic sheet. Use the session's script execution tool (`invoke`) to call the editor API `eda.sch_PrimitiveComponent.getAll()`, match `getState_Designator()` and pass the actual primitive ID to [getAllPinsByPrimitiveId](https://prodocs.lceda.cn/cn/api/reference/pro-api.sch_primitivecomponent.getallpinsbyprimitiveid.html). Join component attributes to the matching netlist. Record pin number, function and net separately. Keep the design read-only.

### Check candidates with LCSC MCP

1. For online lookup, use the connected [LCSC](https://www.szlcsc.com/lc_agent.html) tool schema. Query only a public product code or manufacturer and full MPN. Add necessary public specifications for alternate searches. Keep project files, designators and internal IDs local.
2. Match manufacturer, ordering suffix and package for each result. Keep the product code, datasheet link and revision of the document actually opened. List ambiguous suffixes separately and ask which part is intended.
3. Map each datasheet pin to its board net. Use catalog data for screening and the manufacturer's table for guaranteed values. If only a listing or link is available, identify the missing table and leave unsupported margins open.

## Build a traceable parameter table

1. Read ordering information, pin diagrams and package drawings before the electrical tables and their footnotes. Cite document ID, revision, printed page, table and symbol. For scanned tables, inspect minus signs, micro prefixes, grouped headers and merged cells on the page. Identify unreadable cells by page and column.
2. Keep `part | symbol | min | typ | max | unit | test conditions | guaranteed range | source`. Mark missing values as “unspecified”. Preserve original values alongside conversions. Separate absolute maximum ratings, recommended operating conditions, guaranteed limits and typical curves. [TI guide to reading logic datasheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
3. Split rows by supply, load and temperature. Calculate margin only when the stated guarantee covers the application. Treat typical values and curve readings as estimates.

## Assess each substitution constraint

Before recommending an alternate, check standard specifications and packages against project selection rules and manufacturer ordering tables. Recalculate margins with orderable standard resistor, capacitor and inductor values and tolerances. Do not recommend a non-standard part when a standard solution meets all binding requirements. A missing catalog match or stockout alone cannot establish non-standard status.

For a necessary non-standard specification, package or custom part, flag **⚠️ Non-standard component** in the conclusion and candidate row. Give the designator, part number or custom specification, basis for classification, unmet requirement for standard options, sourcing and substitution risks, alternatives and user confirmation status. List unconfirmed exceptions as pending and withhold the recommendation.

| Check | Method | Decision |
| --- | --- | --- |
| Footprint and pins | Align top or bottom views. Map each pad to both functions and the board net, including exposed pads and NC instructions | Identify pads requiring board changes and rule out a drop-in swap |
| Operating range | Compare project extremes with recommended ranges and apply footnotes | Report uncovered intervals and transient stress separately |
| Limits | Upper margin = project ceiling − guaranteed maximum. Lower margin = guaranteed minimum − project floor | Apply the project's required margin and inclusive or exclusive limits with units |
| Behavior and timing | Compare power-up state, polarity, enable sequence, timing and external circuitry | List affected circuits, firmware settings and conditions to retest |

Lead with blockers. A documented conflict rules out direct substitution. Mark missing critical evidence as open. When every binding requirement is supported and met, recommend qualification. Specify the affected object, smallest relevant test and acceptance criterion. Hand the comparison to the Electronic Component Engineer for sourcing and approval.

## Example · Can a second 3.3 V buffer replace U4?

In this fictional Rev B design, `IO-07` requires a low output of at most 0.40 V at 3.3 V, 4 mA sink current and −20 to 70 °C. Both tables cover these conditions.

| Part | Symbol | Min | Typ | Max | Upper margin | Source |
| --- | --- | --- | --- | --- | --- | --- |
| BUF-A-Q8 | VOL | Unspecified | 0.18 V | 0.30 V | +0.10 V | Rev A, p. 6, table 4 |
| BUF-B-Q8 | VOL | Unspecified | 0.16 V | 450 mV | −0.05 V | Rev C, p. 8, table 5 |

**Decision**　BUF-B-Q8 has a lower typical value, but its guaranteed 0.45 V ceiling exceeds the budget by 50 mV. It fails the drop-in requirement under IO-07. If table 5 provided only a typical value at 25 °C, full-range margin would be unknown. Request the guaranteed maximum over the required range.
