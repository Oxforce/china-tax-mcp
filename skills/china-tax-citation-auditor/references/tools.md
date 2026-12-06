# 一项引用如何对应一项裁决

先读[统一协议与诊断契约](protocol-core.md)，优先读取 `structuredContent.result.status`、`result.payload` 与顶层 `result.query_diagnostics`。

先给原稿每一处引用编号，将题名、文号、条号、原稿引句、适用日与原位置放在一行。即使两处引用同一条，若交易日或截取的原句不同，也要分别核验。

用 `get_source(identifier)` 取确切来源，再用 `get_clause(source_id, locator)` 校对 `ordinal`、`clause_text` 和原文范围。摘下用户实际引用的连续片段（含可能有误字词），勿先改正再验：

```json
{"citations":[{"source_id":"<已定位的来源>","clause":"<原稿条号>","quote":"<原稿引号内的原句>","as_of":"2026-06-30"}]}
```

## 批量核验与四档判定

- 每题累计 1–8 个对象，每项有 `source_id`、`doc_no`、`title` 之一；`quote` 为 1–2000 字连续引文，`as_of` 写在对应项内。
- 按返回顺序逐项核 `accepted`、`quote_verified`、`char_span` 与 `as_of_verdict`；另调 `check_validity(source_id, as_of)` 读 `clause_validity` 核查条款变更。
- 逐字相同但省略关键例外登记“原文偏差”；当日已废止、已到期或尚未施行登记“效力失效”并注明日期原因；原句、坐标与适用日均获证登记“通过”；库内按文号、题名、机关复查仍无对应登记“查无此文”。
- 仅有未见废止记录的证据时，带日期引文原句匹配但当日效力未知时，标注“原句已核、二级效力待结合最新发文核对”，不得据此判为“效力失效”或“原文错误”。

[返回引文审校](../SKILL.md) · [统一协议与诊断契约](protocol-core.md)
