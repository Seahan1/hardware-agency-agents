# Contributing

感谢你为这个硬件 skill 仓库补充内容。这个仓库的目标不是堆积术语，而是沉淀可复用、边界清晰、适合真实工程协作的角色化 skill。

## 提交前先确认

- 你新增的内容对应一个真实且可独立承担任务的硬件岗位或子角色
- 该 skill 与现有 skill 没有明显重复，只是命名不同
- 文档强调工程约束、工作流程、交付物和适用场景，而不是泛化介绍
- 不包含公司内部规范、客户资料、保密设计、受版权限制的截图或大段复制内容

## Skill 文件要求

每个 Skill 在所属方向目录中保留一份 Markdown 源文件。安装器读取 `name`，写入同名目录下的 `SKILL.md`。参见 [Claude Code Skills](https://code.claude.com/docs/en/skills)、[Anthropic 编写建议](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) 和 [Agent Skills 规范](https://agentskills.io/specification)。

文件开头必须包含 YAML frontmatter，至少包括：

```yaml
---
name: hw-board-debug-zh
description: 结合复位标志、电源波形与执行记录定位板级故障。用于样机上电失败、MCU 偶发复位、外设启动异常或接口失联。
metadata:
  display-name: 板级调试工程师
  color: orange
  stages: bringup, evt, dvt
---
```

要求如下：

- `name` 全库唯一，最多 64 个字符，只用小写英文字母、数字和单连字符，连字符不能在首尾。避开保留词 `anthropic` 和 `claude`。本仓库使用 `hw-` 前缀，同一任务的中文和英文版分别以 `-zh` 和 `-en` 结尾。
- `description` 非空，最多 1024 个字符。名称和描述都不含 XML 标签。
- `metadata.display-name` 使用索引中的完整角色名，供两套安装器按原名筛选。`metadata.color` 可选。
- 本仓库要求填写 `metadata.stages`。阶段代码用英文逗号分隔，不重复。中英文版本使用相同的阶段集合。
- 安装器读取上例中的单行字段。元数据子项缩进两个空格，显示名和标识符使用无引号的普通字符串。

阶段代码限定为 `requirements`、`architecture`、`schematic`、`layout`、`bringup`、`evt`、`dvt`、`pvt`、`production`、`field`。

## Description 写作规范

用第三人称说明 Skill 能做什么、什么时候使用。写出用户会提供的对象、故障现象或期望结果。相邻角色需要明确分工，例如板级调试关联引脚波形与执行记录，日志分析侧重会话对齐和首处分歧。

## 内容要求

- 主文档建议少于 500 行。省去人格、记忆和口号，优先保留任务特有的参数、决策与交付物。
- 用具体证据决定下一步，说明哪些观测能区分竞争假设、哪些缺口会阻止结论。避免在同一领域的多个角色复制整段检查清单。
- 以“工程判断框架”写作，而不是教科书式知识罗列
- 强调输入条件、边界、失效机制、验证要求和交付结果
- 避免空泛表达，如“需要注意稳定性”“注意 EMI 问题”
- 尽量写成可执行的规则、流程和沟通方式
- 不要使用占位文本、未完成标题或省略号式残缺内容

新增或实质修订角色时，还应写清楚适用任务、不适用任务、上游输入、下游交接及不能独立放行的结论。与相邻角色有交界时，明确由谁主导、何时交接。设计角色负责方案与实施，评审角色负责独立检查和关闭证据。

对关键建议采用“触发条件—检查项—判断依据—动作—验证证据”的写法。证据充分时可标为“已证实”。缺少关键限值或配置时，标为“有条件”或“暂缓放行”，并指出需要补充的具体资料。普通设计与测试 skill 应输出对象和版本、已知事实、缺口、风险机制、方案、验证及责任人。评审 skill 可沿用现有问题分级格式。

## 命名与分组

新增 skill 时，请优先复用现有目录体系：

- `PCB 与板级实现方向`
- `可靠性 EMC 安规方向`
- `嵌入式硬件方向`
- `数字-模拟-混合信号方向`
- `测试与验证方向`
- `电源与功率电子方向`
- `芯片平台与底层板级协同方向`
- `通信与接口方向`
- `系统架构与需求方向`
- `热设计与结构协同方向`

如果你认为必须新增一个新方向，请在 PR 描述中说明：

- 为什么现有目录不适合
- 新方向与已有方向的边界差异
- 预期后续还会容纳哪些 skill

## README 更新要求

新增、删除或调整显示名时，在 `.github/scripts/validate_skills.py` 中更新中英文 `metadata.display-name` 对应关系。工程角色和评审角色写入 `ROLE_PAIRS`，专项写入 `SPECIALIZED_PAIRS`。同一 Skill 的两个语言版本合计为一项、两份文件。

新增专项按任务命名，分别放入 `hardware-specialized-skills/cn/` 和 `hardware-specialized-skills/en/`，在两份 README 的专项分区各列一次。日志分析助手保留原来的嵌入式硬件目录和显示名。

如果你新增、删除或重命名了 skill，请同步更新 `README.md` 与 `README.zh-CN.md` 中的：

- 统计数量
- 对应方向的小节计数
- Skill Index 链接
- 必要时的选型建议

## Pull Request 建议

一个 PR 最好只做一类事情：

- 新增一个或一组相关 skill
- 修正文案和边界定义
- 调整目录结构
- 修复元数据或链接问题

这样更方便评审和回滚。
