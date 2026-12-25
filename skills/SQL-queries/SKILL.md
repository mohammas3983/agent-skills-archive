---
name: "SQL queries"
description: "Write, review or optimise SQL queries correctly and safely, with parameters, clear joins and a check of the results."
---

# SQL queries

1. **Understand the schema first**: tables, keys, relationships and the database engine.
2. **Write the query step by step**: start from the main table, add joins one at a time, then filters, grouping and ordering.
3. **Always use parameters** for user-supplied values, never string concatenation.
4. **Be explicit**: named columns instead of `SELECT *`, explicit join types, table aliases.
5. **Check correctness**: row counts before and after each join (watch for duplication), NULL handling, time zones.
6. **For slow queries**, read the query plan and look for missing indexes or scans on large tables.
7. For changes (`UPDATE`, `DELETE`), run the matching `SELECT` first and use a transaction.
