---
name: hw-bom-audit-en
description: Audits designators, quantities, DNP status, non-standard parts and sourcing risks. Use for CSV, XLSX, KiCad or JLCEDA bills of materials and optional LCSC lookups.
metadata:
  display-name: BOM Audit
  color: blue
  stages: schematic, layout, evt, dvt, pvt, production
---

# BOM Audit

## Scope the audit

Record board ID, revision, assembly variant, per-board or panel basis, file, worksheet and header row. A BOM alone supports internal checks. To identify missing or extra placements, obtain an expected population list for the same revision and variant. Use the applicable AVL or AML for approval checks.

Map source columns to `designators, quantity, internal part, manufacturer, full MPN, specification, footprint, population state, alternate group`. Preserve row numbers, leading zeros and suffixes. Distinguish blank cells, zero and DNP. For calculated quantities, state which cell values were used and their source. Identify formula cells whose results are unavailable.

## Obtain the target variant BOM

Preserve source rows in supplied CSV or XLSX files. For a project, use the matching source below and record revision, variant, fields and filters. Keep the engineering export and purchasing list separate. A single export cannot serve as both the expected and actual lists.

**KiCad CLI**　Run `kicad-cli version` and `kicad-cli sch export bom --help`. This [KiCad 10](https://docs.kicad.org/10.0/en/cli/cli.html) example uses the root schematic and variant A. Supply the actual paths, variant and project field names for manufacturer and MPN. Use a fresh output file. Keep the DNP column and omit `--exclude-dnp`.

```sh
kicad-cli sch export bom --variant "A" --fields 'Reference,Value,Footprint,Manufacturer,MPN,${QUANTITY},${DNP}' --labels "Reference,Value,Footprint,Manufacturer,MPN,Qty,DNP" --output "controller-A.csv" "controller.kicad_sch"
```

Distinguish exclusion from the BOM from a DNP designation. A missing row alone cannot establish DNP. When `--variant` is unavailable, obtain the assembly list for the requested variant. A default export covers only the default build.

**JLCEDA Pro MCP**　Identify the project and schematic session using the connected tools. Use the session's script execution tool (`invoke`) with the installed signature of [`eda.sch_ManufactureData.getBomFile`](https://prodocs.lceda.cn/cn/api/reference/pro-api.sch_manufacturedata.getbomfile.html). Request CSV or XLSX with the project's `assemblyVariantsConfig` and columns for references, part numbers and population status. Read the returned file and record which objects the filters omit. Resolve absent population flags from the matching assembly configuration. Keep the design read-only.

### Optional supply check with LCSC MCP

Reconcile placements below before looking up supply. Aggregate confirmed fitted parts by manufacturer and full MPN, keeping a local source-row map. Use the connected [LCSC tool](https://www.szlcsc.com/lc_agent.html) schema to send only public product codes or manufacturer part identifiers and quantities. Keep source sheets, internal codes and project details local.

- Match manufacturer, full order code and package. Report ambiguous matches, no match and confirmed zero stock separately. Exclude conflicts, DNP and unselected alternates from demand.
- Calculate demand for the requested batch. Record lookup time, product code, available stock, applicable price break, currency and unit price. Separate demand from order quantity after minimum orders and pack multiples. Separate skipped lookups from missing quotes and exclude both from the priced subtotal.
- For example, 3 fitted units on each of 100 boards with no attrition require 300 units. If the lookup returns 240 available, report a shortfall of 60 at that time and retain the original part number and source rows.

## Build a placement ledger

Check nominal values, specifications and packages against project selection rules and manufacturer ordering tables. Mark uncertain classifications as pending and identify missing evidence. Report parts missing from the internal catalog, missing approvals, stockouts, uncommon parts and single sourcing separately. None alone establishes non-standard status.

For each non-standard specification, package or custom part, flag **⚠️ Non-standard component** in the summary and corresponding report row. Retain the source row, designator and part number or custom specification. Give the basis for classification, unmet requirement for standard options, sourcing and substitution risks, alternatives and user confirmation status. Recommend a standard part when it meets all binding requirements. Mark exceptions pending if justification or confirmation is missing.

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
