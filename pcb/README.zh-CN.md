# PCB 硬件工程师 · 从原理图到嘉立创下单确认

[English](./README.md) · [角色源码](../hardware-agency-agents-cn/PCB%20与板级实现方向/PCB硬件工程师.md) · [运行工具](./scripts/pcb.mjs) · [返回索引](../README.zh-CN.md)

> 用 PCB硬件工程师处理当前嘉立创 EDA 工程的指示灯板 A2。J1 的位置和板框已锁定。先查 D1 为什么还有飞线，修复后复查回流和板边间距，导出制板包。给我看结果，等我同意上传再打开嘉立创 PCB 下单确认页。

可以只提取其中一步，比如“只读检查 LED_K，从焊盘查到走线，不要改板”。同一个角色用 **PCB UUID + 版次** 记录每一步的实际结果。

```mermaid
flowchart LR
  A[关联原理图] --> B[布局与布线]
  B --> C{DRC 和工程审查}
  C -->|定位到具体网络| B
  C -->|通过| D[制板文件与 CAM 复核]
  D -->|用户同意上传| E[打开 PCB 下单页]
  E --> F[核对工艺与报价后停止]
```

## 一条飞线如何影响投板

以下是演示数据。假设本例的焊盘、线宽、板边与工艺约束已从工程取得，所有坐标单位为 mil。

| 证据 | 判断与动作 |
| --- | --- |
| 原理图的 R1.2 和 D1.1 同属 `LED_K`。板上焊盘中心分别是 (400, −300)、(700, −300) | 对照两个焊盘的实际网络、铜层和板面，确认同属顶层 LED_K |
| 顶层走线止于 (600, −300)，严格 DRC 报告 LED_K 未连接 | 线端距目标焊盘中心 100 mil。定位到该线段，暂停导出。若焊盘网络不同，先追查原理图变更 |
| 经批准沿空闲通道补入顶层线段，重铺铜后该错误消失 | 检查整板 DRC、LED 极性、限流回路和 Gerber 铜层。其他阻断项关闭后才能交付 |

```text
LED_K   R1.2 ●━━━━━━━━━━━━╸          ● D1.1   DRC ×
             400          600        700
        R1.2 ●━━━━━━━━━━━━━━━━━━━━━━━● D1.1   复查
```

Agent 依据本例证据生成的增量计划如下。每次执行都会新增图元，这份示例只适用于上述坐标与设计约束。

```json
{
  "traces": [
    { "net": "LED_K", "layer": 1, "from": [600, -300], "to": [700, -300], "width": 10 }
  ]
}
```

## 安装和连接

在仓库根目录选择一个安装入口。将 `codex` 改为 `claude-code` 可安装到 Claude Code。两套安装器从指定的 Git 版本读取角色和工具，默认取远端 main。

```powershell
.\install.ps1 codex -Lang zh -Role hw-pcb-implementation-zh
```

```bash
bash install.sh codex --lang zh --role hw-pcb-implementation-zh
```

重启 Agent。角色目录包含 `SKILL.md` 和 `scripts/pcb.mjs`。直接从源码运行时用 `pcb/scripts/pcb.mjs`。下文命令从仓库根目录运行。

- 使用 Node.js 22 或更新版本，无需安装 npm 包。将嘉立创 EDA 专业版桌面端的 `lceda-pro` 加入 PATH。全流程需要提供 [getPcbOrderUrl](https://prodocs.lceda.cn/cn/api/reference/pro-api.pcb_manufacturedata.getpcborderurl.html) 的版本，该接口自 4.1.115 加入。用本机 `doc api` 查看可用方法。
- **CLI** 运行以下命令，选择实际会话。会话 ID 和 PCB UUID 分别指定编辑器和板图，执行中不要切换标签页。
- **原生 MCP** 可用 `codex mcp add jlceda -- lceda-pro --mcp stdio` 注册。将命令中的 `--session $session` 换为 `--mcp`，让 Agent 把打印出的完整 JavaScript 交给该会话的原生 invoke 工具。打印代码不会操作画布，取执行返回值作为证据。见[官方 CLI 与 MCP 指南](https://prodocs.lceda.cn/public/docs/cli-for-ai.html)。

```powershell
lceda-pro doctor
lceda-pro session list
lceda-pro doc api --class-name PCB_ManufactureData
$session = Read-Host '目标会话 ID'
$tool = 'pcb/scripts/pcb.mjs'
node $tool --help
```

## 从设计到出图

**1 · 确定设计基线。** 从需求起步时，Agent 通过原生 API 建立工程、关联原理图和 PCB，按选定封装与真实引脚连线。已有工程直接从对应阶段开始。工具的 `erc` 在当前原理图页运行严格检查。先聚焦原理图运行第一行，再聚焦 PCB 运行其余命令。只读 PCB 审查可以从 `inspect` 开始。

```powershell
node $tool erc --session $session
$board = node $tool inspect --session $session | ConvertFrom-Json
$board | ConvertTo-Json -Depth 6
$pcb = $board.pcb
```

**2 · 依据工程约束实施。** 明确本次允许的变更。按需选用下表动作，均接受 `--session` 和 `--pcb`。几何坐标用板图原点和 mil，毫米值乘以 1000 再除以 25.4。计划文件为 UTF-8 JSON，字段见 `--help`。

| 操作 | 输入与结果 |
| --- | --- |
| `import` | 从同一 Board 的原理图全量导入变更并保存，跳过导入弹窗。先确认变更清单，再执行并重新读取 ID |
| `apply --plan` | 指定计划路径。按需提供 outline、placements、traces、vias、pours。板框和铜区自动闭合，位置用图元 ID，先布局再读取移动后的焊盘 |
| `route --plan` | 指定含 engineConfig 的布线计划，使用原生极速引擎保留已有铜线。按实际规则配置 layers、classes、skipNets，明确排除关键网 |
| `status --job` | 传入上一步的 jobId。等待 completed 且无 partial，再重铺铜。超时后先查询当前状态，避免重复执行写操作 |
| `finish` | 重建全部铜区并保存，核对实际覆盖和回流路径 |

以下命令读取本例的焊盘与走线。先从 `$board.components` 确认位号与图元 ID。审查模式跳过所有写操作。

```powershell
node $tool inspect --session $session --id ($board.components | Where-Object ref -eq 'D1').id
node $tool inspect --session $session --id ($board.components | Where-Object ref -eq 'R1').id
node $tool inspect --session $session --net LED_K
node $tool review --session $session --pcb $pcb
```

用户同意改板后，按实际证据准备本次增量计划。每步检查命令结果，失败时停止，确认原因再继续。

```powershell
$plan = Read-Host '本板已确认的计划文件路径'
node $tool apply --session $session --pcb $pcb --plan $plan
node $tool finish --session $session --pcb $pcb
node $tool review --session $session --pcb $pcb
```

**3 · 审查与交付。** DRC 失败时返回 issues，导出和下单都会重新执行严格 DRC。通过后还需逐项检查结构干涉、回流、载流与制造能力，记录未关闭问题。使用 EDA 允许写入的工程内新目录，已有同名文件不会被覆盖。

```powershell
$dir = Read-Host '本版制板输出目录的绝对路径'
$rev = Read-Host '文件名前缀，含板名和版次'
node $tool export --session $session --pcb $pcb --dir $dir --rev $rev
```

| 输出 | 放行前要看到的证据 |
| --- | --- |
| Gerber ZIP | 在 CAM 中查看闭合板框、孔槽和钻孔数据、各铜层、阻焊和丝印。回到 LED_K 检查实际出图 |
| BOM XLSX | 料号、数量、装配选项与不装位号符合本版定义 |
| 坐标 CSV | 原点、单位、底面和旋转与实装器件一致 |

## 最后一步由用户决定

向用户列出 PCB UUID、版次、文件清单、审查结果与工艺参数。**只有明确同意上传本版设计后**，才执行下一条命令。原生接口从当前 PCB 生成下单资料，不会读取上一步的 ZIP。修改过画布时应重新审查、导出和授权。

```powershell
node $tool order --session $session --pcb $pcb --confirm-upload $pcb
```

`open-requested` 表示 EDA 已收到打开页面请求。由具备浏览器操作能力的 Agent 参照[嘉立创下单指南](https://www.jlc.com/portal/q7i4041.html)查看实际页面，登录操作交给用户。按已确认的参数填写并核对预览、尺寸、数量、层数、板厚、铜厚、阻焊、表面处理、特殊工艺、报价和交期。页面不可见时，结果写为“页面待核对”。

**停在能复核参数与费用的提交前页面。** 若进入下一页会创建订单，就在当前页停止。最终提交和付款由用户完成。本流程只针对裸板，不会发起元件采购或 SMT 订单。
