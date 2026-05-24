# Project context — The Whitepaper Architects

## Channel identity
- YouTube: @TheWhitepaperArchitects
- GitHub: github.com/thewhitepaperarchitects
- Gmail: thewhitepaperarchitects@gmail.com
- Positioning: Senior engineering judgment documented publicly.
  Not tutorials. Architecture decisions with real implementations.
- Target audience: Senior engineers, architects,
  staff/principal level interview candidates

## Host
- Mathan Ramalingam — 17 years experience
- Current: Senior Data Engineer / Data Platform Architect
  at TradeSolution AS, Oslo Norway
- Stack: Microsoft Fabric, Azure, Databricks, dbt,
  Snowflake, Kafka, PySpark, Python
- LinkedIn: linkedin.com/in/mathanramalingam17

## Series 01 — MongoDB to Fabric to Snowflake
- GitHub: github.com/thewhitepaperarchitects/series-01-fabric-mongodb-snowflake

## Architecture decisions made
1. Dual track ingestion by criticality — ADR-001
2. Soft delete in Silver — ADR-002
3. External Tables vs dbt hybrid for Snowflake — ADR-003
4. Schema evolution as sprint decision — not automatic
5. Merge with date+source partition + liquid clustering on primary key
6. Surgical OPTIMIZE on recent partitions only
7. Two-track Silver: current state + append-only archive

## Hard problems from production
1. CDC event ordering — Spark parallelism breaks oplog order
2. Sub-array deletions arrive as collection-level updates
3. Nested JSON with order-dependent simultaneous records
4. Small files bottleneck from sub-second event arrival
5. Open Mirroring silent failures — no logs
6. Hard delete sync in non-critical path
7. Silver history vs current state

## Episode structure
1. The challenge — what problem are we solving (2 min)
2. The architecture — why this approach (3 min)
3. Build it live — screen recording (4 min)
4. What I would do differently / AI tool used (1 min)

## Rules for this channel
- Always start from the problem not the tool
- AI tools are first class — use them, name them, explain them
- Every decision documented in an ADR
- GitHub repo is the second deliverable of every video
- LinkedIn post after every video with architecture diagram
- Challenge everything — do not just agree
