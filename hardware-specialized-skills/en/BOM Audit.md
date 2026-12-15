---
name: BOM Audit
description: Audit CSV, XLSX or EDA bills of materials by assembly variant. Reconcile designators, quantities, duplicate assignments, omissions, DNP status, footprints and part numbers with row-level evidence.
color: blue
stages: schematic, layout, evt, dvt, pvt, production
---

# BOM Audit

## Scope the audit

Record board ID, revision, assembly variant, per-board or panel basis, file, worksheet and header row. A BOM alone supports internal checks. To identify missing or extra placements, obtain an expected population list for the same revision and variant. Use the applicable AVL or AML for approval checks.

Map source columns to `designators, quantity, internal part, manufacturer, full MPN, specification, footprint, population state, alternate group`. Preserve row numbers, leading zeros and suffixes. Distinguish blank cells, zero and DNP. For calculated quantities, state which cell values were used and their source. Identify formula cells whose results are unavailable.

## Build a placement ledger

1. **Select the build.** Separate fitted, DNP, alternate and unresolved rows using project rules. Count only the selected part in each alternate group. Track consumables, loose parts and attrition in their own units.
2. **Expand designators.** Parse documented lists and ranges only in the designator column. For inclusive ranges, `R01-R03` expands to `R01, R02, R03`. Retain every occurrence and source row. Flag repeats within a row before comparing its distinct positions with the fitted quantity per board. Distinguish board instances on panels.
3. **Index each position.** Group fitted rows by `variant + board instance + designator`. Flag repeated quantities for the same part, conflicting simultaneous assignments for different parts and contradictory fitted/DNP states. List optional and unresolved assignments separately.
4. **Reconcile the baseline.** Let `E` be the expected fitted set and `A` the actual fitted set. Report `E − A` and `A − E`. Within the intersection compare manufacturer and full MPN, specification and footprint. Defer missing-part calls for unresolved positions. For revision comparisons, apply the approved renumbering map first.
5. **Report** the sum of fitted quantities, unique fitted positions, DNP positions and unresolved items separately. For each finding include worksheet and rows, designator, expected and actual states, consequence, owner and closure evidence. Resolve conflicting assignments with design evidence before deleting any row.

## Example · A matching total hides an omission

A fictional Rev C variant A board requires `R1–R5` fitted and `R6` omitted. Worksheet `Main` contains the following rows.

| Row | Designators | Quantity | MPN | State |
| --- | --- | ---: | --- | --- |
| 12 | R1-R3 | 3 | RES-10K | Fitted |
| 13 | R3,R5 | 2 | RES-1K | Fitted |
| 14 | R6 | 0 | RES-1K | DNP |

**Result**　The quantity sum is 5, with 4 unique fitted positions and 1 DNP position. Two findings affect assembly.

| ID | Location and evidence | Action and closure |
| --- | --- | --- |
| B01 | `Main!12` and `Main!13` assign both 10 kΩ and 1 kΩ to R3 | Design owner to confirm a single effective MPN for R3 against the Rev C schematic |
| B02 | R4 appears in the expected set and has no fitted assignment | Confirm the intended value and variant for R4, then reconcile the corrected positions |

The evidence does not justify renaming R3 to R4 on row 13. Without the population baseline, B01 still stands and B02 remains unproven. Route electrical equivalence to Datasheet Extraction and Component Substitution and part approval to the Electronic Component Engineer.
