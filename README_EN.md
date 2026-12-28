# <img src="assets/ctk-logo-tile-128.png" width="36" height="36" alt=""> China Tax Knowledge Base MCP

[中文](README.md) · [Service website](https://chinataxmcp.caixiaoyun.com.cn/) · [Connection guide](https://chinataxmcp.caixiaoyun.com.cn/testing.html)

China Tax Knowledge Base MCP connects an AI client to Chinese tax regulations, accounting standards and official guidance through the Model Context Protocol. Give it a transaction date to check which rules applied. A response can include the document number, article, effective date and a link to the issuing authority. The sources and most Skill instructions are in Chinese.

**Registration currently requires a mainland China (+86) mobile number that can receive an SMS verification code.** The 14-day free trial includes **100 calls/day**. At expiry, the account automatically falls back to the **30 calls/day free tier**, with **zero auto-renewal and no automatic charge**. [Pricing and access](docs/pricing-and-access.md) · [Personal Fair Use Policy](https://chinataxmcp.caixiaoyun.com.cn/fair-use-2026-12-23-01.html)

<img src="assets/hero.jpg" width="800" alt="Sample answer: rules in force and repealed on the chosen date, each with an official source">

## Connect a client

Add a server named `china-tax-mcp` with **Streamable HTTP** and the URL `https://mcpapi.caixiaoyun.com.cn/mcp`. In clients with OAuth 2.1 support, open the authorization page, sign in, review the requested access and approve the connection. This flow does not require an API key.

To add the server in Claude Code, run this command in your project directory.

```sh
claude mcp add --transport http china-tax-mcp https://mcpapi.caixiaoyun.com.cn/mcp
```

| Client | Setup |
| --- | --- |
| Claude Code | Open `/mcp`, select the server and authorize in your browser. [Command guide](examples/claude-code.md) |
| Cursor | Merge the server entry into `.cursor/mcp.json`, then authorize in MCP settings. [Cursor JSON](examples/cursor.json) |
| Codex | Merge the table into your personal `config.toml` and run `codex mcp login china-tax-mcp`. [Codex TOML](examples/codex.toml) |
| WorkBuddy | Search the connector catalog for **中国财税知识库 MCP**, enable it and approve access in your browser. [WorkBuddy guide](examples/workbuddy.md) |
| Other clients | Use the same URL. For key-based access, bind the bearer credential through your client's private settings. Adapt variable substitution to your client. [Generic JSON](examples/generic-streamable-http.json) |

Try asking “Which provision of China's VAT Law covers the threshold for small-scale taxpayers on 1 January 2026? Give me the article, its effective date and an official source.” Open the returned link and check Article 23. The Chinese guide includes a comparison with the rules in effect the previous day. [Three worked examples](README.md#三组真实溯源对照)

## Coverage and Skills

The public snapshot of 28 December 2026 covers more than 20,000 full-text documents and 260,000 individually locatable provisions across 24 subject areas. More than 20,000 documents have an official source URL. The service refreshes its public figures with weekly data updates. [Dated snapshots](docs/weekly-updates.md)

The 12 companion Skills cover general research, specialist practice, a coordinated practice team and exam preparation. Choose the practice team or individual practice Skills for the same task. Download an original ZIP from the official catalog. For an identically named GitHub Release asset, compare its SHA-256 with the official checksum list for **that version**. [Definitions and download links](README.md#12-枚财税-skill) · [Official checksums](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/SHA256SUMS)

The CaiXiaoYun One membership (¥9.9 a month or ¥99 a year) and the lifetime knowledge-base licence (¥399) include 500 calls/day for individual use. The single-user commercial plan (¥299 a year) includes 2,000 calls/day. Enterprise pricing, quotas and service levels are set by written agreement. [Official pricing](https://chinataxmcp.caixiaoyun.com.cn/pricing.html)

## Service operator

The product and remote service are operated and maintained by **财小云（CaiXiaoYun · 深圳市财芯科技有限公司，<https://caixiaoyun.com.cn>）**. The MIT license covers the repository documentation, examples and Skill definitions. The remote service and its regulatory materials have separate terms. [License and scope](LICENSE)

## Maintainer / Author

Initiated by Haning ([@Oxforce](https://github.com/Oxforce)), focusing on China finance & tax digitalization and verifiable AI infrastructure (personal profile and opinions are independent of any employer).

## Contact

For account or commercial inquiries, email [info@caixiaoyun.com.cn](mailto:info@caixiaoyun.com.cn) or use the [CaiXiaoYun WeCom support QR code](assets/team-wecom.png). For a public bug report or policy coverage request, use [GitHub Issues](https://github.com/Oxforce/china-tax-mcp/issues).
