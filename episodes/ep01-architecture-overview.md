# EP01 — Architecture overview

## The problem we are solving

An operational MongoDB database serves a logistics platform.
Business teams need analytical visibility — but querying
MongoDB directly impacts production performance and the
data is not shaped for analytical consumption.

## What this episode covers

- Why MongoDB as an operational source creates specific challenges
- The full system architecture and why each component was chosen
- The two decisions that shaped everything: dual-track ingestion
  and the Silver layer design
- What this architecture costs on free tier
- The hard problems covered in later episodes

## Architecture decisions covered

- ADR-001 — Dual track ingestion
- ADR-002 — Soft delete in Silver
- ADR-003 — External Tables vs dbt materialisation

## Key questions for technical interviewers

1. Why separate operational and analytical workloads
2. How to choose between real-time CDC and batch ingestion
3. What a medallion architecture is and why boundaries matter
4. How to deliver the same data to multiple consumers
   without duplicating it

## Note

We do not write code in EP01.
EP01 is the whitepaper. The architecture. The decisions.
Senior engineers design before they build.
EP02 onwards makes sense because EP01 explains why.
