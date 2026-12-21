# hardware-agency-agents

[English](./README.md) | [简体中文](./README.zh-CN.md)

![License](https://img.shields.io/badge/license-MIT-green)
![Skills](https://img.shields.io/badge/skills-64-blue)
![Domains](https://img.shields.io/badge/domains-10-orange)
![Language](https://img.shields.io/badge/language-bilingual-purple)

作为硬件工程师，你是否已经习惯了不懂硬件的 AI 一本正经地建议你“把地线加粗一点试试”“这个电容先随便放过去再调”？

如果你也厌倦了这种脱离约束、脱离物理机制、脱离量产现实的建议，那么这个仓库就是为你准备的。

这个仓库提供两种硬件研发入口。按工程职责选择设计或评审角色，或把手册、BOM、原理图、日志和波形交给对应的专项 Skill，获得带出处和判断依据的分析结果。

这个仓库借鉴了优秀 skill 仓库的入口组织方式，当前同时维护中英文两套 skill 文档，默认首页为英文版 README，并可随时切换到中文页，整体内容围绕本仓库实际文件组织，强调板级工程约束和量产导向。

## 📚 目录导航

- [快速开始](#-快速开始)
- [公开发布说明](#-公开发布说明)
- [仓库概览](#-仓库概览)
- [适合怎么用](#-适合怎么用)
- [目录结构](#-目录结构)
- [专项 Skill](#-专项-skill)
  - [可选工具接入](#可选工具接入)
- [Skill Index](#-skill-index)
- [如何选择合适的 Skill](#-如何选择合适的-skill)
- [这套仓库的特点](#-这套仓库的特点)
- [许可证](#-许可证)
- [贡献方式](#-贡献方式)

## ⚡ 快速开始

1. 选择安装目标、语言和角色。例如，只为 Codex 安装中文版「高速PCB工程师」。

   macOS、Linux 或 Windows Git Bash：只为 Codex 安装中文版「高速PCB工程师」。

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/main/install.sh | bash -s -- codex --lang zh --role '高速PCB工程师'
   ```

   安装指定版本时，可以设置 `HARDWARE_AGENCY_REF`：

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/v1.2.0/install.sh | HARDWARE_AGENCY_REF=v1.2.0 bash -s -- codex
   ```

   Claude Code：

   ```bash
   curl -fsSL https://raw.githubusercontent.com/Seahan1/hardware-agency-agents/main/install.sh | bash -s -- claude-code
   ```

   Windows 用户可以克隆仓库后运行 PowerShell 安装脚本：

   ```powershell
   git clone https://github.com/Seahan1/hardware-agency-agents.git
   cd hardware-agency-agents
   .\install.ps1 codex -Lang zh -Role '高速PCB工程师'
   ```

   安装到 Claude Code 时运行 `.\install.ps1 claude-code`。设置 `HARDWARE_AGENCY_REF` 可以指定分支或标签。

   `--lang` / `-Lang` 可选 `zh`、`en` 或 `all`。`--role` / `-Role` 精确匹配显示名（如 `高速PCB工程师`）或标识符（如 `hw-high-speed-pcb-zh`）。省略角色参数时安装所选语言的全部 Skill。省略两个筛选参数时安装全部中英文 Skill。

   仓库保留按领域组织的 Markdown 源文件。两套安装器按 `name` 创建目录。例如在 Claude Code 中，中文版板级调试安装到 `~/.claude/skills/hw-board-debug-zh/SKILL.md`。重启后可输入 `/hw-board-debug-zh 分析这次外设启动时的复位记录`。英文版使用 `hw-board-debug-en`。

   升级时，安装器保留旧版 `hardware-agency-agents__` 前缀目录，重复安装同一角色可能出现两个入口。安装历史版本请使用同一版本的安装脚本和 `HARDWARE_AGENCY_REF`。

2. 先从下面索引里找到最接近你任务的 skill。
3. 按专项 Skill 的输入要求提供资料，或选择一个主工程角色。
4. 如果问题跨领域，再补充 1 到 2 个相邻 skill 联合判断。
5. 用 skill 内容来组织评审意见、设计约束、调试假设和验证计划。

推荐起点：

- 板级实现：[PCB硬件工程师 · 嘉立创 EDA 实例与操作指南](./pcb/README.zh-CN.md)
- STM32 控制板：`STM32硬件工程师`
- 电源设计：`电源硬件工程师`
- EMC 与整改：`EMC硬件工程师`
- 验证闭环：`硬件验证工程师`
- 硬件设计评审：投板前评审、EVT/DVT 问题闭环或量产导入前评审时，从 `hardware-design-review-validation/cn/` 选择对应评审 skill

## 📢 公开发布说明

- 本仓库是硬件研发场景下的 skill 文档集合，不是任何单一 Agent 平台的官方内置仓库
- 这些内容用于角色切换、设计讨论、评审约束和工程分析，不构成对具体项目结论的自动担保
- 使用者仍需结合器件手册、标准规范、实测数据和项目边界自行验证
- 本仓库与 ST、TI、NXP、ADI、Altium、KiCad 及其他厂商或平台无官方从属关系

## 📦 仓库概览

- 51 个硬件角色 skill、8 个硬件设计评审 skill 和 5 个专项 Skill，均提供中英文版本
- 10 个专业方向
- 覆盖系统架构、PCB、嵌入式硬件、电源、热设计与结构协同、EMC/安规、验证测试、SoC/FPGA、通信接口等核心领域
- 适合用于方案评审、原理图检查、PCB 约束梳理、硬件设计评审、调试定位、验证策划、量产导入与跨团队协作

## 🧭 适合怎么用

分析一份具体资料时，从[专项 Skill](#-专项-skill)开始。需要持续参与设计或评审时，按职责选角色。

1. 当任务边界明确时，直接选择对应 skill 作为主角色。
2. 当问题跨领域时，先选主 skill，再补充 1 到 2 个强相关 skill 联合分析。
3. 当任务进入设计评审、问题闭环或量产导入阶段时，优先使用强调约束、验证和工程输出的 skill，而不是只看功能实现。

典型示例：

- 做 STM32 控制板原理图评审：优先使用 `STM32硬件工程师`，必要时补充 `PCB硬件工程师` 与 `EMC硬件工程师`
- 做 Buck 电源稳定性与热设计分析：优先使用 `电源硬件工程师`
- 做高速板卡布局与阻抗约束梳理：优先使用 `高速PCB工程师` 或 `SI/PI工程师`
- 做 MCU 供电、复位、时钟或启动问题：优先使用 `MCU硬件工程师`；外围接口与负载驱动使用 `单片机硬件工程师`
- 做某轮 EVT/DVT 样机验证：使用 `EVT/DVT工程师`；跨阶段覆盖与放行准则使用 `硬件验证工程师`
- 做投板前评审或量产导入前评审：优先使用 `hardware-design-review-validation/cn/` 下对应方向的评审 skill

## 🗂️ 目录结构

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

说明：

- `README.md` 是默认英文首页
- `README.zh-CN.md` 是对应的简体中文页面
- `hardware-agency-agents-en` 保存英文版 skill 文档
- `hardware-agency-agents-cn` 保存中文版 skill 文档
- `hardware-specialized-skills` 按 `cn/` 和 `en/` 存放独立专项文档
- `hardware-design-review-validation` 集中保存中英文硬件设计评审 skill

## 🔬 专项 Skill

手上已有工程资料时，按要解决的问题选一项。每个专项都包含带数据的示例，展示如何从输入得到结论，以及缺少哪些证据时需要暂缓判断。

| 专项 Skill | 提供的资料 | 可以得到的结果 |
| --- | --- | --- |
| [Datasheet 参数提取与器件替代分析](./hardware-specialized-skills/cn/Datasheet%20%E5%8F%82%E6%95%B0%E6%8F%90%E5%8F%96%E4%B8%8E%E5%99%A8%E4%BB%B6%E6%9B%BF%E4%BB%A3%E5%88%86%E6%9E%90.md) | 两份手册、工况与限值 | 提取同工况参数，标明出处、裕量和替代障碍 |
| [BOM 智能审查](./hardware-specialized-skills/cn/BOM%20%E6%99%BA%E8%83%BD%E5%AE%A1%E6%9F%A5.md) | CSV 或 XLSX、装配选项 | 定位位号冲突、数量差异、漏件和 DNP 错配 |
| [原理图专项审查](./hardware-specialized-skills/cn/%E5%8E%9F%E7%90%86%E5%9B%BE%E4%B8%93%E9%A1%B9%E5%AE%A1%E6%9F%A5.md) | 原理图、网表、装配表 | 按页、位号、引脚和网络列出问题与关闭条件 |
| [日志分析助手](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E5%B5%8C%E5%85%A5%E5%BC%8F%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 多次启动的串口或系统日志 | 对齐时间，按会话统计重试，区分超时路径和截断记录 |
| [示波器波形数据分析](./hardware-specialized-skills/cn/%E7%A4%BA%E6%B3%A2%E5%99%A8%E6%B3%A2%E5%BD%A2%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90.md) | 波形 CSV、通道与测量窗口 | 从原始样点复算边沿时间、过冲、纹波和通道延迟 |

**试用示例**　把装配表和同版位号清单交给 `BOM 智能审查`，提出“选项 A 的数量合计正确，为什么贴片厂仍报缺件？请列出重复和缺失的位号，标明来源行号。”

按名称安装时可用 `--lang zh --role 'BOM 智能审查'` 或 PowerShell 的 `-Lang zh -Role 'BOM 智能审查'`。日志分析助手保留原来的嵌入式硬件源码路径和角色名，安装标识符为 `hw-log-analysis-zh`。

### 可选工具接入

手册分析、BOM 审查和原理图审查可以直接使用你提供的文件。需要从工程取数时，按设计来源选择工具。只有查询器件资料、价格或库存时才需要商城服务。

| 工具 | 准备工作 | 可交给 Skill 的证据 |
| --- | --- | --- |
| [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html) | 安装 KiCad，在 Agent 的终端运行 `kicad-cli version`，指定已保存的根 `.kicad_sch` 和装配选项 | BOM、引脚网表、ERC 报告。命令示例按 KiCad 10 编写 |
| [嘉立创 EDA MCP](https://prodocs.lceda.cn/cn/api/guide/cli.html) | 使用专业版桌面客户端 V4.1.70 或以上，打开目标原理图，将 `lceda-pro --mcp stdio` 注册到 Agent | 当前工程的器件、引脚、网表、BOM 和原理图 DRC。部分导出和检查 API 处于 Beta 阶段，以本机版本为准 |
| [立创商城 MCP](https://www.szlcsc.com/lc_agent.html) | 按商城的接入指引配置客户端，API Key 只放在本地凭据配置中 | 候选料、原厂手册、查询时的阶梯价和可用库存 |

例如，在 `lceda-pro` 已加入 PATH 的电脑上，可用 [Codex CLI](https://developers.openai.com/codex/mcp/) 注册嘉立创 EDA 服务。

```sh
codex mcp add jlceda -- lceda-pro --mcp stdio
codex mcp list
```

三个专项只读取设计和生成分析文件。向商城查询时只发送必要的公开器件信息和数量。报告会区分已执行的检查、用户提供的资料和未取得的证据。

> 用原理图专项审查检查嘉立创 EDA 当前工程中 U7 的 MODE 引脚。沿网表追踪下拉电阻，核对选项 B 的实装状态，再用立创商城查询 U7 的原厂手册。分别列出连接、装配、采样条件的证据和缺口。

## 🧰 Skill Index

### PCB 与板级实现方向（11）

| Skill | 定位 |
| --- | --- |
| [DFA工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/DFA%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 可装配性设计优化，关注焊接风险、器件间距、装配方向与返修性 |
| [DFM工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/DFM%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 可制造性审查与制造规则分析，覆盖工艺边界与投板数据检查 |
| [电子元器件工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/%E7%94%B5%E5%AD%90%E5%85%83%E5%99%A8%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | BOM 器件准入、替代料验证、生命周期变更与可追溯放行 |
| [硬件可测试性工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E5%8F%AF%E6%B5%8B%E8%AF%95%E6%80%A7%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 投板前测试访问、可观测性、故障覆盖与 ICT/FCT 接口约束 |
| [PCB Layout工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/PCB%20Layout%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 布局布线设计与约束管理，强调层叠、阻抗、过孔与回流路径 |
| [PCB封装库工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/PCB%E5%B0%81%E8%A3%85%E5%BA%93%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 器件封装库、焊盘规则、3D 模型与标准化命名体系建设 |
| [PCB硬件工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/PCB%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | [嘉立创 EDA 专业版实操](./pcb/README.zh-CN.md) · 布局布线、设计审查、Gerber 导出，经授权进入 PCB 下单确认页 |
| [SI/PI工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/SIPI%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 信号完整性与电源完整性建模、仿真、定位与整改 |
| [射频硬件工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/%E5%B0%84%E9%A2%91%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | RF 前端、阻抗匹配、天线协同与射频调试 |
| [硬件工艺工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E5%B7%A5%E8%89%BA%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | SMT/DIP、焊接工艺、制造导入与失效协同 |
| [高速PCB工程师](./hardware-agency-agents-cn/PCB%20%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E6%96%B9%E5%90%91/%E9%AB%98%E9%80%9FPCB%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 高速板卡设计、差分等长、阻抗与串扰控制 |

### 可靠性 EMC 安规方向（8）

| Skill | 定位 |
| --- | --- |
| [EMC硬件工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/EMC%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | EMC 设计、整改与板级到系统级闭环 |
| [EMI整改工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/EMI%E6%95%B4%E6%94%B9%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | EMI 问题定位、干扰源分析与高频整改落地 |
| [ESD防护工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/ESD%E9%98%B2%E6%8A%A4%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 静电防护方案、TVS 选型、泄放路径与接口保护 |
| [失效分析工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/%E5%A4%B1%E6%95%88%E5%88%86%E6%9E%90%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 故障复现、根因定位、器件失效与应力分析 |
| [安规工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/%E5%AE%89%E8%A7%84%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 电气安全设计、绝缘边界、风险评估与认证准备 |
| [环境测试工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/%E7%8E%AF%E5%A2%83%E6%B5%8B%E8%AF%95%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 高低温、振动、跌落、老化等环境应力测试 |
| [硬件可靠性工程师](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E5%8F%AF%E9%9D%A0%E6%80%A7%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 降额、寿命、温升、应力与 MTBF 相关设计方法 |
| [认证工程师（CE/FCC/UL等）](./hardware-agency-agents-cn/%E5%8F%AF%E9%9D%A0%E6%80%A7%20EMC%20%E5%AE%89%E8%A7%84%E6%96%B9%E5%90%91/%E8%AE%A4%E8%AF%81%E5%B7%A5%E7%A8%8B%E5%B8%88%EF%BC%88CE_FCC_UL%E7%AD%89%EF%BC%89.md) | 法规认证资料、测试配合与整改闭环 |

### 嵌入式硬件方向（7）

| Skill | 定位 |
| --- | --- |
| [MCU硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/MCU%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | MCU 最小系统、复位时钟、下载接口与板级调试 |
| [单片机硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E5%8D%95%E7%89%87%E6%9C%BA%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 单片机控制类外围设计、总线、电平与保护 |
| [嵌入式硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | MCU/MPU 板级系统开发、接口、电源与联调 |
| [嵌入式系统硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%B3%BB%E7%BB%9F%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 高复杂度嵌入式平台、DDR、Flash、总线与时序设计 |
| [工控硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E5%B7%A5%E6%8E%A7%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 工业现场抗干扰、隔离、浪涌、防雷与宽温设计 |
| [控制板硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E6%8E%A7%E5%88%B6%E6%9D%BF%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 控制主板与功能板设计、驱动保护与联调 |
| [自动化控制硬件工程师](./hardware-agency-agents-cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E6%96%B9%E5%90%91/%E8%87%AA%E5%8A%A8%E5%8C%96%E6%8E%A7%E5%88%B6%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 自动化设备控制硬件、IO、继电器、工业总线与驱动采集 |

### 数字 / 模拟 / 混合信号方向（7）

| Skill | 定位 |
| --- | --- |
| [STM32硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/STM32%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | STM32 最小系统、Boot、SWD、ADC 参考与外围设计 |
| [低功耗硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E4%BD%8E%E5%8A%9F%E8%80%97%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 电池供电系统的功耗建模、休眠唤醒与续航闭环 |
| [信号链硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E4%BF%A1%E5%8F%B7%E9%93%BE%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 传感器到处理器的信号调理、滤波、隔离与误差链分析 |
| [数字硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E6%95%B0%E5%AD%97%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 数字逻辑、电路时序、总线协议与板级实现 |
| [数模混合硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E6%95%B0%E6%A8%A1%E6%B7%B7%E5%90%88%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 模数混合系统、隔离分区、采样同步与串扰控制 |
| [模拟硬件工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E6%A8%A1%E6%8B%9F%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 运放、滤波、采样调理、噪声与稳定性分析 |
| [高速数字电路工程师](./hardware-agency-agents-cn/%E6%95%B0%E5%AD%97-%E6%A8%A1%E6%8B%9F-%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E6%96%B9%E5%90%91/%E9%AB%98%E9%80%9F%E6%95%B0%E5%AD%97%E7%94%B5%E8%B7%AF%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 高速接口、时序裕量、参考平面与板级调试 |

### 测试与验证方向（6）

| Skill | 定位 |
| --- | --- |
| [EVT/DVT工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/EVT_DVT%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 样机阶段测试、风险识别与设计成熟度判断 |
| [实验室测试工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E5%AE%9E%E9%AA%8C%E5%AE%A4%E6%B5%8B%E8%AF%95%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 仪器使用、测试执行、数据记录与重复性控制 |
| [板级调试工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E6%9D%BF%E7%BA%A7%E8%B0%83%E8%AF%95%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 上电、时钟、复位、接口与故障调试定位 |
| [硬件测试工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E6%B5%8B%E8%AF%95%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 功能、性能、边界与稳定性测试执行 |
| [硬件验证工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E9%AA%8C%E8%AF%81%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 验证计划、缺陷闭环、EVT/DVT/PVT 准入判断 |
| [自动化测试硬件工程师](./hardware-agency-agents-cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E6%96%B9%E5%90%91/%E8%87%AA%E5%8A%A8%E5%8C%96%E6%B5%8B%E8%AF%95%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 测试治具、接口控制、产测链路与自动化平台 |

### 电源与功率电子方向（5）

| Skill | 定位 |
| --- | --- |
| [BMS硬件工程师](./hardware-agency-agents-cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E6%96%B9%E5%90%91/BMS%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 电芯采样、均衡、保护、高压安全与隔离通信 |
| [储能硬件工程师](./hardware-agency-agents-cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E6%96%B9%E5%90%91/%E5%82%A8%E8%83%BD%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 储能系统模块、电源转换、保护与热管理 |
| [功率电子工程师](./hardware-agency-agents-cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E6%96%B9%E5%90%91/%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 中高功率变换、驱动、磁件、热设计与损耗分析 |
| [电机驱动硬件工程师](./hardware-agency-agents-cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E6%96%B9%E5%90%91/%E7%94%B5%E6%9C%BA%E9%A9%B1%E5%8A%A8%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 半桥/全桥、电流采样、保护与电机驱动控制板基础 |
| [电源硬件工程师](./hardware-agency-agents-cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E6%96%B9%E5%90%91/%E7%94%B5%E6%BA%90%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | AC/DC、DC/DC、LDO、电源树、补偿、热与保护设计 |

### 芯片平台与底层板级协同方向（4）

| Skill | 定位 |
| --- | --- |
| [CPLD工程师](./hardware-agency-agents-cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E5%BA%95%E5%B1%82%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E6%96%B9%E5%90%91/CPLD%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 简单逻辑控制、接口转换、IO 电平与配置方式 |
| [FPGA硬件工程师](./hardware-agency-agents-cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E5%BA%95%E5%B1%82%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E6%96%B9%E5%90%91/FPGA%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | FPGA 供电、时钟、配置接口、多电压域与高速 IO |
| [SoC硬件平台工程师](./hardware-agency-agents-cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E5%BA%95%E5%B1%82%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E6%96%B9%E5%90%91/SoC%E7%A1%AC%E4%BB%B6%E5%B9%B3%E5%8F%B0%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | SoC/MPU 平台、DDR、电源时序、PMIC 与启动配置 |
| [芯片应用工程师（FAE/AE偏硬件）](./hardware-agency-agents-cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E5%BA%95%E5%B1%82%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E6%96%B9%E5%90%91/%E8%8A%AF%E7%89%87%E5%BA%94%E7%94%A8%E5%B7%A5%E7%A8%8B%E5%B8%88%EF%BC%88FAE_AE%E5%81%8F%E7%A1%AC%E4%BB%B6%EF%BC%89.md) | 芯片应用支持、参考设计落地与客户问题分析 |

### 通信与接口方向（1）

| Skill | 定位 |
| --- | --- |
| [通信硬件工程师](./hardware-agency-agents-cn/%E9%80%9A%E4%BF%A1%E4%B8%8E%E6%8E%A5%E5%8F%A3%E6%96%B9%E5%90%91/%E9%80%9A%E4%BF%A1%E7%A1%AC%E4%BB%B6%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 通信板卡、高速接口、链路调试、传输线与 EMC 协同设计 |

### 系统架构与需求方向（1）

| Skill | 定位 |
| --- | --- |
| [硬件系统架构与需求工程师](./hardware-agency-agents-cn/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%9C%80%E6%B1%82%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E4%B8%8E%E9%9C%80%E6%B1%82%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 产品需求、子系统分配、共享预算、接口契约与验证责任 |

### 热设计与结构协同方向（1）

| Skill | 定位 |
| --- | --- |
| [硬件热设计与结构协同工程师](./hardware-agency-agents-cn/%E7%83%AD%E8%AE%BE%E8%AE%A1%E4%B8%8E%E7%BB%93%E6%9E%84%E5%8D%8F%E5%90%8C%E6%96%B9%E5%90%91/%E7%A1%AC%E4%BB%B6%E7%83%AD%E8%AE%BE%E8%AE%A1%E4%B8%8E%E7%BB%93%E6%9E%84%E5%8D%8F%E5%90%8C%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 整机热路径、壳体与冷却接口、热模型及实测校核 |


### 硬件设计评审与验证（8 个角色，16 份文档）

#### 中文评审 Skill（8）

| Skill | 定位 |
| --- | --- |
| [PCB与板级实现评审工程师](./hardware-design-review-validation/cn/PCB%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%AE%9E%E7%8E%B0%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向原理图、PCB、叠层、阻抗、制造资料和测试点的板级实现评审 |
| [可靠性EMC安规评审工程师](./hardware-design-review-validation/cn/%E5%8F%AF%E9%9D%A0%E6%80%A7EMC%E5%AE%89%E8%A7%84%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向降额、温升、ESD、浪涌、EMC、安规距离和认证资料的风险评审 |
| [嵌入式硬件评审工程师](./hardware-design-review-validation/cn/%E5%B5%8C%E5%85%A5%E5%BC%8F%E7%A1%AC%E4%BB%B6%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向 MCU/MPU 最小系统、复位时钟、启动配置、接口和调试入口的评审 |
| [数字模拟混合信号评审工程师](./hardware-design-review-validation/cn/%E6%95%B0%E5%AD%97%E6%A8%A1%E6%8B%9F%E6%B7%B7%E5%90%88%E4%BF%A1%E5%8F%B7%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向高速数字、模拟链路、ADC/DAC、参考源、噪声和串扰的评审 |
| [测试与验证评审工程师](./hardware-design-review-validation/cn/%E6%B5%8B%E8%AF%95%E4%B8%8E%E9%AA%8C%E8%AF%81%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向 EVT、DVT、PVT、测试覆盖、样本量、数据记录和问题闭环的评审 |
| [电源与功率电子评审工程师](./hardware-design-review-validation/cn/%E7%94%B5%E6%BA%90%E4%B8%8E%E5%8A%9F%E7%8E%87%E7%94%B5%E5%AD%90%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向电源树、功率级、环路、纹波、瞬态、保护、热和 EMI 的评审 |
| [芯片平台与板级协同评审工程师](./hardware-design-review-validation/cn/%E8%8A%AF%E7%89%87%E5%B9%B3%E5%8F%B0%E4%B8%8E%E6%9D%BF%E7%BA%A7%E5%8D%8F%E5%90%8C%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向 SoC、FPGA、DDR、PMIC、启动链路和参考设计落地的评审 |
| [通信与接口评审工程师](./hardware-design-review-validation/cn/%E9%80%9A%E4%BF%A1%E4%B8%8E%E6%8E%A5%E5%8F%A3%E8%AF%84%E5%AE%A1%E5%B7%A5%E7%A8%8B%E5%B8%88.md) | 面向以太网、USB、CAN、RS485、LVDS、连接器、线缆和接口保护的评审 |

#### 英文 Review Skill（8）

| Skill | 定位 |
| --- | --- |
| [PCB and Board-Level Design Review Engineer](./hardware-design-review-validation/en/PCB%20and%20Board-Level%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Board implementation review for schematics, PCB layout, stackup, impedance, manufacturing data, and test points |
| [Reliability EMC and Safety Design Review Engineer](./hardware-design-review-validation/en/Reliability%20EMC%20and%20Safety%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Risk review for derating, temperature rise, ESD, surge, EMC, safety distances, and certification data |
| [Embedded Hardware Design Review Engineer](./hardware-design-review-validation/en/Embedded%20Hardware%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for MCU/MPU minimum systems, reset and clock circuits, boot configuration, interfaces, and debug access |
| [Digital Analog and Mixed-Signal Design Review Engineer](./hardware-design-review-validation/en/Digital%20Analog%20and%20Mixed-Signal%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for high-speed digital, analog chains, ADC/DAC, references, noise, and crosstalk |
| [Testing and Validation Review Engineer](./hardware-design-review-validation/en/Testing%20and%20Validation%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for EVT, DVT, PVT, test coverage, sample size, data records, and issue closure |
| [Power and Power Electronics Design Review Engineer](./hardware-design-review-validation/en/Power%20and%20Power%20Electronics%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for power trees, power stages, loops, ripple, transients, protection, thermal behavior, and EMI |
| [Chip Platform and Board Co-Design Review Engineer](./hardware-design-review-validation/en/Chip%20Platform%20and%20Board%20Co-Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for SoC, FPGA, DDR, PMIC, boot chains, and reference-design adaptation |
| [Communications and Interface Design Review Engineer](./hardware-design-review-validation/en/Communications%20and%20Interface%20Design%20Review%20Engineer.md) | 英文硬件设计 review skill：Review for Ethernet, USB, CAN, RS485, LVDS, connectors, cables, and interface protection |

## 🎯 如何选择合适的 Skill

如果你的任务属于以下类型，可以优先这样选：

- 偏原理图与板级落地：`PCB硬件工程师`、`PCB Layout工程师`、`高速PCB工程师`
- 偏产品需求分解与子系统预算：`硬件系统架构与需求工程师`
- 偏整机热路径、壳体和冷却接口：`硬件热设计与结构协同工程师`
- 偏投板前的板级测试访问：`硬件可测试性工程师`
- 偏 BOM 替代料、器件准入与供应商变更：`电子元器件工程师`
- 偏系统控制板与嵌入式平台：`MCU硬件工程师`、`STM32硬件工程师`、`嵌入式系统硬件工程师`
- 偏模拟采样与精密链路：`模拟硬件工程师`、`信号链硬件工程师`、`数模混合硬件工程师`
- 偏电源、储能与驱动：`电源硬件工程师`、`功率电子工程师`、`电机驱动硬件工程师`、`BMS硬件工程师`
- 偏可靠性、认证与整改：`EMC硬件工程师`、`安规工程师`、`硬件可靠性工程师`、`认证工程师（CE/FCC/UL等）`
- 偏调试与验证闭环：`板级调试工程师`、`硬件测试工程师`、`硬件验证工程师`、`EVT/DVT工程师`
- 偏投板前评审、设计评审、EVT/DVT 问题闭环和量产导入前评审：使用 `硬件设计评审与验证` 中对应方向的评审 skill

以下重叠角色按当前需要作出的判断选择主负责人：

| 判断对象 | 主角色 | 何时转交主责 |
| --- | --- | --- |
| MCU 最小系统／外围驱动／STM32 特定极限／整块嵌入式板卡 | `MCU硬件工程师`／`单片机硬件工程师`／`STM32硬件工程师`／`嵌入式硬件工程师` | 主要证据和设计对象转入另一角色边界时 |
| 整板发布／物理布线／高速通道几何／量化 SI 或 PI 裕量 | `PCB硬件工程师`／`PCB Layout工程师`／`高速PCB工程师`／`SI/PI工程师` | 需要专业模型或独立发布评审时 |
| EMC 规划／实测发射超标／端口 ESD／认证路径 | `EMC硬件工程师`／`EMI整改工程师`／`ESD防护工程师`／`认证工程师（CE/FCC/UL等）` | 任务由设计风险转为故障定位或正式批准时 |
| 实验室测量／测试用例／某轮 EVT-DVT／跨阶段验证 | `实验室测试工程师`／`硬件测试工程师`／`EVT/DVT工程师`／`硬件验证工程师` | 交付从原始数据转为覆盖或阶段决策时 |
| 产品电源树／开关功率级／电机逆变 | `电源硬件工程师`／`功率电子工程师`／`电机驱动硬件工程师` | 负载特定的功率级或电机故障行为成为主风险时 |

### 按项目阶段选择

| 阶段 | 主角色起点 | 交接或协同角色 |
| --- | --- | --- |
| 需求与方案 | `硬件系统架构与需求工程师` | 各专业负责人接收预算、接口和验证责任 |
| 原理图与 PCB | 对应的电路或板级角色 | `硬件可测试性工程师`在投板前规划访问；对应评审角色检查发布证据 |
| 样机调试、EVT、DVT | 按任务选择`板级调试工程师`或`EVT/DVT工程师` | `硬件测试工程师`执行用例；`硬件验证工程师`负责跨阶段覆盖与门槛 |
| PVT 与量产导入 | `硬件验证工程师`及制造角色 | `电子元器件工程师`管理已批准替代料；自动化测试角色负责治具与平台 |
| 售后失效 | `失效分析工程师` | 失效机制有证据支撑后，引入受影响的设计、EMC 或工艺角色 |

设计角色提出并实施变更；评审角色独立分级问题并检查关闭证据。两者联合使用时，设计责任仍由设计角色承担。

## ✨ 这套仓库的特点

- 不是按“学科知识点”组织，而是按真实硬件岗位职责组织
- 不是只给术语解释，而是直接强调工程规则、输入约束、验证闭环与交付物
- 不是面向单一阶段，而是覆盖从方案、设计、评审、调试到量产导入的完整链条
- 适合作为代理系统中的角色库，也适合作为团队内部硬件能力地图

## ⚖️ 许可证

本仓库采用 [MIT License](./LICENSE) 发布。你可以复制、修改、分发和商用，但需要保留原始版权与许可声明。

## 🤝 贡献方式

如果你希望新增 skill、补充方向、修正文案或完善结构，请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md)。

建议优先保证以下一致性：

- skill 名称清晰且岗位边界明确
- frontmatter 使用 `name` 和 `description`，在 `metadata` 下记录显示名和适用阶段
- 内容强调约束、流程、交付物和适用场景，而不是泛化定义
- 不提交公司内部资料、客户敏感信息或受版权限制的内容



