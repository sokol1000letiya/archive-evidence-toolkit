# Duplicate-safe audit prompt

Compare the supplied letters, ledger rows and summaries. Assign one
`operation_id` to records that describe the same historical operation, but keep
all source records. Report: exact matching values, conflicting values, likely
duplicate copies, and records that must remain separate. Never add a value to a
total until the aggregation layer is explicitly chosen.
