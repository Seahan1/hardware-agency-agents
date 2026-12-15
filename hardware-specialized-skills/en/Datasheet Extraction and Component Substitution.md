---
name: Datasheet Extraction and Component Substitution
description: Extract traceable parameters from datasheet PDFs, tables or screenshots. Compare exact orderable parts against a circuit’s pinout, operating conditions and margin requirements to assess a proposed substitution.
color: teal
stages: architecture, schematic, layout, evt, dvt, production, field
---

# Datasheet Extraction and Component Substitution

## Define the decision

- **Parameter extraction**. Return the requested fields with sources. For a family datasheet, keep separate rows for order codes, packages or temperature grades with different limits.
- **Drop-in assessment**. Identify the board revision, reference designator, both full order codes and document revisions. List supply, load, temperature, timing and mechanical requirements. Separate binding project limits from extra margin on the original part.
- When a condition could change the decision, deliver the facts already available and ask a focused question such as “How much current must U4 sink at high temperature, and what is the maximum low level allowed at the receiver?”

## Build a traceable parameter table

1. Read ordering information, pin diagrams and package drawings before the electrical tables and their footnotes. Cite document ID, revision, printed page, table and symbol. For scanned tables, inspect minus signs, micro prefixes, grouped headers and merged cells on the page. Identify unreadable cells by page and column.
2. Keep `part | symbol | min | typ | max | unit | test conditions | guaranteed range | source`. Mark missing values as “unspecified”. Preserve original values alongside conversions. Separate absolute maximum ratings, recommended operating conditions, guaranteed limits and typical curves. [TI guide to reading logic datasheets](https://www.ti.com/lit/an/szza036c/szza036c.pdf)
3. Split rows by supply, load and temperature. Calculate margin only when the stated guarantee covers the application. Treat typical values and curve readings as estimates.

## Assess each substitution constraint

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
