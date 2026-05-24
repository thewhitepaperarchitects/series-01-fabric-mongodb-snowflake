# Reading list — The Whitepaper Architects Series 01

These books shaped the architecture decisions in this series.
Not summaries — the specific concepts relevant to what we built
and why they matter for senior engineering interviews.

---

## Designing Data-Intensive Applications
**Martin Kleppmann — O'Reilly**

Why relevant: Kleppmann gives precise vocabulary for problems
most engineers solve intuitively but cannot explain clearly.
If you built a CDC pipeline and struggled to explain why event
ordering matters — this book gives you the language.

### Concepts directly relevant to this series

**Replication lag and read-your-writes consistency**
When MongoDB fires a change event and Fabric processes it,
there is a window where the analytical system does not yet
reflect the operational state. Kleppmann calls this replication
lag. Understanding it precisely explains why our soft delete
pattern exists — physical deletion during that lag window
creates inconsistency downstream consumers cannot recover from.
Relevant episodes: EP02, EP06

**Log-based change data capture**
MongoDB's oplog is a log of every operation in order.
Fabric Eventstream reads that log. The ordering guarantee
exists at the log level — not at the processing level.
Spark's parallelism breaks that ordering when events
are processed across partitions simultaneously.
This is exactly the production failure in EP02.
Relevant episode: EP02

**Event time vs processing time**
Two events arrive at the same processing time but represent
different event times in MongoDB. Which one is correct?
Kleppmann's treatment of event time, processing time,
and watermarks gives the precise framework for the
nested JSON ordering problem hit in production.
Relevant episode: EP04

**Problems with distributed transactions**
Why we do not use two-phase commit across MongoDB and Fabric.
Why eventual consistency with reconciliation is the right
model for an analytical platform reading from an operational store.
This underpins every ingestion decision in this series.
Relevant episode: EP01

---

## Staff Engineer: Leadership Beyond the Management Track
**Will Larson — Staff Eng Publications**

Why relevant: Technical skills get you to senior engineer.
Judgment, communication, and documentation get you to
staff and principal. This book explains the difference
in concrete, practical terms.

### Concepts directly relevant to this channel

**Writing to be read by future engineers**
Larson argues that staff engineers write for the engineer
who joins the team in 18 months — not for themselves today.
Every ADR in this repo is written with that person in mind.
Not what did we build — but why did we make this choice
and what would make us revisit it.

**Finite scope vs infinite investment**
A staff engineer knows when a decision is good enough
and moves on. They do not rebuild the Silver layer
because a better pattern exists — they document the
current pattern, note its limitations, and ship.
The two-track Silver design in ADR-002 is a good enough
decision with documented consequences. That is intentional.

**Technical strategy and the engineering brief**
The ADR format in this repo mirrors Larson's engineering brief.
Context → Decision → Consequences is the same structure.
The architecture overview in EP01 is written so a technical
director can understand every decision without needing
to understand Spark internals.

---

## Recommended reading order

1. Kleppmann chapters 5 (replication) and 11 (stream processing)
   before watching EP02 and EP04
2. Larson chapters 1-3 before watching EP01
3. Kleppmann chapter 3 (storage and retrieval)
   before watching EP05 (small files performance)

---

## Other references

**Fundamentals of Data Engineering — Joe Reis and Matt Housley**
Foundational vocabulary for the data engineering lifecycle.
Used to frame the EP01 architecture overview.

**dbt best practices guide — docs.getdbt.com/guides/best-practices**
Incremental models, testing strategies, dbt project structure.
Used directly in EP08.

**Microsoft Fabric documentation — Delta Lake in Fabric**
learn.microsoft.com/fabric
The gaps in the Open Mirroring documentation are exactly
what EP07 covers.
