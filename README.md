# Series 01 — MongoDB → Microsoft Fabric → Snowflake

> Part of The Whitepaper Architects series.
> Real architecture decisions. Real production problems.
> From whitepaper to production.
>
> 📺 YouTube: [@TheWhitepaperArchitects](https://youtube.com/@TheWhitepaperArchitects)
> 💼 LinkedIn: [Mathan Ramalingam](https://linkedin.com/in/mathanramalingam17)

---

## What problem does this solve

Most organisations running MongoDB as an operational store
eventually need to answer analytical questions their
application database was never designed for.

This series documents how to build a production-grade
analytical data platform that:

- Ingests MongoDB change events in real time without
  impacting the operational system
- Structures raw data through a governed medallion
  architecture on Microsoft Fabric
- Delivers trusted, customer-facing analytical data
  through Snowflake
- Serves internal teams through Power BI Direct Lake dashboards
- Detects anomalies and serves AI agents without
  additional engineering overhead

Every decision in this repo was made in a real production
system. Every hard problem was a real production failure.

---

## Architecture overview

```
MongoDB (operational)
    │
    ├── Critical collections
    │   └── Fabric Eventstream (CDC, near-zero latency)
    │
    └── Non-critical collections
        └── Docker change-monitor → Azure Container Apps
            └── Fabric Open Mirroring
                │
                ▼
        ┌───────────────────────────────┐
        │     Microsoft Fabric          │
        │                               │
        │  Bronze (raw events)          │
        │      ↓                        │
        │  Silver (governed, typed)     │──→ Archive (append-only)
        │      ↓                        │
        │  Gold (dbt dimensional)       │
        └───────────────────────────────┘
                │               │
                ▼               ▼
          Snowflake DWH    Power BI
          (customer-facing) (internal)
                │
                ▼
          Dashboards + AI Agents
```

---

## Key architecture decisions

| Decision | Choice | ADR |
|----------|--------|-----|
| Ingestion track by criticality | Dual track | [ADR-001](architecture/decisions/ADR-001-dual-track-ingestion.md) |
| Handling MongoDB deletes in Silver | Soft delete flag | [ADR-002](architecture/decisions/ADR-002-silver-soft-delete.md) |
| Snowflake delivery method | External Tables + dbt hybrid | [ADR-003](architecture/decisions/ADR-003-external-tables-vs-dbt.md) |

---

## Hard problems covered in this series

These are not theoretical edge cases.
Every one of these caused a real production failure.

1. CDC event ordering — Spark parallelism breaks MongoDB oplog order
2. Sub-array deletions arriving as collection-level updates
3. Nested JSON with order-dependent simultaneous records
4. Small files bottleneck from sub-second event arrival
5. Open Mirroring silent failures with no error logs
6. Hard delete synchronisation in non-critical path
7. Silver layer history vs current state trade-off

---

## Episode index

| Episode | Problem | Status |
|---------|---------|--------|
| [EP01](episodes/ep01-architecture-overview.md) | Full system architecture walkthrough | 🔨 In progress |
| [EP02](episodes/ep02-cdc-event-ordering.md) | CDC event ordering in Spark | 🔜 Coming |
| [EP03](episodes/ep03-subarray-deletions.md) | Sub-array deletions from MongoDB | 🔜 Coming |
| [EP04](episodes/ep04-nested-json-ordering.md) | Nested JSON order-dependent records | 🔜 Coming |
| [EP05](episodes/ep05-small-files-performance.md) | Small files and streaming performance | 🔜 Coming |
| [EP06](episodes/ep06-silver-layer-design.md) | Two-track Silver layer design | 🔜 Coming |
| [EP07](episodes/ep07-open-mirroring.md) | Open Mirroring in production | 🔜 Coming |
| [EP08](episodes/ep08-dbt-snowflake-delivery.md) | dbt Gold to Snowflake | 🔜 Coming |
| [EP09](episodes/ep09-dashboard-optimisation.md) | Dashboard optimisation | 🔜 Coming |

---

## Repository structure

```
series-01-fabric-mongodb-snowflake/
│
├── architecture/
│   └── decisions/          ← ADRs — why each decision was made
│
├── data-generator/         ← Realistic MongoDB data generator
│
├── ingestion/
│   ├── eventstream/        ← Fabric Eventstream config
│   └── change-monitor/     ← Docker CDC monitor for non-critical
│
├── fabric/
│   ├── bronze/             ← Raw ingestion notebooks
│   ├── silver/             ← PySpark transformation notebooks
│   └── gold/               ← Gold layer preparation
│
├── dbt/                    ← dbt project — Silver to Gold models
│
├── snowflake/              ← External table definitions
│
└── episodes/               ← Episode notes and script outlines
```

---

## Prerequisites and cost

| Component | Free tier | Paid estimate |
|-----------|-----------|---------------|
| Microsoft Fabric | 60-day trial | ~$200/month F2 SKU |
| Snowflake | 30-day $400 credit | ~$50/month small warehouse |
| MongoDB Atlas | Free M0 cluster forever | $0 for this series |
| Azure Container Apps | ~180,000 free requests/month | ~$5/month |

This entire series can be built on free trials with zero spend.

---

## Reading list

See [READING_LIST.md](READING_LIST.md) for books and
concepts that shaped these architecture decisions.
