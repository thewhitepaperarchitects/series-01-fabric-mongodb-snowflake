# ADR-003 — External Tables vs dbt materialisation for Snowflake

## Status
Accepted

## Date
2026-05-24

## Context
Silver Delta tables on OneLake must be delivered to a
customer-facing Snowflake Data Warehouse.

## Options considered

**Option 1 — Snowflake External Tables over OneLake Parquet**
- Pro: Zero data movement, always current
- Con: Slower read performance than native Snowflake tables

**Option 2 — dbt materialisation into Snowflake**
- Pro: Full Snowflake performance
- Con: Data duplication and additional compute cost

**Option 3 — Hybrid**
- External Tables for flat Silver data
- dbt materialisation for complex Gold dimensional models
- Pro: Cost optimised per use case

## Decision
Option 3 — Hybrid approach.

Boundary rule: if a model requires joins across more than
two Silver collections or contains window functions,
it is materialised. Everything else uses External Tables.

## Consequences
- Data duplication only at Gold layer — justified by complexity
- Silver External Tables always reflect current state
- Customers must understand External Table vs Gold performance

## What would make us revisit this decision
- If Snowflake External Table performance improves with Iceberg
- If data duplication cost at Gold layer becomes significant
