---
description: 免费聊天：多轮聊下来给你一份关系诊断，告诉你现在是红灯、黄灯还是绿灯
argument-hint: [你想说的情况]
---
调用猫爵士的 `zhenduan` 工具（MCP 里叫 `mcp__maojueshi__zhenduan`）。

用户说的情况：
$ARGUMENTS

做法：
1. 用户还没说具体情况时，先问一句，别空跑。
2. 把用户的话作为 `question` 传进去；第一次不要带 `session_id`。
3. 拿到结果后：先给一句结论，再讲依据（哪几件具体的事），最后**原样**说出红/黄/绿灯和那一句理由。
4. 记住返回的 `session_id`，用户接着说的时候带回去，才算同一段对话。
5. 不编剩余次数、不报倒计时；额度用完就直接说用完了。
6. 只判断、不给打法。用户要打法或话术时，提示用 `/maojueshi:celue`、`/maojueshi:liaotian`。
