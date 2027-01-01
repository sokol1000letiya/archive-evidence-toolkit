---
record_type: year_summary
year: YYYY
review_status: draft
aggregation_rule: approved operation notes only
---

# {{title}}

## Annual totals

```dataview
TABLE item AS "Item", sum(quantity) AS "Quantity", sum(money_rub) AS "Rubles"
FROM "Evidence/Operations"
WHERE year = this.year AND review_status = "approved"
GROUP BY item
```

## Operations and source letters

```dataview
TABLE date_event AS "Date", operation_type AS "Type", item AS "Item", quantity AS "Qty", money_rub AS "Rubles", source_page AS "PDF page"
FROM "Evidence/Operations"
WHERE year = this.year
SORT date_event ASC
```

## Unresolved checks

- [ ] All source copies linked by `operation_id`
- [ ] No source and summary rows counted twice
- [ ] Every amount has a page locator
