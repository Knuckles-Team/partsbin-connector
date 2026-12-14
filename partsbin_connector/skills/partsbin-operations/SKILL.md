---
name: partsbin-operations
skill_type: skill
domain: connector
description: Operate Partsbin through its MCP tools. Use when reading or changing Partsbin records.
---

# Partsbin operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Digikey
- `digikey_product_search`: write. Product Information V4 search by keyword, manufacturer or category. UNVERIFIED request body: the route answers with a typed 400 (route exists) but the vendor do.

## Mouser
- `mouser_keyword_search`: write. Mouser Search API keyword search. UNVERIFIED request body: the route answers with a typed 200 field-validation error (route exists) but the vendor docs page was.
