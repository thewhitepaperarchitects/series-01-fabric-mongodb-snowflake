# ADR-001 — Dual track ingestion by data criticality

## Status
Accepted

## Date
2026-05-24

## Context
We need to ingest MongoDB collections into Microsoft Fabric
Lakehouse continuously. Collections have different latency
requirements:

- Order and fulfilment collections: must reflect changes
  within 30 seconds — customer-facing reconciliation
  depends on near-real-time accuracy
- Reference and configuration collections: 5-minute lag
  is acceptable — these change infrequently

A single ingestion approach cannot serve both without
over-engineering the non-critical path or under-serving
the critical path.

## Options considered

**Option 1 — Single Eventstream for all collections**
- Pro: One pipeline, one failure mode, one monitoring surface
- Con: Over-engineered for non-critical collections
- Con: Cost scales with all collections at high frequency

**Option 2 — Dual track by criticality**
- Critical: Fabric Eventstream (near-zero latency CDC)
- Non-critical: Docker change-monitor + Open Mirroring
- Pro: Right tool for right latency requirement
- Pro: Cost proportional to business value
- Con: Two pipelines with different failure modes
- Con: Deletion handling differs between tracks

**Option 3 — Batch ingestion for everything**
- Pro: Simplest approach
- Con: Cannot meet 30-second SLA for critical collections

## Decision
Option 2 — Dual track by criticality.

## Consequences
- Critical collections meet 30-second latency SLA
- Deletion handling in non-critical track requires
  periodic reconciliation loop
- Two monitoring surfaces to maintain
- Schema changes require coordinated updates in both tracks

## What would make us revisit this decision
- If Fabric Open Mirroring adds native hard delete support
- If non-critical collection count grows to the point where
  two monitoring surfaces cost more than the saving justifies
