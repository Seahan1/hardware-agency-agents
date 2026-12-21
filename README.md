# hardware-agency-agents

[English](./README.md) | [简体中文](./README.zh-CN.md)

![License](https://img.shields.io/badge/license-MIT-green)
![Skills](https://img.shields.io/badge/skills-64-blue)
![Domains](https://img.shields.io/badge/domains-10-orange)
![Language](https://img.shields.io/badge/language-bilingual-purple)

Are you already used to AI giving hardware advice with great confidence while clearly not understanding hardware at all?

If you are tired of suggestions like "just make the ground trace wider" or "place the capacitor anywhere first and tune it later", this repository is built for you.

`hardware-agency-agents` is an open-source library of hardware engineering skills. Choose a design or review role by responsibility, or use a specialized skill to analyze a datasheet, BOM, schematic, log or waveform and trace the result to its source.

This repository is inspired by the organizational clarity of strong skill libraries, and it now maintains synchronized Chinese and English skill documents around the actual files in this repository, with a focus on board-level constraints and production-oriented design thinking.

## 📚 Table of Contents

- [Quick Start](#-quick-start)
- [Public Notes](#-public-notes)
- [Overview](#-overview)
- [How To Use](#-how-to-use)
- [Repository Structure](#-repository-structure)
- [Specialized Skills](#-specialized-skills)
  - [Optional tool integrations](#optional-tool-integrations)
- [Skill Index](#-skill-index)
- [How To Choose A Skill](#-how-to-choose-a-skill)
- [What Makes This Repository Different](#-what-makes-this-repository-different)
- [License](#-license)
- [Contributing](#-contributing)

## ⚡ Quick Start

1. Choose the agent, language and role. This example installs only the English High-Speed PCB Engineer for Codex.

   Codex on macOS, Linux or Git Bash for Windows (one English role):

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/main/install.sh | bash -s -- codex --lang en --role 'High-Speed PCB Engineer'
   ```

   To install a tagged release, set `HARDWARE_AGENCY_REF`:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/v1.2.0/install.sh | HARDWARE_AGENCY_REF=v1.2.0 bash -s -- codex
   ```

   Claude Code:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/main/install.sh | bash -s -- claude-code
   ```

   On Windows, clone the repository and run the PowerShell installer:

   ```powershell
   git clone https://github.com/Seahan1/hardware-agency-agents.git
   cd hardware-agency-agents
   .\install.ps1 codex -Lang en -Role 'High-Speed PCB Engineer'
   ```

   For Claude Code, run `.\install.ps1 claude-code`. Set `HARDWARE_AGENCY_REF` to install a specific branch or tag.

   `--lang` / `-Lang` accepts `zh`, `en` or `all`. `--role` / `-Role` matches the exact display name (such as `High-Speed PCB Engineer`) or ID (such as `hw-high-speed-pcb-en`). Omit the role to install every skill in the selected language. Omit both filters to install all Chinese and English skills.

   Source Markdown stays organized by domain. Both installers use `name` as the directory name. For example, Claude Code loads the English board debug skill from `~/.claude/skills/hw-board-debug-en/SKILL.md`. After restarting, try `/hw-board-debug-en Analyze this reset during peripheral startup`. The Chinese ID is `hw-board-debug-zh`.

   Upgrades leave older directories prefixed with `hardware-agency-agents__` in place. Installing the same role again can expose two entries. For historical releases, use the installer from the same revision as `HARDWARE_AGENCY_REF`.

2. Pick the closest skill for your task from the index below.
3. Supply the inputs for a specialized skill or select a primary engineering role.
4. Add one or two adjacent skills when the task crosses domains.
5. Use the skill content to frame review comments, design constraints, debug hypotheses, and validation plans.

Suggested starting points:

- Board implementation: [PCB Hardware Engineer · JLCEDA Pro example and guide](./pcb/README.md)
- STM32 boards: `STM32 Hardware Engineer`
- Power design: `Power Hardware Engineer`
- EMC and corrective action: `EMC Hardware Engineer`
- Validation closure: `Hardware Validation Engineer`
- Hardware design review: choose the matching review skill from `hardware-design-review-validation/en/` before board release, EVT/DVT issue closure, or production introduction

## 📢 Public Notes

- This repository is a collection of hardware skill documents, not an official built-in library for any single agent platform
- The content is intended for role selection, design discussion, review guidance, and engineering analysis, not as an automatic guarantee of project correctness
- Users should still validate all conclusions against datasheets, standards, measurements, and project-specific constraints
- This repository is not officially affiliated with ST, TI, NXP, ADI, Altium, KiCad, or other vendors and platforms mentioned in hardware workflows

## 📦 Overview

- 51 hardware role skills, 8 hardware design review skills and 5 specialized skills, all available in English and Chinese
- 10 engineering domains
- Coverage across system architecture, PCB implementation, embedded hardware, power, thermal and mechanical co-design, EMC/compliance, validation, SoC/FPGA platforms, and communication interfaces
- Suitable for schematic review, PCB constraint analysis, hardware design review, debug work, validation planning, and production-readiness discussions

## 🧭 How To Use

For a specific file or measurement, start with [Specialized Skills](#-specialized-skills). For ongoing design or review work, choose a role by responsibility.

1. When the task boundary is clear, choose the most relevant skill as the primary role.
2. When the problem crosses domains, choose one primary skill and add one or two closely related supporting skills.
3. When the task is in review, validation, debug, or production handoff stages, prefer skills that emphasize constraints, verification, and deliverables instead of pure functional discussion.

Typical examples:

- STM32 control board schematic review: start with `STM32 Hardware Engineer`, optionally add `PCB Hardware Engineer` and `EMC Hardware Engineer`
- Buck converter stability and thermal analysis: start with `Power Hardware Engineer`
- High-speed board layout and impedance constraints: start with `High-Speed PCB Engineer` or `SI/PI Engineer`
- MCU power, reset, clock, or boot issues: start with `MCU Hardware Engineer`; use `Microcontroller Hardware Engineer` for peripheral interfaces and load drivers
- An EVT/DVT prototype round: use `EVT/DVT Engineer`; use `Hardware Validation Engineer` for cross-phase coverage and release criteria
- Hardware design review before board release or production introduction: start with the matching skill in `hardware-design-review-validation/en/`

## 🗂️ Repository Structure

```text
hardware-agency-agents/
├── hardware-agency-agents-en/
│   ├── PCB and Board-Level Implementation/
│   ├── Reliability EMC and Safety/
│   ├── Embedded Hardware/
│   ├── Digital Analog and Mixed-Signal/
│   ├── Testing and Validation/
│   ├── Power and Power Electronics/
│   ├── Chip Platforms and Low-Level Board Co-Design/
│   ├── Communication and Interfaces/
│   ├── System Architecture and Requirements/
│   └── Thermal and Mechanical Co-Design/
├── hardware-agency-agents-cn/
│   ├── PCB 与板级实现方向/
│   ├── 可靠性 EMC 安规方向/
│   ├── 嵌入式硬件方向/
│   ├── 数字-模拟-混合信号方向/
│   ├── 测试与验证方向/
│   ├── 电源与功率电子方向/
│   ├── 芯片平台与底层板级协同方向/
│   ├── 通信与接口方向/
│   ├── 系统架构与需求方向/
│   └── 热设计与结构协同方向/
├── pcb/
│   ├── README.md
│   ├── README.zh-CN.md
│   └── scripts/
├── hardware-specialized-skills/
│   ├── en/
│   └── cn/
└── hardware-design-review-validation/
    ├── en/
    └── cn/
```

Notes:

- `README.md` is the default English landing page
- `README.zh-CN.md` is the matching Simplified Chinese page
- `hardware-agency-agents-en` stores the English skill set
- `hardware-agency-agents-cn` stores the Chinese skill set
- `hardware-specialized-skills` contains standalone task guides in `cn/` and `en/`
- `hardware-design-review-validation` stores hardware design review skills in English and Chinese

## 🔬 Specialized Skills

Choose a task by the material you have and the decision you need. Each skill includes a worked example with the evidence behind the result and the limits of the conclusion.

| Specialized skill | What to provide | What you get |
| --- | --- | --- |
| [Datasheet Extraction and Component Substitution](./hardware-specialized-skills/en/Datasheet%20Extraction%20and%20Component%20Substitution.md) | Two datasheets, operating conditions and limits | Compare guaranteed parameters, sources, margins and substitution blockers |
| [BOM Audit](./hardware-specialized-skills/en/BOM%20Audit.md) | CSV or XLSX and assembly variant | Locate conflicting assignments, quantity errors, omissions and DNP mismatches |
| [Schematic Review](./hardware-specialized-skills/en/Schematic%20Review.md) | Schematic, netlist and assembly table | Trace findings and closure criteria to sheets, designators, pins and nets |
| [Log Analysis Assistant](./hardware-agency-agents-en/Embedded%20Hardware/Embedded%20Log%20Analysis%20Engineer.md) | Serial or system logs from multiple boots | Align events, count retries by session and separate timeout paths from truncated captures |
| [Oscilloscope Waveform Analysis](./hardware-specialized-skills/en/Oscilloscope%20Waveform%20Analysis.md) | Waveform CSV, channels and measurement window | Recalculate edge timing, overshoot, ripple and channel delay from samples |

**Try it**　Give `BOM Audit` the assembly table and the designator list for the same revision. Ask “The total quantity for variant A matches. Why does the assembler still report missing parts? List duplicate and missing positions with source rows.”

Select it with `--lang en --role 'BOM Audit'` or `-Lang en -Role 'BOM Audit'` in PowerShell. Log Analysis Assistant retains its Embedded Hardware source path and display name. Its installation ID is `hw-log-analysis-en`.

### Optional tool integrations

Datasheet, BOM and schematic reviews work directly with the files you supply. To extract design data, choose the tool for your project. Connect the catalog only for part information, pricing or availability.

| Tool | Setup | Evidence available to the skill |
| --- | --- | --- |
| [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html) | Install KiCad, run `kicad-cli version` in the agent's terminal and specify the saved root `.kicad_sch` and assembly variant | BOM, pin-level netlist and ERC report. Examples use KiCad 10 |
| [JLCEDA Pro MCP](https://prodocs.lceda.cn/cn/api/guide/cli.html) | Use the desktop client V4.1.70 or later, open the target schematic and register `lceda-pro --mcp stdio` with the agent | Components, pins, netlist, BOM and schematic DRC in the selected project. Some export and check APIs are in beta and vary by client version |
| [LCSC MCP](https://www.szlcsc.com/lc_agent.html) | Follow the catalog's client setup instructions and keep the API key in local credential settings | Candidates, manufacturer datasheets, price breaks and stock at lookup time |

For example, with `lceda-pro` on PATH, register the JLCEDA service using the [Codex CLI](https://developers.openai.com/codex/mcp/).

```sh
codex mcp add jlceda -- lceda-pro --mcp stdio
codex mcp list
```

These three skills read the design and generate analysis files. Catalog queries use only the necessary public part information and quantities. Reports distinguish checks performed, supplied evidence and information still missing.

> Use Schematic Review on U7's MODE pin in the open JLCEDA project. Trace the pull-down through the netlist, check whether it is fitted in variant B and retrieve U7's manufacturer datasheet through LCSC. Report the evidence and gaps for connectivity, assembly and sampling conditions separately.

## 🧰 Skill Index

### PCB and Board-Level Implementation (11)

| Skill | Focus |
| --- | --- |
| [DFA Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/DFA%20Engineer.md) | Design for assembly, soldering risk, component spacing, orientation, and reworkability |
| [DFM Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/DFM%20Engineer.md) | Design for manufacturability, process limits, panelization, via process, and fabrication data review |
| [Electronic Component Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/Electronic%20Component%20Engineer.md) | BOM component qualification, approved alternates, lifecycle changes, and traceable release decisions |
| [Hardware Design for Test Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/Hardware%20Design%20for%20Test%20Engineer.md) | Board-side test access, observability, fault coverage, and ICT/FCT interface constraints before release |
| [PCB Layout Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/PCB%20Layout%20Engineer.md) | Layout and routing quality, stackup planning, constraints, impedance, vias, and return paths |
| [PCB Footprint Library Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/PCB%20Footprint%20Library%20Engineer.md) | Footprint library quality, pad rules, 3D models, and naming standards |
| [PCB Hardware Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/PCB%20Hardware%20Engineer.md) | [JLCEDA Pro workflow](./pcb/README.md) · Place and route, review the design, export Gerbers and open the PCB order page with permission |
| [SI/PI Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/SI-PI%20Engineer.md) | Signal integrity and power integrity modeling, simulation, diagnosis, and correction |
| [RF Hardware Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/RF%20Hardware%20Engineer.md) | RF front-end implementation, impedance matching, antenna coordination, and RF debug |
| [Hardware Process Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/Hardware%20Process%20Engineer.md) | SMT/DIP process, manufacturing introduction, and process coordination |
| [High-Speed PCB Engineer](./hardware-agency-agents-en/PCB%20and%20Board-Level%20Implementation/High-Speed%20PCB%20Engineer.md) | High-speed board constraints, differential routing, length matching, impedance, and crosstalk control |

### Reliability, EMC, and Compliance (8)

| Skill | Focus |
| --- | --- |
| [EMC Hardware Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/EMC%20Hardware%20Engineer.md) | EMC design, diagnosis, and closure from board level to system level |
| [EMI Remediation Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/EMI%20Remediation%20Engineer.md) | EMI problem localization, interference source analysis, and corrective actions |
| [ESD Protection Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/ESD%20Protection%20Engineer.md) | ESD protection schemes, TVS selection, discharge paths, and interface protection |
| [Failure Analysis Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/Failure%20Analysis%20Engineer.md) | Failure reproduction, root cause analysis, component failure modes, and stress-related faults |
| [Safety Compliance Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/Safety%20Compliance%20Engineer.md) | Electrical safety design, insulation boundaries, risk assessment, and certification preparation |
| [Environmental Test Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/Environmental%20Test%20Engineer.md) | Temperature, vibration, drop, aging, and environmental stress testing |
| [Hardware Reliability Engineer](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/Hardware%20Reliability%20Engineer.md) | Derating, lifetime, thermal stress, environmental robustness, and MTBF-related methods |
| [Certification Engineer (CE FCC UL and More)](./hardware-agency-agents-en/Reliability%20EMC%20and%20Safety/Certification%20Engineer%20-%20CE%20FCC%20UL%20and%20More.md) | Regulatory certification documents, lab coordination, and corrective support |

### Embedded Hardware (7)

| Skill | Focus |
| --- | --- |
| [MCU Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/MCU%20Hardware%20Engineer.md) | MCU minimum system, reset, clocks, download interface, and board debug |
| [Microcontroller Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Microcontroller%20Hardware%20Engineer.md) | Single-chip control hardware, buses, logic levels, pull-up/down handling, and protection |
| [Embedded Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Embedded%20Hardware%20Engineer.md) | Board-level embedded hardware with MCU/MPU peripherals, interfaces, power, and joint debug |
| [Embedded Systems Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Embedded%20Systems%20Hardware%20Engineer.md) | Complex embedded platforms, DDR, Flash, buses, timing, and system architecture |
| [Industrial Control Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Industrial%20Control%20Hardware%20Engineer.md) | Industrial anti-interference, isolation, surge, lightning, and wide-temperature design |
| [Control Board Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Control%20Board%20Hardware%20Engineer.md) | Controller main boards, functional boards, drive/protection design, and bring-up |
| [Automation Control Hardware Engineer](./hardware-agency-agents-en/Embedded%20Hardware/Automation%20Control%20Hardware%20Engineer.md) | Automation control hardware, IO, relays, industrial buses, drives, and sensing |

### Digital / Analog / Mixed-Signal (7)

| Skill | Focus |
| --- | --- |
| [STM32 Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/STM32%20Hardware%20Engineer.md) | STM32 minimum system, Boot, SWD, ADC reference, and peripheral board design |
| [Low-Power Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/Low-Power%20Hardware%20Engineer.md) | Battery-powered low-power planning, sleep/wake design, and power budgeting |
| [Signal Chain Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/Signal%20Chain%20Hardware%20Engineer.md) | Sensor-to-processor signal conditioning, filtering, isolation, and error-chain analysis |
| [Digital Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/Digital%20Hardware%20Engineer.md) | Digital logic, timing constraints, interfaces, board implementation, and debug |
| [Mixed-Signal Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/Mixed-Signal%20Hardware%20Engineer.md) | Mixed-signal partitioning, grounding, sampling synchronization, and interference control |
| [Analog Hardware Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/Analog%20Hardware%20Engineer.md) | Op-amp circuits, filtering, signal conditioning, noise, and stability analysis |
| [High-Speed Digital Circuit Engineer](./hardware-agency-agents-en/Digital%20Analog%20and%20Mixed-Signal/High-Speed%20Digital%20Circuit%20Engineer.md) | High-speed interfaces, timing margin, reference planes, and board-level debug |

### Testing and Validation (6)

| Skill | Focus |
| --- | --- |
| [EVT/DVT Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/EVT-DVT%20Engineer.md) | Engineering sample validation, risk identification, and maturity judgment |
| [Lab Test Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/Lab%20Test%20Engineer.md) | Lab instruments, execution discipline, data capture, and repeatability |
| [Board-Level Debug Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/Board-Level%20Debug%20Engineer.md) | Power-up, clocks, reset, interfaces, and fault localization |
| [Hardware Test Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/Hardware%20Test%20Engineer.md) | Functional, performance, boundary, and stability testing |
| [Hardware Validation Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/Hardware%20Validation%20Engineer.md) | Validation planning, defect closure, and EVT/DVT/PVT gate decisions |
| [Automated Test Hardware Engineer](./hardware-agency-agents-en/Testing%20and%20Validation/Automated%20Test%20Hardware%20Engineer.md) | Test fixtures, interface control, production test links, and automation platforms |

### Power and Power Electronics (5)

| Skill | Focus |
| --- | --- |
| [BMS Hardware Engineer](./hardware-agency-agents-en/Power%20and%20Power%20Electronics/BMS%20Hardware%20Engineer.md) | Cell sensing, balancing, protection, high-voltage safety, and isolated communication |
| [Energy Storage Hardware Engineer](./hardware-agency-agents-en/Power%20and%20Power%20Electronics/Energy%20Storage%20Hardware%20Engineer.md) | Energy storage modules, power conversion, protection, and thermal management |
| [Power Electronics Engineer](./hardware-agency-agents-en/Power%20and%20Power%20Electronics/Power%20Electronics%20Engineer.md) | Mid/high-power conversion, gate drive, magnetics, thermal design, and loss analysis |
| [Motor Drive Hardware Engineer](./hardware-agency-agents-en/Power%20and%20Power%20Electronics/Motor%20Drive%20Hardware%20Engineer.md) | Half-bridge/full-bridge topology, current sensing, protection, and motor-drive control boards |
| [Power Hardware Engineer](./hardware-agency-agents-en/Power%20and%20Power%20Electronics/Power%20Hardware%20Engineer.md) | AC/DC, DC/DC, LDO, power trees, compensation, thermal design, and protection strategies |

### Platform and Low-Level Board Coordination (4)

| Skill | Focus |
| --- | --- |
| [CPLD Engineer](./hardware-agency-agents-en/Chip%20Platforms%20and%20Low-Level%20Board%20Co-Design/CPLD%20Engineer.md) | Basic programmable logic, interface conversion, IO levels, timing, and configuration |
| [FPGA Hardware Engineer](./hardware-agency-agents-en/Chip%20Platforms%20and%20Low-Level%20Board%20Co-Design/FPGA%20Hardware%20Engineer.md) | FPGA power rails, clocks, configuration, multi-voltage domains, and high-speed IO |
| [SoC Hardware Platform Engineer](./hardware-agency-agents-en/Chip%20Platforms%20and%20Low-Level%20Board%20Co-Design/SoC%20Hardware%20Platform%20Engineer.md) | SoC/MPU platforms, DDR, power sequencing, PMIC coordination, and boot configuration |
| [Chip Applications Engineer (Hardware-Focused FAE AE)](./hardware-agency-agents-en/Chip%20Platforms%20and%20Low-Level%20Board%20Co-Design/Chip%20Applications%20Engineer%20-%20Hardware%20Focused%20FAE%20AE.md) | Application support, reference design adaptation, and customer-facing hardware analysis |

### Communication and Interfaces (1)

| Skill | Focus |
| --- | --- |
| [Communications Hardware Engineer](./hardware-agency-agents-en/Communication%20and%20Interfaces/Communications%20Hardware%20Engineer.md) | Communication boards, high-speed interfaces, link debug, transmission lines, and EMC-aware design |

### System Architecture and Requirements (1)

| Skill | Focus |
| --- | --- |
| [Hardware System Architecture and Requirements Engineer](./hardware-agency-agents-en/System%20Architecture%20and%20Requirements/Hardware%20System%20Architecture%20and%20Requirements%20Engineer.md) | Product requirements, subsystem allocation, shared budgets, interface contracts, and verification ownership |

### Thermal and Mechanical Co-Design (1)

| Skill | Focus |
| --- | --- |
| [Hardware Thermal and Mechanical Co-Design Engineer](./hardware-agency-agents-en/Thermal%20and%20Mechanical%20Co-Design/Hardware%20Thermal%20and%20Mechanical%20Co-Design%20Engineer.md) | Product heat paths, enclosure and cooling interfaces, thermal models, and correlated measurements |


### Hardware Design Review and Validation (8 roles, 16 files)

#### English Review Skills (8)

| Skill | Focus |
| --- | --- |
| [PCB and Board-Level Design Review Engineer](./hardware-design-review-validation/en/PCB%20and%20Board-Level%20Design%20Review%20Engineer.md) | Board implementation review for schematics, PCB layout, stackup, impedance, manufacturing data, and test points |
| [Reliability EMC and Safety Design Review Engineer](./hardware-design-review-validation/en/Reliability%20EMC%20and%20Safety%20Design%20Review%20Engineer.md) | Risk review for derating, temperature rise, ESD, surge, EMC, safety distances, and certification data |
| [Embedded Hardware Design Review Engineer](./hardware-design-review-validation/en/Embedded%20Hardware%20Design%20Review%20Engineer.md) | Review for MCU/MPU minimum systems, reset and clock circuits, boot configuration, interfaces, and debug access |
| [Digital Analog and Mixed-Signal Design Review Engineer](./hardware-design-review-validation/en/Digital%20Analog%20and%20Mixed-Signal%20Design%20Review%20Engineer.md) | Review for high-speed digital, analog chains, ADC/DAC, references, noise, and crosstalk |
| [Testing and Validation Review Engineer](./hardware-design-review-validation/en/Testing%20and%20Validation%20Review%20Engineer.md) | Review for EVT, DVT, PVT, test coverage, sample size, data records, and issue closure |
| [Power and Power Electronics Design Review Engineer](./hardware-design-review-validation/en/Power%20and%20Power%20Electronics%20Design%20Review%20Engineer.md) | Review for power trees, power stages, loops, ripple, transients, protection, thermal behavior, and EMI |
| [Chip Platform and Board Co-Design Review Engineer](./hardware-design-review-validation/en/Chip%20Platform%20and%20Board%20Co-Design%20Review%20Engineer.md) | Review for SoC, FPGA, DDR, PMIC, boot chains, and reference-design adaptation |
| [Communications and Interface Design Review Engineer](./hardware-design-review-validation/en/Communications%20and%20Interface%20Design%20Review%20Engineer.md) | Review for Ethernet, USB, CAN, RS485, LVDS, connectors, cables, and interface protection |

#### Chinese Review Skills (8)

| Skill | Focus |
| --- | --- |
| [PCB与板级实现评审工程师](./hardware-design-review-validation/cn/PCB%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向原理图、PCB、叠层、阻抗、制造资料和测试点的板级实现评审 |
| [可靠性EMC安规评审工程师](./hardware-design-review-validation/cn/%E5%8F%AF%E9%9D%A0%E6%80%A7EMC%E5%AE%89%E8%A7%84%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向降额、温升、ESD、浪涌、EMC、安规距离和认证资料的风险评审 |
| [嵌入式硬件评审工程师](./hardware-design-review-validation/cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向 MCU/MPU 最小系统、复位时钟、启动配置、接口和调试入口的评审 |
| [数字模拟混合信号评审工程师](./hardware-design-review-validation/cn/%E6%95%B0%E5%AD%97%E6%A8%A1%E6%8B%9F%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向高速数字、模拟链路、ADC/DAC、参考源、噪声和串扰的评审 |
| [测试与验证评审工程师](./hardware-design-review-validation/cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向 EVT、DVT、PVT、测试覆盖、样本量、数据记录和问题闭环的评审 |
| [电源与功率电子评审工程师](./hardware-design-review-validation/cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向电源树、功率级、环路、纹波、瞬态、保护、热和 EMI 的评审 |
| [芯片平台与板级协同评审工程师](./hardware-design-review-validation/cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向 SoC、FPGA、DDR、PMIC、启动链路和参考设计落地的评审 |
| [通信与接口评审工程师](./hardware-design-review-validation/cn/%E9%80%9A%E4%BF%A1%E4%B8%8E%E6%8E%A5%E5%8F%A3%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | Chinese-language hardware design review skill: 面向以太网、USB、CAN、RS485、LVDS、连接器、线缆和接口保护的评审 |

## 🎯 How To Choose A Skill

If your task is mainly about the following areas, start here:

- Schematic-to-board implementation: `PCB Hardware Engineer`, `PCB Layout Engineer`, `High-Speed PCB Engineer`
- Product requirements and subsystem budgets: `Hardware System Architecture and Requirements Engineer`
- Product heat paths, enclosure and cooling interfaces: `Hardware Thermal and Mechanical Co-Design Engineer`
- Board test access before layout release: `Hardware Design for Test Engineer`
- BOM substitutions, component approval, and supplier changes: `Electronic Component Engineer`
- Control boards and embedded platforms: `MCU Hardware Engineer`, `STM32 Hardware Engineer`, `Embedded Systems Hardware Engineer`
- Precision analog and signal-chain work: `Analog Hardware Engineer`, `Signal Chain Hardware Engineer`, `Mixed-Signal Hardware Engineer`
- Power, storage, and drives: `Power Hardware Engineer`, `Power Electronics Engineer`, `Motor Drive Hardware Engineer`, `BMS Hardware Engineer`
- Compliance, reliability, and corrective work: `EMC Hardware Engineer`, `Safety Compliance Engineer`, `Hardware Reliability Engineer`, `Certification Engineer (CE FCC UL and More)`
- Debug and validation closure: `Board-Level Debug Engineer`, `Hardware Test Engineer`, `Hardware Validation Engineer`, `EVT/DVT Engineer`
- Board-release, design-review, EVT/DVT issue-closure, and production-introduction reviews: use the matching `Hardware Design Review and Validation` skill

For commonly overlapping roles, choose the primary owner by the decision being made:

| Decision | Primary role | Shift ownership when |
| --- | --- | --- |
| MCU minimum system / peripheral driver / STM32-specific limit / whole embedded board | `MCU Hardware Engineer` / `Microcontroller Hardware Engineer` / `STM32 Hardware Engineer` / `Embedded Hardware Engineer` | The main evidence and design object move to another of these boundaries |
| Whole-board release / physical routing / high-speed channel geometry / quantified SI or PI margin | `PCB Hardware Engineer` / `PCB Layout Engineer` / `High-Speed PCB Engineer` / `SI/PI Engineer` | A specialist model or independent release review is needed |
| EMC plan / measured emissions failure / port ESD / certification route | `EMC Hardware Engineer` / `EMI Remediation Engineer` / `ESD Protection Engineer` / `Certification Engineer (CE FCC UL and More)` | The task changes from design risk to failure localization or formal approval |
| Lab measurement / test case / one EVT-DVT build / cross-phase verification | `Lab Test Engineer` / `Hardware Test Engineer` / `EVT/DVT Engineer` / `Hardware Validation Engineer` | The required output changes from raw data to coverage or a phase decision |
| Product power tree / switching power stage / motor inverter | `Power Hardware Engineer` / `Power Electronics Engineer` / `Motor Drive Hardware Engineer` | Load-specific power-stage or motor fault behavior becomes the main risk |

### Select by project stage

| Stage | Start with | Handoff or supporting role |
| --- | --- | --- |
| Requirements and architecture | `Hardware System Architecture and Requirements Engineer` | Domain owners receive budgets, interfaces, and verification responsibilities |
| Schematic and PCB | The relevant circuit or board role | `Hardware Design for Test Engineer` plans access before layout release; the matching review role checks the release evidence |
| Bring-up, EVT, and DVT | `Board-Level Debug Engineer` or `EVT/DVT Engineer`, according to the task | `Hardware Test Engineer` executes cases; `Hardware Validation Engineer` owns cross-phase coverage and gate criteria |
| PVT and production introduction | `Hardware Validation Engineer` and manufacturing roles | `Electronic Component Engineer` controls approved alternates; automated test owns fixtures and platforms |
| Field failure | `Failure Analysis Engineer` | Bring in the affected design, EMC, or process role after the failure mechanism is supported by evidence |

Design roles propose and implement changes. Review roles independently grade findings and check closure evidence; selecting both does not transfer design ownership to the reviewer.

## ✨ What Makes This Repository Different

- It is organized by real hardware roles rather than by abstract knowledge topics
- It emphasizes engineering rules, constraints, verification logic, and deliverables instead of glossary-style descriptions
- It covers a full lifecycle from design and review to debug, validation, and production handoff
- It can be used both as an agent role library and as an internal capability map for hardware teams

## ⚖️ License

This repository is released under the [MIT License](./LICENSE). You may copy, modify, distribute, and use it commercially, as long as the original copyright and license notice are preserved.

## 🤝 Contributing

If you want to add skills, expand domains, refine role boundaries, or improve repository structure, read [CONTRIBUTING.md](./CONTRIBUTING.md) first.

Before submitting changes, keep these standards in mind:

- Skill names should be clear and role boundaries should be explicit
- Put `name` and `description` in frontmatter and the display name and stages under `metadata`
- Content should emphasize constraints, workflows, deliverables, and application scope
- Do not submit internal company materials, customer-sensitive content, or copyrighted assets you do not own
