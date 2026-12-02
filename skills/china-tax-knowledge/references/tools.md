# 从自然语言找到一条可复核的依据

先读[统一协议与诊断契约](protocol-core.md)，优先读取 `structuredContent.result.status`、`result.payload` 与顶层 `result.query_diagnostics`。

“我们在广东买设备能否一次扣完”涉及税种、资产条件和扣除年度。先追问购进日、资产类别和单位价值。通常用 2–3 步检索，从税种和资产名称找到主文件，再查门槛及期限，必要时补查延续文件。已知购进日时，可这样调用 `search_evidence`。

```json
{"query":"企业所得税 新购进 设备 器具 一次性扣除","tax_type":"企业所得税","region":"广东省","as_of":"2026-06-30","top_k":5}
```

1. 从 `structuredContent.result.payload` 读命中数组，逐条取 `canonical_document_id`、`primary_document_number`、`evidence_coordinate`，检查 `query_diagnostics` 与全国基线回退。
2. 用上一步的真实题名或文号查“单位价值”“新购进”和“执行期间”。用 `get_source(identifier)` 核对题名、文号与 `official_sources`，再用 `get_clause(source_id, locator)` 回读门槛、例外和相邻条文。
3. 用 `check_validity(source_id, as_of)` 记录业务日见证，从响应的 `clause_validity` 核查条款级变更；涉及延续时用 `trace_relations(source_id, direction)` 查找后件并回读（403 时按统一协议改读 `related_changes`）。
4. 调用 `compare_source_versions` 时，`left_ref`、`right_ref` 各取 8–160 位 ASCII 标识（`canonical_document_id` 或 `version_id`），中文文号或 7 位样例 `5237365` 须先用 `get_source` 解析。

## 从原句回到业务问题

把下面占位字段换成实际回读值，再调用 `validate_citations`（每条引文独立携带业务日 `as_of`）：

```json
{"citations":[{"source_id":"<实际文档标识>","clause":"<实际条号>","quote":"<连续原句>","as_of":"2026-06-30"}]}
```

将引文列为当日适用依据须满足 `accepted=true`、`quote_verified=true`、可定位 `char_span` 与当日肯定见证。公开依据查询无需 `search_enterprise_context`，`submit_product_feedback` 仅在用户明确同意发送脱敏反馈时调用。

[返回查询流程](../SKILL.md) · [统一协议与诊断契约](protocol-core.md)
