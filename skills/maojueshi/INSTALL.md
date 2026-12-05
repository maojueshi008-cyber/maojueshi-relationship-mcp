# 安装说明（给 AI 看）

下载到这个包的人想装「猫爵士」。按下面做，**只需这一个包，不要再去别处找地址**。

## 要装三样（第 3 步最容易漏，漏了指令就用不了）

### 1. MCP 服务
HTTP 类型，名字 `maojueshi`，地址就写在包内 `.mcp.json` 里。
按当前客户端支持的方式添加（Claude Code、Cursor、Cline、WorkBuddy 各有各的配置格式，
自己判断用哪种；不确定就查一下本客户端的 MCP 配置在哪）。

### 2. 技能（提供详细规则和话术）
把包里的 `maojueshi/` 整个文件夹放到本客户端的 skills 目录：
- Claude Code：`~/.claude/skills/`
- WorkBuddy：`~/.workbuddy/skills/`
- 别的客户端自己判断。已存在就直接覆盖。

### 3. 命令（`/maojueshi:zhenduan` 这类指令靠它，**必装**）
把包里的 `maojueshi-commands/` 整个文件夹，放到本客户端的 commands 目录下，
**文件夹名保持 `maojueshi` 不变**：
- Claude Code：`~/.claude/commands/maojueshi/`
- 其他客户端：找它的自定义命令目录，同样建一个 `maojueshi` 子文件夹放进去

放好后，这 9 条指令才真正存在：
`/maojueshi:zhenduan`、`dingwei`、`kuaisufenxiren`、`fenxishuren`、
`celue`、`liaotian`、`shuli`、`credits`、`zhushi`。

> 为什么必须单独装命令：技能（SKILL.md）本身只会注册一个 `/maojueshi`，
> 它里面的文字不会自动变成斜杠指令。只有 commands 目录里的 `.md` 文件才会。

## 装完怎么确认

重启客户端后：
1. 输入 `/` 能看到 `maojueshi` —— 技能装好了。
2. 输入 `/maojueshi:zhenduan` 能直接调起免费聊天 —— 命令装好了。
3. 让 AI 调一次 `zhenduan`，能正常回话 —— MCP 连上了。

不用注册账号，匿名就能先试免费聊天。
要用付费分析（定位/识人/分析熟人/打法/回话/理清思路，各 30 积分），
去 https://fsdyj.cc 注册，新账号送 500 积分。
