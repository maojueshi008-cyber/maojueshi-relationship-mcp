# 工具参数与返回

服务端：`POST https://fsdyj.cc/emotion-qa/api/v1/mcp`
协议：MCP Streamable HTTP / JSON-RPC 2.0，**无状态**——`tools/call` 可直接发，不用先 `initialize`。
鉴权：`Authorization: Bearer <你的 API Key>`（`eqa_` 开头，在 fsdyj.cc 账号里领），或链接里带 `?key=eqa_xxx`。

`GET /api/v1/mcp/info` 是公开的人话版说明，不需要钥匙。

**工具名就是子指令名**（统一用拼音，望文生义）：
`zhenduan` / `dingwei` / `kuaisufenxiren` / `fenxishuren` / `celue` / `liaotian` / `shuli` / `credits`。

**触发规则：必须用户点名工具才调用，禁止凭一句自然语言自行挑工具**（六个付费工具一次 30 分，串用白扣钱）。
用户没点名时，引导用免费的 `zhenduan`（免费初步判断），或先把工具列给用户选。

**计费单位是「条」**：一条 = 发出去的一条消息（打字按回车/点发送一次），同一条里换多少行都只算一条。
用一条扣一条，没有会话凭据——调用一次付费工具 = 直接按条扣积分。

---

## 九个工具总览

| 工具 | 中文 | 花费 | 额外入参 | 要账号 |
|---|---|---|---|---|
| `zhushi` | 看说明（菜单） | 免费 | — | 否 |
| `zhenduan` | 免费初步判断 | **免费（有额度）** | `question` + 可选 `clarify_history` | 否 |
| `dingwei` | 关系定位 | 30 | `relationship_id`（可选） | 是 |
| `kuaisufenxiren` | 快速识人 | 30 | — | 是 |
| `fenxishuren` | 分析熟人 | 30 | `relationship_id`（可选） | 是 |
| `celue` | 给我一套打法 | 30 | `relationship_id`（可选） | 是 |
| `liaotian` | 如何回话 | 30 | `relationship_id`（可选） | 是 |
| `shuli` | 思路澄清 | 30 | — | 是 |
| `credits` | 查积分与单价 | 免费 | — | 是 |

价格由 `credits` 一并返回（`prices` 字段），`tools/list` 里不写价格。

---

## 免费入口：`zhenduan`
和网站共用免费初步判断引擎，返回现状、下一步、暂时别做和停止条件。不扣积分。
`question` 必填；需要澄清时工具返回 `CLARIFY_REQUIRED` 与 `next_question`，等用户补充后带原问题与累计 `clarify_history: [{"q": "...", "a": "..."}]` 调用。
成功返回 `code: OK`、`report` 和 `followups`（建关系、思路澄清、打法），都是可选入口。额度用完以 `FREE_DIAGNOSIS_LIMIT` 为准，不重试或绕过。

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
    "quota_type": "credits",
    "credits_charged": 30,
    "balance_after": 70
  }
}
```

返回里可能还有其他内部字段，**不用讲给用户听**。

`quota_type` 取值：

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
| `FREE_DIAGNOSIS_LIMIT` | 免费初步判断达到来源或全站配额 | 转述提示，不重试、不转付费 |
| `EMPTY_INPUT` | 免费入口没给任何内容 | 让用户贴一句原话或那件事 |
| `ANALYSIS_FAILED` | 分析没跑完 | 额度已退，可原样重试一次 |
| `EMPTY_ANSWER` | 没生成出内容 | 额度已退，可重试 |

---

## 幂等

服务端对「同一把钥匙 + 同一工具 + 同一段问题」在 10 分钟内只扣一次，
**扣积分也一样**（同一段问题重试不会重复扣）。Agent 自动重试安全。
想强制算新的一条，改一下 `question` 或传 `idempotency_key`。
免费初步判断不扣积分。收到报告或额度提示后不自动重发。
