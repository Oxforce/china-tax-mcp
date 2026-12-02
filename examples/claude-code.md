# 在 Claude Code 中接入

在终端添加远程服务。此命令使用默认的本地作用域，配置对当前用户和当前项目生效。

```sh
claude mcp add --transport http china-tax-mcp https://mcpapi.caixiaoyun.com.cn/mcp
```

1. 在该项目中启动 Claude Code，输入 `/mcp`，选择 `china-tax-mcp` 并开始身份验证。
2. 在浏览器核对客户端名称及访问范围，用手机号登录后点击“同意授权并连接”。首次注册需要可接收短信的中国大陆 `+86` 手机号。
3. 回到会话提问：“请查《中华人民共和国增值税法》第二十三条，给出施行日期、条款和官方原文链接。”打开返回的官方页面核对条号。

已有同名配置时，先在 `/mcp` 查看地址和授权状态。客户端无法打开浏览器时，可按通用示例配置只在本机读取的环境变量。[通用配置](generic-streamable-http.json) · [Claude Code 官方文档](https://code.claude.com/docs/en/mcp) · [财小云接入向导](https://chinataxmcp.caixiaoyun.com.cn/testing.html)
