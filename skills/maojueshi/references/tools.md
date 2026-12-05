# 工具参数与返回

服务端：`POST https://fsdyj.cc/emotion-qa/api/v1/mcp`
协议：MCP Streamable HTTP / JSON-RPC 2.0，**无状态**——`tools/call` 可直接发，不用先 `initialize`。
鉴权：`Authorization: Bearer <你的 API Key>`（`eqa_` 开头，在 fsdyj.cc 账号里领），或链接里带 `?key=eqa_xxx`。

`GET /api/v1/mcp/info` 是公开的人话版说明，不需要钥匙。

**工具名就是子指令名**（2026-11-17 起统一用拼音，望文生义）：
`zhenduan` / `dingwei` / `kuaisufenxiren` / `fenxishuren` / `celue` / `liaotian` / `shuli` / `credits`。

**触发规则：必须用户点名工具才调用，禁止凭一句自然语言自行挑工具**（六个付费工具一次 30 分，串用白扣钱）。
用户没点名时，引导用免费的 `zhenduan`（免费初步判断，和网站首页同一个），或先把工具列给用户选。

**计费单位是「条」**：一条 = 发出去的一条消息（打字按回车/点发送一次），同一条里换多少行都只算一条。
用一条扣一条，没有会话凭据，也没有兑换券——调用一次付费工具 = 直接按条扣积分。

---

## 九个工具总览

| 工具 | 中文 | 花费 | 额外入参 | 要账号 |
|---|---|---|---|---|
| `zhushi` | 看说明（菜单） | 免费 | — | 否 |
| `zhenduan` | 免费初步判断（与首页同一个） | **免费（有额度）** | `session_id`（续聊时带） | 否 |
| `dingwei` | 关系定位 | 30 | `relationship_id`（可选） | 是 |
| `kuaisufenxiren` | 快速识人 | 30 | — | 是 |
| `fenxishuren` | 分析熟人 | 30 | `relationship_id`（可选） | 是 |
| `celue` | 给我一套打法 | 30 | `relationship_id`（可选） | 是 |
| `liaotian` | 如何回话 | 30 | `relationship_id`（可选） | 是 |
| `shuli` | 思路澄清 | 30 | — | 是 |
| `credits` | 查积分与单价 | 免费 | — | 是 |

查价目表那个工具（原 `list_prices`）已删除：价格改由 `credits` 一并返回，
少一个要记的名字，也避免一上来就把「30 分」摆到用户眼前。
付费工具的价格**不再写在 `tools/list` 的 annotations 里**，只在 `credits` 的 `prices` 字段里查。

---

## 免费入口：`zhenduan`（和网站首页同一个免费诊断）

**不扣积分**，和网站首页的免费诊断是同一套：先把情况问清楚（最多 8 轮，每轮只问一个最关键的问题），
问够了给完整报告——现状 / 判断依据 / 现在能做 / 暂时别做 / 停止条件 / 对方大概会怎么看你，
外加一行红灯 / 黄灯 / 绿灯。入参：

| 参数 | 必填 | 说明 |
|---|---|---|
| `question` | 是 | 第一轮：用户的原话，口语就行，不用写四要素。之后每轮：用户对上一个问题的**回答** |
| `session_id` | 续聊必带 | 上一次 `CLARIFY_REQUIRED` 返回的会话号。忘了带服务端也会按来源认回这次对话 |
| `clarify_history` | 可选 | 自己保管的澄清记录 `[{"q","a"}]`；传了就以它为准 |

返回两种，看 `structuredContent.code`：

| code | 正文是什么 | 你该做什么 |
|---|---|---|
| `CLARIFY_REQUIRED` | 一个澄清问题（`session_id` 在 structured 里） | 把问题**原样**问用户；别自己编答案、别跳过澄清直接要报告 |
| `OK` | 完整报告 | 先讲结论、再讲依据，最后**原样**念出红/黄/绿灯那一行 |

其他字段：`free` / `credits_charged` 恒为 `true` / `0`；`round` 是当前第几轮。

**返回里不带「还剩几次」「还剩几轮」「几点恢复」——不要自己给用户倒计时。**
额度规则：与网站免费诊断共用同一份——**同一来源每天 5 次免费判断**（全局每日 500 次兜底）。
澄清轮不额外占额度，出报告才占 1 次。

用完返回 `isError` + `code: FREE_DIAGNOSIS_LIMIT`，正文是「今日免费初步判断次数已用完，明天可以再试」。
**只转述「今天的免费判断用完了，明天再试」，不要算还剩多少、不要报恢复时间。
不要重试、不要换说法绕、不要改去跑付费分析。**

---

## 六个付费分析工具

所有工具必填 `question`（≤2000 字，超了静默截断）。没有别的必填项，也不用记凭据。

| 工具 | 中文 | 单价 | 额外入参 | 返回正文长什么样 |
|---|---|---|---|---|
| `dingwei` | 关系定位 | 30 | `relationship_id` | 阶段判断 + 关键指标 + 核心矛盾 + 信息缺口 + 诊断结论 + 建议动作 + 风险提醒 |
| `kuaisufenxiren` | 快速识人 | 30 | — | 先说结论 + 观察到的行为模式 + 怎么跟他打交道 |
| `fenxishuren` | 分析熟人 | 30 | `relationship_id` | 逐条推断，每条带把握度、推翻条件、另一种解释 + 可验证预测 |
| `celue` | 给我一套打法 | 30 | `relationship_id` | 六块：核心问题／在对方眼里／关键决策／行动计划／话术示范／风险与止损 |
| `liaotian` | 如何回话 | 30 | `relationship_id` | 能直接照着说的话 + 说的时机 + 说崩了怎么收 |
| `shuli` | 思路澄清 | 30 | — | 四块：你在纠结什么／关键决策／默认推荐／现在最该做的一件事 |

`relationship_id` 是站内已建档的关系 ID；传了会带上该关系历史一起分析。
**不是自己的关系会被静默忽略**（服务端双条件校验），不会报错，也不会串别人的记录。

### 六个工具别混用
- `kuaisufenxiren` vs `fenxishuren`：前者 2 条事例给初步判断；后者 2～3 条给带把握度的完整侧写。信息不够硬上 `fenxishuren`，出来全是低把握度，不值 30 分。
- `celue` vs `liaotian`：前者答「这段关系接下来怎么走」，后者答「这一句怎么回」。原话里已有对方具体说法时多半要后者。
- `dingwei` vs `celue`：前者给阶段和矛盾，后者给整套行动方案。

---

## 查询工具：`credits`

| 工具 | 入参 | 返回 |
|---|---|---|
| `credits` | 无 | 积分余额、本月剩余、签到分、今日是否已签、各工具单价（`prices`）、`unlimited` 标记 |

想报价时用这里的 `prices`，别背价格。

---

## 返回结构

付费工具：
```json
{
  "content": [{ "type": "text", "text": "……完整正文……" }],
  "structuredContent": {
    "tool": "dingwei",
    "skill": "positioning",
    "engine": "tension",
    "quota_type": "credits",
    "credits_charged": 30,
    "balance_after": 70
  }
}
```

`skill` 是内部计费口径的短名（`positioning` / `quick_profile` / `deep_profile` /
`strategy_playbook` / `strategy_reply` / `strategy_clarify`），**不用讲给用户听**。

`quota_type` 取值（兑换券已移除）：

| 值 | 意思 | 扣了什么 |
|---|---|---|
| `credits` | 免费层，直接扣积分 | 单价那么多分（六项统一 30） |
| `daily` | 学员／管理员，走每天 50 次日护栏 | 0 分 |
| `free` | 免费入口（`zhenduan`）/ 查询工具 | 0 分 |

---

## 错误码（都是 `isError: true` 的普通结果，不是 HTTP 401）

| code | 什么情况 | 怎么处理 |
|---|---|---|
| `AUTH_REQUIRED` | 付费工具没绑账号 | 把 `apply_url` 原样给用户，别重试 |
| `CREDIT_INSUFFICIENT` | 积分不够这一次 | 先给出路：注册送 500；再说差多少，别重试 |
| `DAILY_LIMIT_EXCEEDED` | 学员当日 50 次用完 | 明天恢复，别建议换方式重试 |
| `FREE_QUOTA_EXHAUSTED` | 登录免费层的 20 次用完了 | 如实说一句用完了，7 天恢复 1 次，别重试 |
| `CHAT_BLOCKED` | 游客当天 10 段用完 / 那段已过期（1 小时） | 说明限制，引导明天再来或去注册 |
| `EMPTY_INPUT` | 免费入口没给任何内容 | 让用户贴一句原话或那件事 |
| `ANALYSIS_FAILED` | 分析没跑完 | 额度已退，可原样重试一次 |
| `EMPTY_ANSWER` | 没生成出内容 | 额度已退，可重试 |

---

## 幂等

服务端对「同一把钥匙 + 同一工具 + 同一段问题」在 10 分钟内只扣一次，
**扣积分也一样**（同一段问题重试不会重复扣）。Agent 自动重试安全。
想强制算新的一条，改一下 `question` 或传 `idempotency_key`。
免费入口 `zhenduan` 不扣积分。它的请求号按「身份 + 会话 + 原话」确定性生成，
同一段里重发同一句只会回放上次答案，不会多占额度。
