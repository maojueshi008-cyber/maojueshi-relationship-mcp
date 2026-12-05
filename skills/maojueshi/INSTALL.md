# 安装说明（给 AI 看）

下载到这个包的人想装「猫爵士」。请按下面做，**只需这一个包，不要再去别处找地址**。

## 要装两样

1. **MCP 服务**：HTTP 类型，名字 `maojueshi`，地址就写在包内 `.mcp.json` 里。
   按当前客户端支持的方式添加（Claude Code、Cursor、Cline、WorkBuddy 各有各的配置格式，
   自己判断用哪种；不确定就查一下本客户端的 MCP 配置在哪）。
2. **技能**：把本包里的 `maojueshi/` 整个文件夹放到本客户端的 skills 目录
   （Claude Code 通常是 `~/.claude/skills/`，WorkBuddy 是 `~/.workbuddy/skills/`，
   别的客户端自己判断）。已存在就直接覆盖。

装完重启客户端，输入 `/` 能看到 `maojueshi` 即成功。

不用注册账号，匿名就能先试免费初步判断。
