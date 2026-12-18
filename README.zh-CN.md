# Meta Prompt Loop

[English](README.md)

**Swarm it** 适合已经能拆开做的任务。**Zerg it** 适合还没找到原因的问题。

> Zerg it。司机说配送备注导入 CSV 后，两行字挤成了一行。修好它，保留原来的首尾空格处理。

先看去空格之前的字段。如果这时换行已经丢了，改去空格的函数就没用。仓库里有个[能复现这个问题的小项目](evals/README.md)，附三条检查。

Meta Prompt Loop 是一个 [Agent Skill](https://agentskills.io/specification)。你可以让它把一句需求写成能交给别人的提示词，也可以让当前代理直接动手，再拿实际结果验收。

## 先试一下

在源码目录里运行以下命令。需要 Python 3.9 或更高版本。

```sh
python3 prompt.py --list
python3 prompt.py zerg '查清导入配送备注时换行丢失的原因，修好并验证。'
python3 prompt.py --brief swarm '给命令行工具加 JSON 导出，同步改教程，原来的 CSV 输出一个字节都不能变。'
```

把输出贴给你常用的代理。脚本只在本地拼装 Markdown，不调用模型，也不会执行任务。加上 `--brief`，收到这段文字的代理只需写出针对任务的提示词，然后停下。长需求可以用 `-` 从标准输入读取。

## 安装 Skill

把 [`skills/meta-prompt-loop`](skills/meta-prompt-loop) 整个目录复制到下表中的一个位置。如果你拿到的是 Skill 压缩包，直接解压到对应位置。先检查是否已有同名版本，避免覆盖。

| 客户端 | 仅当前项目 | 所有项目 | 调用方式 |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` | `$meta-prompt-loop` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/meta-prompt-loop` |

例如，在单个项目里给 Codex 安装后，入口应为 `.agents/skills/meta-prompt-loop/SKILL.md`。Skill 本身不依赖 Python。

Claude Code 请用普通会话。用 2.1.332 版在本地实测时，`--bare` 模式把斜杠命令当成了普通文本。

开一个新会话，试试下面的请求。

```text
$meta-prompt-loop Swarm it。给命令行工具加 JSON 导出，同时更新快速上手教程。
格式以 v1 样例为准，原来的 CSV 输出一个字节都不能变。
```

```text
/meta-prompt-loop Zerg it。只给提示词。
周报每逢周一就特别慢，手上有查询日志和以往导出的报表。
```

## 选一种做法

| 风格 | 你想做的事 | 代理怎么处理 |
| --- | --- | --- |
| [Swarm](skills/meta-prompt-loop/references/styles/swarm.md) | 同时做读入和写出 | 分清各自能改的文件，最后把写出的内容读回来核对 |
| [Zerg](skills/meta-prompt-loop/references/styles/zerg.md) | 找到导入时丢换行的原因 | 分别验证几种解释，由一个人根据证据修改 |
| [Duel](skills/meta-prompt-loop/references/styles/duel.md) | 比较两种队列架构 | 用同一次故障检验两个方案，说明什么证据会改变结论 |
| [Benchmark](skills/meta-prompt-loop/references/styles/benchmark.md) | 先迁移一篇帮助文档 | 选有难度的样本，放进实际页面验收，再决定是否铺开 |
| [Build](skills/meta-prompt-loop/references/styles/build.md) | 给列表加空状态 | 跑通一条完整路径，再测边界情况 |
| [Patch](skills/meta-prompt-loop/references/styles/patch.md) | 修粘贴，别影响打字 | 同时检查故障输入和原来正常的输入 |
| [Critic](skills/meta-prompt-loop/references/styles/critic.md) | 审查报告里的增长结论 | 找反例，列证据，只审不改 |
| [Distil](skills/meta-prompt-loop/references/styles/distil.md) | 记住邮编要保留前导零 | 提议把这条要求写成测试，另验数量仍能参与计算 |

Swarm 和 Zerg 的名字借自 [xQc 的直播](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=149s)。这里给两个口令各自定义了做法。Swarm 从两项工作开始，默认最多三个执行者同时工作。Zerg 默认最多查三种解释。如果环境不支持或不允许委派，代理就按顺序做。这些限制写在提示词里，实际权限和开销由客户端控制。

## 怎样扩展

[共用流程](skills/meta-prompt-loop/references/loop.md)保留了四步。先把需求写清楚，再动手，拿产物验收，最后把重复反馈转成项目里的测试或样例。大型改动先约定行为、接口、状态、资源限制和验收依据。具体的命令与参照样本从当前项目中找。

新增风格时，在 [`references/styles`](skills/meta-prompt-loop/references/styles) 里放一份 Markdown。第一行写标题，空一行后用一句话概括，再写清楚做法和停止条件。把它链接到 [SKILL.md](skills/meta-prompt-loop/SKILL.md)，再补一个[评测案例](evals/README.md)。命令行会从同一目录读取风格。

运行 `make check` 做自动检查。要看代理实际怎么做，按[行为评测](evals/README.md)单独跑。提交后，在工作区干净的 Git 仓库运行 `make package`，即可在 `dist/` 拿到 Skill 包和源码包。

[MIT 许可](LICENSE)
