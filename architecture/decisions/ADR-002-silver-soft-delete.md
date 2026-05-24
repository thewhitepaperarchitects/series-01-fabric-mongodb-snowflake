# ADR-002 — Soft delete pattern in Silver layer

## Status
Accepted

## Date
2026-05-24

## Context
MongoDB hard deletes must be reflected in Silver without
physically removing records. Physical deletion creates:

1. Propagation lag — inconsistency window between Silver
   deletion and downstream consumers updating
2. Lost audit history — compliance and debugging risk
3. dbt incremental model complexity

## Options considered

**Option 1 — Physical delete from Silver**
- Pro: Silver always matches MongoDB exactly
- Con: Propagation lag creates inconsistency window
- Con: No audit trail

**Option 2 — Soft delete with is_deleted flag**
- Pro: No propagation window
- Pro: Full history preserved
- Pro: dbt models have clean interface
- Con: Silver table grows over time
- Con: Every downstream model must filter is_deleted = false

**Option 3 — Separate archive + physical delete**
- Pro: Silver stays lean
- Con: More complex pipeline — two write targets per delete

## Decision
Option 2 — Soft delete with is_deleted flag, combined with
a separate append-only archive for full document-level history.

Delta time travel was considered as alternative to archive.
Rejected because Delta time travel answers table-level questions.
The archive answers document-level questions. Both coexist.

## Consequences
- No propagation window for downstream consumers
- Silver accumulates deleted records over time
- Every dbt model must include WHERE is_deleted = false
- New engineers must be onboarded to this pattern

## What would make us revisit this decision
- If a compliance requirement mandates physical deletion
- If deleted record volume creates storage problems at scale
