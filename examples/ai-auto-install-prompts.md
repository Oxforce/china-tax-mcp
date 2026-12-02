# AI 自动接入提示词

从下列两段中选择一段，完整复制给要接入的客户端。两段均与[官网接入向导](https://chinataxmcp.caixiaoyun.com.cn/testing.html#ai-install)的复制内容一致。

## Mode A · 仅连接远程 MCP

```text
请帮我自动接入“中国财税知识库 MCP”。

服务 ID / Server Name：china-tax-mcp
MCP 地址：https://mcpapi.caixiaoyun.com.cn/mcp
客户端能力：https://console.caixiaoyun.com.cn/accounts/api/install/capabilities/
发送验证码：https://console.caixiaoyun.com.cn/accounts/api/install/challenge/
验证并签发：https://console.caixiaoyun.com.cn/accounts/api/install/verify/
隐私说明：https://chinataxmcp.caixiaoyun.com.cn/privacy.html
同意版本：2026-07-26

请按以下顺序完成，不要让我手动复制或配置 Key：
1. 读取“客户端能力”。client_type 只作匿名产品统计，未知时使用 generic；它不是白名单，不影响安装资格或配置内容，也不得按客户端名称猜测配置路径。只要当前 Agent 支持远程 Streamable HTTP MCP，并能安全写入自己的私有配置，就可以继续。
2. 核对 service_id、server_name 均为 china-tax-mcp，地址为上述 MCP 地址；已有同地址配置时先询问，不自行删除或覆盖。若当前客户端原生支持 OAuth 2.1 浏览器登录，也可直接配置上述 MCP 地址并引导我在浏览器完成登录授权；否则按第 3–4 步自动领 Key。
3. 展示隐私说明并取得我的明确同意，再询问手机号或已开通的登录邮箱，发送验证码，并让我在聊天中输入验证码完成签发。新用户仍使用手机号注册（注册即享 14 天免费体验期）。
4. api_key 与 client_config 是一次性秘密。直接写入当前 Agent 官方支持的私有配置或安全凭据存储，不在聊天、终端、日志、URL、截图或公开文件中显示。
5. 重新加载连接，完成 initialize 和 tools/list；再用一个自然语言财税问题验证是否能返回相关文件、具体位置和官方来源。

最后只告诉我：是否接入成功、service_id / server_name（均应为 china-tax-mcp）、掩码 Key 指纹（或 OAuth 授权状态）和验证结果。无法安全自动配置时，再打开 https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fdashboard%2F&ch=promptmcp 让我从网站接入。
```

## Mode B · 连接 MCP 并选择实务 Skill

```text
请帮我自动接入“中国财税知识库 MCP”，并在连好后按当前客户端规范安装配套实务 Skill。

服务 ID / Server Name：china-tax-mcp
MCP 地址：https://mcpapi.caixiaoyun.com.cn/mcp
客户端能力：https://console.caixiaoyun.com.cn/accounts/api/install/capabilities/
发送验证码：https://console.caixiaoyun.com.cn/accounts/api/install/challenge/
验证并签发：https://console.caixiaoyun.com.cn/accounts/api/install/verify/
配套 Skill 清单资源：china-tax-mcp://meta/packs
Skill 官方下载前缀：https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/
Skill 下载说明页：https://chinataxmcp.caixiaoyun.com.cn/skills.html
隐私说明：https://chinataxmcp.caixiaoyun.com.cn/privacy.html
同意版本：2026-07-26

请按以下顺序完成：
1. 先按远程 MCP 自动接入流程完成连接：读取“客户端能力”（client_type 仅作匿名产品统计，未知用 generic，不猜测配置路径）；核对 service_id 与 server_name 均为 china-tax-mcp 且不擅自覆盖已有配置；展示隐私说明并取得我明确同意后，通过浏览器 OAuth 授权或手机/已核验邮箱验证码签发凭据。api_key 与 client_config 是一次性秘密，静默写入当前客户端私有配置或安全凭据存储，不在聊天、终端、日志、URL、截图或公开文件中显示。
2. 重新加载连接并完成 initialize、tools/list 与首连自检。
3. 读取只读资源 china-tax-mcp://meta/packs 获取最新 12 枚实务 Skill 的版本号、下载地址与 SHA-256 校验值；若当前客户端支持安装 Skill，先询问我选择“总专家团整包（china-tax-expert-team）”或“通用 + 专项单点 Skill”（二者互斥，避免同时安装造成触发竞争）。取得确认后仅允许从 https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/ 下载压缩包（拒绝任何其他主机地址），下载后必须核对 SHA-256，任一文件哈希不一致立即停止安装并删除已下载文件，校验通过后再装入当前客户端官方 Skill 目录。
4. 用一个真实自然语言财税问题测试验证，按“结论 → 五列依据表 → 适用前提与免责声明”输出核验结果。

最后只汇报：MCP 接入状态、掩码凭据指纹（或 OAuth 状态）、已安装的 Skill 名称与版本号（若未安装则给官方下载页链接）及首问验证结果。任一步无法安全自动完成时，直接给出 https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fdashboard%2F&ch=promptskill 让我通过网页兜底完成。
```
