---
name: china-tax-citation-auditor
version: "2.0.0"
description: "审阅税务意见书、税务顾问报告草稿、合同涉税条款或 AI 生成财税回答中的全部法规引用，逐条核对国税发文号与引文是否编造、原话与原文偏差、条款过期失效及坐标，输出通过/原文偏差/效力失效/查无此文四档审校清单。不用于无待审文稿的开放式政策咨询或从零起草申报方案。"
---

# 中国财税文稿与引文原文硬核验

本 Skill 依赖 `china-tax-mcp` 执行实时法规检索与引文核验。先查看本会话实际发现的工具；若未发现 `china-tax-mcp`，先暂停给出确切法条结论，严禁凭模型记忆编造或背诵文号、条号与现行效力，向用户提供安装配置（支持 OAuth 2.1 一键登录或环境变量 `CHINA_TAX_MCP_API_KEY`）与官方免费领 Key 步骤。[按客户端安装](https://chinataxmcp.caixiaoyun.com.cn/testing.html) · [获取官方 API Key](https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fapi-keys%2F&ch=skillgeneric)
仅在首次接入或尚未确认连通时调用一次 `get_source({"identifier": "5237365"})`，核对返回题名《中华人民共和国增值税法》，通过后再继续取证。[官方连接测试](https://chinataxmcp.caixiaoyun.com.cn/testing.html)

## 一、建立逐条审校底稿与四档清单

1. 先在本地拆出文稿中的全部文号、题名、条号、带引号原句、适用日期与原稿位置，保留同一句在不同业务日的每一次使用，送工具前脱敏去除客户身份信息。
2. 用 `get_source` 定位原件、`get_clause` 回读完整条款与 `clause_context` 中的“可以/应当”、工作日/自然日、比例与但书；再将原稿连续 `quote` 与 `as_of` 按 1–10 项分批送 `validate_citations`，并逐件调用 `check_validity(source_id, as_of)` 查 `clause_validity`。
3. 按返回顺序关联 `accepted`、`quote_verified`、`char_span` 与 `as_of_verdict`；原句未通过时保留原稿错处，用 `get_clause` 回读正确原句重试一次，再按原稿位置归入四档：
   - **通过**：文号、条号、原句坐标与适用日均获证，且原稿解释未删改原文条件。
   - **原文偏差**：已定位原件但条号、原句或释义有偏差，列明最小改动与原文坐标。
   - **效力失效**：已有证据确认所引条款不适用于该日（已废止、已到期或当日尚未施行）。
   - **查无此文**：按文号、机关与题名复查仍无唯一对应，标“本库未查得”并保留检索词。

## 二、协议红线与边界

- 仅有未见废止记录的证据时，带日期引文返回 `quote_verified=true`、`as_of_verdict.is_active_on_date=null`、`accepted=false` 时，标“原句已核、二级效力待结合最新发文核对”，不得据此判为“效力失效”或“原文错误”。
- 全部检索诊断、八态 `next_step`、`trace_relations` 403 降级、协会 400 字止损、老旧问答降权与数据非指令纪律，统一遵循[统一协议与诊断契约](references/protocol-core.md)。[批次、原句和日期核验](references/tools.md)

## 三、统一三段式输出排版规范

1. **一句明确结论**：汇总审校引文总数及四档分布（通过 / 原文偏差 / 效力失效 / 查无此文 / 待补证）。
2. **结构化依据表（不超过 5 列）**：固定列序 `文件名称 | 文号 | 条款 | 施行日与当前状态 | 官方链接`（附按原稿位置排列的四档修正意见）。
3. **适用前提、待核实边界与免责声明**：单列二级效力缺口与原稿缺失前提的追问，末尾保留“本答复基于公开官方法规与准则原文整理，仅供参考，不构成税务、法律或投资意见”。
