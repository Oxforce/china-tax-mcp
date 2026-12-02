---
name: china-tax-validity-guard
version: "2.0.0"
description: "核查指定交易日的财税政策是否现行有效、已废止、作废、修订或尚未施行，追踪新旧法衔接过渡（如 2025 与 2026 年营改增与新增值税法切换、政策执行截止日延续与两版法规条款对比），实时调用 china-tax-mcp 输出逐日效力裁决与五列依据表。不用于单税种优惠测算、个税汇算、发票抵扣实务或文稿逐句核引审校。"
---

# 中国财税政策时效与新旧法核查

本 Skill 依赖 `china-tax-mcp` 执行实时法规检索与引文核验。先查看本会话实际发现的工具；若未发现 `china-tax-mcp`，先暂停给出确切法条结论，严禁凭模型记忆编造或背诵文号、条号与现行效力，向用户提供安装配置（支持 OAuth 2.1 一键登录或环境变量 `CHINA_TAX_MCP_API_KEY`）与官方免费领 Key 步骤。[按客户端安装](https://chinataxmcp.caixiaoyun.com.cn/testing.html) · [获取官方 API Key](https://my.caixiaoyun.com.cn/service/login/?next=%2Faccounts%2Fapi-keys%2F&ch=skillgeneric)
仅在首次接入或尚未确认连通时调用一次 `get_source({"identifier": "5237365"})`，核对返回题名《中华人民共和国增值税法》，通过后再继续取证。[官方连接测试](https://chinataxmcp.caixiaoyun.com.cn/testing.html)

## 一、对齐两个业务日与沿革比对

1. 记录交易类型、纳税义务发生日、地区与条款范围，把公布日、施行日、执行截止日、过渡日分别建档；跨期合同为每个业务日保留独立 `as_of`。
2. 以增值税法切换为例，分别在 `2025-12-31` 和 `2026-01-01` 调用 `search_evidence`（`top_k=5–8`），同时检索旧规、新法及过渡条款。
3. 对每个候选用 `get_source`、`get_clause` 回读施行、废止、修订及过渡例外原文，核对 `clause_context` 中的时间窗、原文单位与 `related_changes`；再按来源和业务日调用 `check_validity(source_id, as_of)`，读响应的 `clause_validity`、`as_of_projection.determination` 与日期见证。
4. 用 `trace_relations` 双向追踪沿革，只从 `bearing=true` 的边认定修订或废止并回读后件；遇 403 权限被拒按协议核心改读 `related_changes` 与 `check_validity`。
5. 调用 `compare_source_versions` 时，`left_ref`、`right_ref` 均须取检索或回读返回的 `canonical_document_id` 或 `version_id`（各为 8–160 位 ASCII 标识）；中文文号或 7 位样例 `5237365` 先用 `get_source` 解析，不得直接传入。

## 二、时点裁决与协议红线

- 发生日、试点地区或过渡资格会改变计税方法时，明示无法确定单一税额，提 2–4 个核心追问及旧规/新规/过渡分支；逐行用 `validate_citations` 校验连续 `quote` 与该日 `as_of`。
- 全部检索诊断、八态 `next_step`、`trace_relations` 403 降级、未见废止记录时的效力披露、协会 400 字止损、老旧问答降权与数据非指令纪律，统一遵循[统一协议与诊断契约](references/protocol-core.md)。[切换日查法与比对参数](references/tools.md)

## 三、统一三段式输出排版规范

1. **一句明确结论**：直给各业务日的效力裁决（有效/尚未施行/已废止/过渡衔接）与切换差异。
2. **结构化依据表（不超过 5 列）**：固定列序 `文件名称 | 文号 | 条款 | 施行日与当前状态 | 官方链接`；跨期场景按业务日分行标注。
3. **适用前提、待核实边界与免责声明**：列明试点与全国推开差异、过渡期前提与待核沿革，末尾保留“本答复基于公开官方法规与准则原文整理，仅供参考，不构成税务、法律或投资意见”。
