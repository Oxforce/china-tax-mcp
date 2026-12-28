# 切换日前后一日怎么核

先读[统一协议与诊断契约](protocol-core.md)，优先读取 `structuredContent.result.status`、`result.payload` 与顶层 `result.query_diagnostics`。

先把用户说的“年底签约”还原为纳税义务发生日。若签约、交付和收款跨期，列出三项日期，回读触发条款后再选择比较日期。

| 调用 | 对同一事项做的两次检查 |
| --- | --- |
| `search_evidence` | 同一主题与地区分别传 `as_of` 为 `2025-12-31`、`2026-01-01`，检索旧规、新法及过渡条款。 |
| `get_source`、`get_clause` | 用 `identifier` 确认颁布机关和题名，再以 `source_id`、`locator` 回读施行条款、废止对象及特定主体过渡条款。 |
| `check_validity` | 对两日所用的每份来源分别传 `source_id`、`as_of`，只关心某一条、或状态为 `AMENDED_OR_PARTIALLY_EFFECTIVE` 时加传 `clause`；从响应的 `clause_validity` 核查条款级变更并记录 `as_of_verdict`。 |
| `trace_relations` | `direction` 取 `in`、`out` 或 `both`，只据 `bearing=true` 边回读后件；遇 403 按统一协议改读 `related_changes`。 |
| `compare_source_versions` | `left_ref` 与 `right_ref` 均取 8–160 位 ASCII 标识（`canonical_document_id` 或 `version_id`，格式 `^[A-Za-z0-9][A-Za-z0-9._:-]*$`）；中文文号或 7 位样例 `5237365` 先用 `get_source` 解析。 |

例如核验增值税法切换前一天，使用下列请求（切换日须另行请求，并保存两次不同裁决）：

```json
{"source_id":"5237365","as_of":"2025-12-31"}
```

`NOT_YET_EFFECTIVE` 时从施行条款取得起始日；历史上有效的条款可解释历史交易，用于后续日期须另取新见证。分别对每行连续 `quote`、条号与当日 `as_of` 调用 `validate_citations`。

[返回时效流程](../SKILL.md) · [统一协议与诊断契约](protocol-core.md)
