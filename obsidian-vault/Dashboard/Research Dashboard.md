# Archive Evidence Dashboard

This dashboard is intentionally read-only. It summarizes approved operations;
the source notes and review notes remain the authoritative evidence.

## Operations awaiting review

```dataview
TABLE file.link AS "Note", operation_id AS "Operation", date_event AS "Date", item AS "Item", uncertainty AS "Uncertainty"
FROM "Evidence/Operations"
WHERE review_status != "approved"
SORT date_event ASC
```

## Approved operations by year

```dataview
TABLE year AS "Year", operation_type AS "Type", item AS "Item", quantity AS "Quantity", money_rub AS "Rubles", source_page AS "PDF page"
FROM "Evidence/Operations"
WHERE review_status = "approved"
SORT year ASC, date_event ASC
```

## Source notes with page locators

```dataview
TABLE file.link AS "Source", source_pdf AS "PDF", source_page AS "Page", operation_id AS "Operation", review_status AS "Status"
FROM "Sources"
WHERE source_pdf
SORT source_pdf ASC, source_page ASC
```
