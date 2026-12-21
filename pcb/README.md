# PCB Hardware Engineer · From schematic to JLC PCB order review

[简体中文](./README.zh-CN.md) · [Skill source](../hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/PCB%20Hardware%20Engineer.md) · [Runner](./scripts/pcb.mjs) · [Skill index](../README.md)

> Use PCB Hardware Engineer on revision A2 of the indicator board open in JLCEDA Pro. J1 and the outline are locked. Find out why D1 still has an airwire. Fix it, review the return path and edge clearance, then export fabrication files. Show me the results and wait for permission to upload before opening the JLC PCB order page.

You can also ask for a single step, such as “Trace LED_K from pads to copper in read-only mode.” The skill records the **PCB UUID and revision** alongside the outcome of each operation.

```mermaid
flowchart LR
  A[Linked schematic] --> B[Place and route]
  B --> C{DRC and design review}
  C -->|Locate offending net| B
  C -->|Pass| D[Export and inspect in CAM]
  D -->|Upload approved| E[Open PCB order page]
  E --> F[Check process and price, then stop]
```

## How one airwire affects release

This example uses illustrative data. The example board supplies the pad, trace width, edge clearance and process constraints. All coordinates are in mil.

| Evidence | Decision and action |
| --- | --- |
| The schematic connects R1.2 and D1.1 to `LED_K`. Their PCB pad centers are (400, −300) and (700, −300) | Read both pads and establish that each belongs to LED_K on the top layer |
| Top copper ends at (600, −300). Strict DRC reports LED_K unconnected | The endpoint is 100 mil from the target pad center. Locate the segment and hold export. If the nets differ, investigate the schematic change first |
| An approved segment through a clear channel closes the gap. After copper rebuild the finding disappears | Review whole-board DRC, LED polarity, the current-limiting path and plotted copper. Close remaining blockers before handoff |

```text
LED_K   R1.2 ●━━━━━━━━━━━━╸          ● D1.1   DRC ×
             400          600        700
        R1.2 ●━━━━━━━━━━━━━━━━━━━━━━━● D1.1   Recheck
```

The agent can derive this incremental plan from the example. Each run adds geometry. These coordinates and constraints apply only to the example board.

```json
{
  "traces": [
    { "net": "LED_K", "layer": 1, "from": [600, -300], "to": [700, -300], "width": 10 }
  ]
}
```

## Install and connect

Choose one installer from the repository root. Replace `codex` with `claude-code` to install for Claude Code. Both installers fetch the role and tool from the selected Git revision, which defaults to remote main.

```powershell
.\install.ps1 codex -Lang en -Role hw-pcb-implementation-en
```

```bash
bash install.sh codex --lang en --role hw-pcb-implementation-en
```

Restart the agent. The installed skill contains `SKILL.md` and `scripts/pcb.mjs`. For a source checkout, use `pcb/scripts/pcb.mjs`. The commands below run from the repository root.

- Use Node.js 22 or later. No npm dependencies are required. Put the JLCEDA Pro desktop CLI `lceda-pro` on PATH. The complete workflow requires [getPcbOrderUrl](https://prodocs.lceda.cn/cn/api/reference/pro-api.pcb_manufacturedata.getpcborderurl.html), introduced in 4.1.115. Check available methods with the local `doc api` command.
- **CLI** Run the commands below to select a live session. The session ID selects an editor and the PCB UUID identifies the board. Keep the same tab focused during each operation.
- **Native MCP** Register with `codex mcp add jlceda -- lceda-pro --mcp stdio`. Replace `--session $session` with `--mcp` and let the agent pass the full JavaScript output to the native invoke tool in the selected session. Printing the script does not touch the canvas. Use the actual execution result as evidence. See the [official CLI and MCP guide](https://prodocs.lceda.cn/public/docs/cli-for-ai.html).

```powershell
lceda-pro doctor
lceda-pro session list
lceda-pro doc api --class-name PCB_ManufactureData
$session = Read-Host 'Target session ID'
$tool = 'pcb/scripts/pcb.mjs'
node $tool --help
```

## From design to fabrication files

**1 · Establish the design baseline.** Starting with requirements, the agent uses native APIs to create the project, associate a schematic and PCB, and connect selected parts at their actual pin coordinates. For existing projects, start at the applicable step. The runner's `erc` performs a strict check on the focused schematic page. Run the first command on the schematic and the others on the PCB. For read-only PCB review, start at `inspect`.

```powershell
node $tool erc --session $session
$board = node $tool inspect --session $session | ConvertFrom-Json
$board | ConvertTo-Json -Depth 6
$pcb = $board.pcb
```

**2 · Apply the board constraints.** Agree on the permitted edits. Select the appropriate actions below with `--session` and `--pcb`. Use the board origin and mil. Convert millimeters by multiplying by 1000 and dividing by 25.4. Use UTF-8 JSON plans with the fields in `--help`.

| Action | Inputs and outcome |
| --- | --- |
| `import` | Import all changes from the schematic linked to the same Board and save. This skips the import dialog. Confirm the change set first, then refresh the IDs |
| `apply --plan` | Supply a plan path. Include outline, placements, traces, vias and pours as needed. The runner closes polygons. Place by primitive ID, then reread pad positions |
| `route --plan` | Supply a routing plan with engineConfig. The native ultra-fast engine retains existing copper. Configure layers, classes and skipNets from board rules and exclude critical nets |
| `status --job` | Pass the returned jobId. Wait for completed with no partial result before refilling copper. After a timeout, check state before repeating any write |
| `finish` | Rebuild all copper regions and save. Inspect the resulting coverage and returns |

Use these commands for the example pads and traces. Identify actual designators and primitive IDs in `$board.components` first. Skip all writes during read-only review.

```powershell
node $tool inspect --session $session --id ($board.components | Where-Object ref -eq 'D1').id
node $tool inspect --session $session --id ($board.components | Where-Object ref -eq 'R1').id
node $tool inspect --session $session --net LED_K
node $tool review --session $session --pcb $pcb
```

After edit approval, prepare the incremental plan from the actual board evidence. Run one step at a time and resolve any failure before proceeding.

```powershell
$plan = Read-Host 'Approved plan path for this board'
node $tool apply --session $session --pcb $pcb --plan $plan
node $tool finish --session $session --pcb $pcb
node $tool review --session $session --pcb $pcb
```

**3 · Review and hand off.** A failed DRC returns issues. Export and order each rerun strict DRC. After a pass, examine mechanical interference, current returns, current capacity and fabrication limits. Record open findings. Use a fresh directory within a project location allowed by the editor. Existing files are not overwritten.

```powershell
$dir = Read-Host 'Absolute fabrication output directory for this revision'
$rev = Read-Host 'Filename prefix including board name and revision'
node $tool export --session $session --pcb $pcb --dir $dir --rev $rev
```

| Output | Release evidence |
| --- | --- |
| Gerber ZIP | Inspect the closed outline, drills and slots, copper layers, solder mask and silkscreen in CAM. Revisit LED_K in the plotted copper |
| BOM XLSX | Match part numbers, quantities, assembly variant and excluded designators to the revision |
| Placement CSV | Match origin, units, bottom-side orientation and rotation to fitted parts |

## The final decision belongs to the user

Show the user the PCB UUID, revision, file list, review findings and fabrication parameters. **Only after explicit approval to upload this revision** run the next command. The native API generates order data from the active PCB independently of the exported ZIP. Repeat review, export and approval after any board edit.

```powershell
node $tool order --session $session --pcb $pcb --confirm-upload $pcb
```

`open-requested` records a request to open the page. A browser-capable agent can inspect the live form following the [JLC ordering guide](https://www.jlc.com/portal/q7i4041.html). Leave sign-in to the user. Fill only agreed fields and compare the preview, dimensions, quantity, layers, thickness, copper, mask, finish, special processes, quote and lead time. Report “page awaiting inspection” if the form is inaccessible.

**Stop at the last screen where parameters and costs can be reviewed before submission.** If the next action would create an order, stay on the current page. Leave submission and payment to the user. Only bare PCBs are in scope. No parts or assembly orders are initiated.
