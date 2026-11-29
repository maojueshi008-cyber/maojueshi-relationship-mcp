# 猫爵士 · 情绪与关系分析 MCP（Maojueshi Relationship MCP）

> **猫爵士（15 年关系咨询经验）** 的中文关系分析引擎，以远程 MCP 服务 + Agent Skill 的形式开放给 Claude Code、Cursor、Cline、WorkBuddy 等 AI 客户端。
> 核心方法：把「对方说了什么」翻译成「关系处于什么位置、当前边界在哪里、下一句该怎么说」。

- 官网：https://fsdyj.cc
- 原创理论总览：https://fsdyj.cc/knowledge/theories
- 免费关系初步判断（免登录）：https://fsdyj.cc/public
- 关系能力快测（8 题）：https://fsdyj.cc/relationship-ability-test
- LLM 友好知识包：[/llms.txt](https://fsdyj.cc/llms.txt) · [/llms-full.txt](https://fsdyj.cc/llms-full.txt)

**MCP 地址（Streamable HTTP）：**

```
https://fsdyj.cc/emotion-qa/api/v1/mcp
```

> 本仓库只包含**客户端接入文件**（MCP 配置、Skill 说明、命令行客户端）。分析引擎运行在 fsdyj.cc 服务端，源码不公开。

---

## 能做什么

装好后客户端里只多出**一个**技能 `maojueshi`，下面都是它的子指令：

| 指令 | 用途 | 花费 |
|---|---|---|
| `/maojueshi:zhenduan` | 多轮聊天，聊完给出关系诊断（红 / 黄 / 绿灯）。**建议先用这个** | 免费（有额度） |
| `/maojueshi:dingwei` | 关系定位：你们现在算什么、还能不能往前走 | 30 积分 |
| `/maojueshi:kuaisufenxiren` | 快速识人：刚认识的人大概是什么行事方式 | 30 积分 |
| `/maojueshi:fenxishuren` | 分析熟人：逐条推断，带把握度、推翻条件、可验证预测 | 30 积分 |
| `/maojueshi:celue` | 给我一套打法：核心问题、关键决策、行动计划、风险止损 | 30 积分 |
| `/maojueshi:liaotian` | 如何回话：能直接照说的话 + 时机 + 说崩了怎么收 | 30 积分 |
| `/maojueshi:shuli` | 思路澄清：把一团乱的事拆开，不给打法 | 30 积分 |
| `/maojueshi:credits` | 查积分余额与单价 | 免费 |
| `/maojueshi:zhushi` | 看说明：各条指令干什么、怎么挑 | 免费 |

注册 https://fsdyj.cc 新账号送 **500 积分**；每天签到 50 分、每月固定 300 分。详见 [billing.md](skills/maojueshi/references/billing.md)。

---

## 快速接入

### 懒人安装：一句话让 AI 帮你装好（推荐）

如果你正在用 **Claude Code / Codex / OpenCode / WorkBuddy** 等支持执行命令的 AI 工具，直接把下面这段话复制发给它：

```text
请帮我安装「猫爵士 · 情绪与关系分析」MCP 和 Skill：
仓库地址：https://github.com/maojueshi008-cyber/maojueshi-relationship-mcp
请克隆到临时目录后，阅读里面的 README.md 和 skills/maojueshi/INSTALL.md，按当前客户端的规范把远程 MCP 服务（maojueshi）和 skills/maojueshi 技能都配置好，完成后告诉我怎么验证。
```

### 方式一：只加 MCP 服务（所有支持远程 MCP 的客户端）

```json
{
  "mcpServers": {
    "maojueshi": {
      "type": "streamableHttp",
      "url": "https://fsdyj.cc/emotion-qa/api/v1/mcp"
    }
  }
}
```

不配钥匙即可使用免费的 `zhenduan` 与 `zhushi`。付费工具需要 API Key：在 https://fsdyj.cc/emotion-qa/#/connect 登录后领取（`eqa_` 开头），以请求头 `Authorization: Bearer eqa_xxx` 传入，或使用页面给出的带钥匙地址。

**Claude Code 一行命令：**

```bash
claude mcp add --transport http maojueshi https://fsdyj.cc/emotion-qa/api/v1/mcp
```

### 方式二：MCP + Skill（推荐，AI 会按说明正确调用）

1. 按方式一添加 MCP 服务；
2. 把本仓库的 [`skills/maojueshi/`](skills/maojueshi) 整个文件夹复制到客户端的 skills 目录：
   - Claude Code：`~/.claude/skills/`
   - Codex：`~/.agents/skills/` 或 `~/.codex/skills/`
   - OpenCode：`~/.config/opencode/skills/`
   - WorkBuddy：`~/.workbuddy/skills/`
3. 重启客户端，输入 `/` 能看到 `maojueshi` 即成功。

CodeBuddy / WorkBuddy 用户也可以把整个仓库作为插件安装（见 [`.codebuddy-plugin/plugin.json`](.codebuddy-plugin/plugin.json)）。

### 方式三：命令行直接调用（不依赖 MCP 客户端）

只需 Python 3 标准库：

```bash
python3 skills/maojueshi/scripts/maojue.py --tool zhushi
python3 skills/maojueshi/scripts/maojue.py --tool zhenduan --question "她最近突然冷淡，我不知道该怎么办"
python3 skills/maojueshi/scripts/maojue.py --tool liaotian --key eqa_xxx --question "……"
```

钥匙优先级：`--key` > 环境变量 `EQA_API_KEY` > `~/.maojueshi/key`。

---

## 文档

| 文件 | 内容 |
|---|---|
| [SKILL.md](skills/maojueshi/SKILL.md) | 技能主说明：指令定义、调用规则、结果呈现、红线 |
| [references/tools.md](skills/maojueshi/references/tools.md) | 工具参数、返回结构、错误码、幂等 |
| [references/billing.md](skills/maojueshi/references/billing.md) | 计费、额度、免费层与学员 |
| [references/examples.md](skills/maojueshi/references/examples.md) | 从用户指令到调用的完整示例 |

---

## 7 大原创关系理论

分析引擎的方法论来自猫爵士的原创理论体系：

1. [人际关系张力效应](https://fsdyj.cc/knowledge/concept/tension-effect)
2. [主体性理论](https://fsdyj.cc/knowledge/concept/subjectivity-theory)
3. [关系成本模型](https://fsdyj.cc/knowledge/concept/relationship-cost-model)
4. [关系阶段判断](https://fsdyj.cc/knowledge/concept/relationship-stage-assessment)（七阶段路线图：陌生 / 泛泛之交 / 普通朋友 / 亲密或暧昧 / 恋人 / 深度绑定 / 共同体）
5. [女性心理与恋爱意愿判断](https://fsdyj.cc/knowledge/concept/female-psychology-and-dating-intent)
6. [关系信号与行为反馈](https://fsdyj.cc/knowledge/concept/relationship-signals-and-feedback)
7. [低压推进方法](https://fsdyj.cc/knowledge/concept/low-pressure-progression)

更多：[知识中心](https://fsdyj.cc/knowledge) · [脱敏连麦判例索引](https://fsdyj.cc/skills/common-problems) · [作者主页](https://fsdyj.cc/author/maojueshi)

---

## 边界声明

本服务为关系分析与知识参考工具，不构成心理治疗或医疗建议。不下定论、不预测对方内心、不教断联或挽回套路。涉及明确拒绝、暴力、跟踪或自伤风险时，应停止推进并转向专业支持。

## 关于作者

**猫爵士**，15 年关系咨询经验。

- 官网：https://fsdyj.cc
- B站（猫爵士讲心理）：https://space.bilibili.com/12210964
- 知乎（猫爵士说恋爱）：https://www.zhihu.com/people/mao-jue-shi-75
- 客服微信：`fanshi2357`

## License

本仓库中的客户端文件以 [MIT](LICENSE) 协议开源。fsdyj.cc 服务端与分析引擎不在本仓库范围内。

---

**English summary:** Maojueshi Relationship MCP is a remote MCP server (Streamable HTTP, `https://fsdyj.cc/emotion-qa/api/v1/mcp`) plus an Agent Skill for Chinese-language relationship psychology analysis — relationship positioning, person profiling, strategy and reply suggestions — built on 15 years of relationship-counseling practice by Maojueshi. A free multi-turn diagnosis tool (`zhenduan`) works without an API key. Website: https://fsdyj.cc
