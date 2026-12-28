# <img src="assets/ctk-logo-tile-128.png" width="36" height="36" alt=""> 中国财税知识库 MCP · China Tax Knowledge Base MCP

[English](README_EN.md) · [产品官网](https://chinataxmcp.caixiaoyun.com.cn/) · [接入向导](https://chinataxmcp.caixiaoyun.com.cn/testing.html)

[![Streamable HTTP](https://img.shields.io/badge/MCP-Streamable_HTTP-126596)](examples/generic-streamable-http.json) [![OAuth 2.1](https://img.shields.io/badge/Auth-OAuth_2.1-08775b)](https://chinataxmcp.caixiaoyun.com.cn/testing.html#route-oauth) [![MIT License](https://img.shields.io/badge/License-MIT-475569)](LICENSE)

中国财税知识库 MCP 是可追溯的财税 AI 基础设施，为 AI 提供带文号、条款、施行状态和官方出处的财税依据。通过模型上下文协议（MCP），AI 客户端可按业务日查政策、找条款、核引用，让 AI 回答财税问题，有据可查。

<img src="assets/hero.jpg" width="800" alt="让 AI 回答财税问题，有据可查。右侧是一次真实返回：小规模纳税人月销 8.5 万元，按业务日列出现行和已废止的依据">

## 1 分钟快速开始

1. **在 WorkBuddy 中**，进入连接器入口，搜索 **中国财税知识库 MCP** 并点击“启用”。**在其他支持 OAuth 2.1 的客户端中**，添加远程服务 `china-tax-mcp`，传输选 **Streamable HTTP**，地址填 `https://mcpapi.caixiaoyun.com.cn/mcp`。[WorkBuddy 直达指引](https://chinataxmcp.caixiaoyun.com.cn/testing.html#marketplace)
2. 浏览器打开后，用手机号登录，核对客户端名称与访问范围，点击“同意授权并连接”。首次注册需要可接收短信的中国大陆 `+86` 手机号。浏览器授权无需创建 API Key。[OAuth 2.1 授权指引](https://chinataxmcp.caixiaoyun.com.cn/testing.html#route-oauth)
3. 回到客户端问 **“请查《中华人民共和国增值税法》第二十三条，给出施行日期和官方原文链接。”** 打开返回的出处，核对文件题名和条号。[更多可直接提问的示例](examples/sample-prompts.md)

| 客户端 | 配置与首次验证 | 示例 |
| --- | --- | --- |
| WorkBuddy | 搜索连接器全名，启用并完成浏览器授权 | [搜索与启用](examples/workbuddy.md) |
| Claude Code | 用 `claude mcp add --transport http` 添加地址，在 `/mcp` 中授权 | [完整命令](examples/claude-code.md) |
| Cursor | 合并服务条目到 `.cursor/mcp.json`，在 MCP 设置中连接并授权 | [Cursor JSON](examples/cursor.json) |
| Codex | 合并服务条目到个人 `config.toml`，运行 `codex mcp login china-tax-mcp` | [Codex TOML](examples/codex.toml) |
| 其他远程 MCP 客户端 | 按上方名称、地址和传输方式配置。仅支持 Key 的客户端使用 Bearer 鉴权 | [通用 JSON](examples/generic-streamable-http.json) |

通用 JSON 的环境变量引用需由客户端解析。若其语法不同，请在客户端的私有凭据设置中绑定 MCP API Key。也可让 Agent 按官网原文代办，模式 A 仅接入服务，模式 B 接入后按需安装实务 Skill。[复制 Mode A / Mode B](examples/ai-auto-install-prompts.md)

## 数据覆盖

**数据更新至 2026 年 12 月 28 日。** 官网覆盖量和截止日期随后续数据更新同步刷新，本仓按日期留存基线。[更新记录](docs/weekly-updates.md)

| 可查询的内容 | 公开规模 |
| --- | --- |
| 全文与字数 | 2 万余份文件，8,000 余万字 |
| 条款定位与原文追溯 | 26 万余条可定位条款，2 万余份文件带官方原文网址 |
| 文件沿革 | 法规关联关系 2 万余条 |
| 范围与新增 | 24 个核心主题领域，2026 年新增 1,600 余份 |

## 三组真实溯源对照

以下案例取自官网 2026-12-04 导出的只读示例。表中的结论对应所列业务日。企业办理申报时，还需核实本企业的事实和适用条件。

<img src="assets/by-date.jpg" width="800" alt="按业务日查政策的示例：结论、依据清单、施行状态和官方原文摘录">

### 1. 同是月销售额 8.5 万元，跨年后依据如何变化？

按月申报的小规模纳税人询问免税和开专票。只回答“10 万元以下免税”会漏掉起征点是否含本数，也无法判断旧文何时停止适用。

- **2025-12-31** 适用“月销售额 10 万元以下（含本数）”，8.5 万元符合金额条件。《增值税法》次日施行。[两部门公告 2023 年第 19 号第一项](https://szs.mof.gov.cn/zhengcefabu/202308/t20230802_3899759.htm) · [税务总局公告 2023 年第 1 号第一项](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5196798/content.html)
- **2026-01-01** 新法按“未达到起征点”判断，月起征点为 10 万元。8.5 万元可免征，可就需开专票的应税交易放弃免税并按规定纳税。旧征管公告自当日废止。[《增值税法》第二十三条](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5237365/content.html) · [两部门公告 2026 年第 10 号第一项](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5247434/content.html) · [税务总局公告 2026 年第 4 号第一、五项](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247426/content.html)

### 2. 380 万元检测仪器，税前扣除与账上折旧怎么做？

制造企业在 2026 年新购检测仪器。只回答“500 万元以下可以一次扣除”，会漏掉资产范围，也容易把税务处理直接当成会计分录。

按 2026-01-01 的业务日回查，两种处理各有依据。

- **税前可选择一次性扣除。** 2024 至 2027 年新购进、单位价值不超过 500 万元的设备器具适用，房屋、建筑物除外。应核实购进及投入使用时点并留存凭证。[两部门公告 2023 年第 37 号第一、二项](https://szs.mof.gov.cn/zhengcefabu/202309/t20230904_3905381.htm)
- **账上仍须计提折旧。** 符合固定资产确认条件的检测仪器，在使用寿命内计提折旧。选择税前一次性扣除会产生税会时间性差异。[《企业会计准则第 4 号》第十四条](https://kjs.mof.gov.cn/zt/kjzzss/kuaijizhunzeshishi/200806/t20080618_46213.htm) · [《企业所得税法实施条例》第五十九条](https://xzfg.moj.gov.cn/front/law/detail?LawID=1741)

### 3. 税务意见草稿中的三条引用能否保留？

草稿列出两处法条和一个文号。仅看题名无法确认引文是否成立。以 2026-01-01 为业务日逐项回查，结果如下。

| 草稿所引依据 | 回查结果 |
| --- | --- |
| 《企业所得税法》第三十条，研发费用加计扣除 | 原文支持。具体比例和适用行业仍须核对配套公告。[第三十条原文](https://fgk.chinatax.gov.cn/zcfgk/c100009/c5193018/content.html) |
| 《企业所得税法实施条例》第四十三条，业务招待费 | 原文支持，可核对发生额的 60% 与当年销售（营业）收入的 5‰ 两项限制。[第四十三条原文](https://xzfg.moj.gov.cn/front/law/detail?LawID=1741) |
| 财税〔2025〕999号 | **待核验。** 库内未定位到对应公开文件。请起草人补充发文机关或原件，取得依据前从正式意见中移出。 |

## 知识图谱

一份文件依据什么、改过什么、被什么替代，画在一张图上。打开网页注册登录就能看。[打开知识图谱](https://chinataxmcp.caixiaoyun.com.cn/graph/)

<img src="assets/graph.jpg" width="800" alt="知识图谱里财税〔2016〕36号的关系图：哪些文件改动了它，它又改动了哪些文件">

## 12 枚财税 Skill

各 Skill 定义了客户端处理一类任务时的检索顺序、核验条件和输出格式。实务总专家团与“通用 + 专项单点”二选一，以免对同一提问重复触发。考试专家团单独用于备考。

| Skill 定义与适用任务 | 官网 ZIP |
| --- | --- |
| [财税实务专家团](skills/china-tax-expert-team/SKILL.md) · 一项交易涉及多个税种时，按问题分派取证并统一审引文。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-expert-team.zip) |
| [通用依据查询](skills/china-tax-knowledge/SKILL.md) · 从业务描述定位文件、条文和业务日效力。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-knowledge.zip) |
| [政策时效与新旧法](skills/china-tax-validity-guard/SKILL.md) · 对照两个业务日，查清施行、过渡与废止。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-validity-guard.zip) |
| [税收优惠适用](skills/china-tax-incentive-checker/SKILL.md) · 逐项核对适用条件、门槛和待补资料。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-incentive-checker.zip) |
| [文稿引文核验](skills/china-tax-citation-auditor/SKILL.md) · 把意见稿中的文号、引句与官方原文逐项对照。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-citation-auditor.zip) |
| [跨境支付与税收协定](skills/china-tax-crossborder-withholding/SKILL.md) · 核查对外付款代扣义务、居民身份与协定条件。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-crossborder-withholding.zip) |
| [股权、信托与重组](skills/china-tax-equity-ma-advisor/SKILL.md) · 查股权转让计税依据、重组条件和申报材料。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-equity-ma-advisor.zip) |
| [个税与薪酬激励](skills/china-tax-iit-payroll/SKILL.md) · 核查年终奖、专项附加扣除和股权激励。 | [1.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-iit-payroll.zip) |
| [企业所得税汇算清缴](skills/china-tax-cit-annual-filing/SKILL.md) · 从费用扣除、亏损结转定位年度纳税调整。 | [1.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-cit-annual-filing.zip) |
| [进项抵扣与扣除凭证](skills/china-tax-invoice-deduction/SKILL.md) · 核对数电票、进项转出和扣除凭证补救条件。 | [1.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-invoice-deduction.zip) |
| [会计准则与税会差异](skills/china-tax-accounting-treatment/SKILL.md) · 查准则条款、账务处理和税会差异。 | [1.1.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-accounting-treatment.zip) |
| [财税考试专家团](skills/china-tax-exam-team/SKILL.md) · 按考纲年份拆题，复核模拟题答案、算式和引文。 | [2.0.1](https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-exam-team.zip) |

仓内保留 12 枚 Skill 的定义及纯文本依赖。专家指南与路由表收在各自的 `references/` 中，来源状态使用公开表述。上表提供官网原版 ZIP 的下载直链，每个包的 SHA-256 见发行清单。[官网安装说明](https://chinataxmcp.caixiaoyun.com.cn/skills.html) · [版本与下载清单](skills/skills-manifest.json) · [仓内校验清单](skills/SHA256SUMS)

如果从 [GitHub Releases](https://github.com/Oxforce/china-tax-mcp/releases) 下载，请选择 Release 附件中原名的 Skill ZIP，从同一标签取出 `skills/SHA256SUMS` 放在下载目录。对照同版本官网清单后，运行下方最后一条命令，结果应为 `OK`。GitHub 自动生成的 Source code 归档不适用这份清单。

```sh
# 从官网校验当前版本。已有同版本 Release 附件和清单时，只运行最后一条命令。
curl -fSLO https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/SHA256SUMS
curl -fSLO https://chinataxmcp.caixiaoyun.com.cn/downloads/skills/china-tax-knowledge.zip
awk '$2 == "china-tax-knowledge.zip"' SHA256SUMS | shasum -a 256 -c -
```

Linux 可将最后一段命令 `shasum -a 256 -c -` 换为 `sha256sum -c -`。文件名或校验值不匹配时请停止安装并重新核对版本。

## 套餐与额度

日额度按工具调用次数计，一次提问可能用到多次。手机号注册后有 **14 天免费体验，100 次/日**，之后转为 **30 次/日** 的免费版，不自动扣费。会员和终身版都是一次付款，到期不自动续费。[合理使用政策](https://chinataxmcp.caixiaoyun.com.cn/fair-use-2026-12-23-01.html)

| 方案 | 价格 / 有效期 | 额度 |
| --- | --- | --- |
| 新用户体验 | 免费 / 14 天 | 100 次/日 |
| 免费版 | 免费 | 30 次/日 |
| 财小云 One 会员 | ¥9.9 / 月，或 ¥99 / 年 | 500 次/日 |
| One 商用版 | ¥299 / 年，含个人商用授权 | 2,000 次/日 |
| 知识库终身版 | ¥399 / 一次买断 | 500 次/日 |
| 高校师生 | 通过教育认证 | 200 次/日 |
| 团队版 | 申请首批试点 | 全队共享 |
| 企业版 | 书面合同约定 | 合同约定 |

One 会员按年买 12 个月送 3 个月，2027 年 1 月 31 日 24:00 截止。终身版限本人自用，至少保障 36 个月。可以在已连接的客户端询问套餐、到期日和剩余额度。[完整权益说明](docs/pricing-and-access.md) · [官网定价](https://chinataxmcp.caixiaoyun.com.cn/pricing.html)

## 所属与运营

中国财税知识库 MCP 为 **中兴新云旗下** 产品，由 **深圳市财芯科技有限公司（财小云，<https://caixiaoyun.com.cn>）** 运营。公开仓的文档、示例与 Skill 定义采用 MIT 许可。远程服务使用与法规资料另有适用条款。[许可证与适用范围](LICENSE)

## 发起人与作者背景（Maintainer / Author）

项目由 Haning（[@Oxforce](https://github.com/Oxforce)）发起，聚焦中国财税数字化与可追溯 AI 基础设施实践（本仓仅发布产品公开文档与财税 Skill，不代表任何个人雇主观点）。

## 联系与交流

接入、账户与组织服务可联系财小云企微客服，或发邮件至 [info@caixiaoyun.com.cn](mailto:info@caixiaoyun.com.cn)。可公开复现的问题和法规收录建议请提交 [GitHub Issues](https://github.com/Oxforce/china-tax-mcp/issues)。个人财税数字化与 AI 实践交流可通过作者博客 [Haning.me](https://Haning.me) 或个人主页邮箱联系。

<img src="assets/team-wecom.png" width="180" height="180" alt="财小云企业微信客服二维码">

[常见问题](docs/faq.md) · [安全问题报告](SECURITY.md) · [仓库更新记录](CHANGELOG.md)
