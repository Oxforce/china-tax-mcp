# 个税与薪酬激励检索及核引示例

先读[统一协议与诊断契约](protocol-core.md)，优先读取 `structuredContent.result.status`、`result.payload` 与顶层 `result.query_diagnostics`。

## 典型请求模板

查询全年一次性奖金单独计税延续政策与适用期限：

```json
{"query":"全年一次性奖金 单独计税 个人所得税 延续","tax_type":"个人所得税","as_of":"2026-12-31","top_k":5}
```

查询专项附加扣除标准与扣除条件：

```json
{"query":"个人所得税 专项附加扣除 婴幼儿照护 子女教育 赡养老人 标准","tax_type":"个人所得税","as_of":"2026-06-30","top_k":6}
```

查询解除劳动关系一次性补偿金免税标准：

```json
{"query":"解除劳动关系 一次性补偿收入 上年职工平均工资 3倍 免征个人所得税","tax_type":"个人所得税","as_of":"2026-06-30","top_k":5}
```

## 实务核查要点

1. 取得命中 `canonical_document_id` 后，调用 `get_clause` 回读“一个纳税年度内只允许采用一次”“合并计算”“3 倍数额以内”等原文限定语，再以 `check_validity(source_id, as_of)` 确认所属年度效力。
2. 涉及地方社平工资 3 倍基数或住房租金分档城市且出现 `national_baseline_fallback=true` 时，明示当前为全国上位法基线，提示另行核对当地统计部门公告。
3. 将连续逐字 `quote`、实际条号与所属年度 `as_of` 送入 `validate_citations` 核验后填入五列依据表。

[返回个税与薪酬流程](../SKILL.md) · [统一协议与诊断契约](protocol-core.md)
