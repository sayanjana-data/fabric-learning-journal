# Learning Roadmap: Fabric x dbt x Spark x Python x Git/GitHub x Copilot x Work IQ x Fabric IQ

Pace: 1 concept per day, 5 days a week (Mon-Fri). Weekends are optional review or catch-up.
Length: about 16 weeks (roughly 4 months). Each lesson is 20-30 minutes: explain, example, 3 check questions, optional hands-on.
Progress log: see the tracker at the bottom.

## Phase 1: Fabric foundations (Weeks 1-2)
- Day 1: What Fabric is (one platform, OneLake, capacity, workspace)
- Day 2: OneLake and Delta/Parquet (how data is actually stored)
- Day 3: Lakehouse vs Warehouse (when to use which)
- Day 4: SQL analytics endpoint, shortcuts, mirroring
- Day 5: Medallion architecture (bronze / silver / gold) in Fabric
- Days 6-10: Capacity and cost, security basics, notebooks, Data Factory pipelines overview, Synapse-to-Fabric mapping

## Phase 2: Python for data engineers + Git/GitHub (Weeks 3-4)
- Python essentials for data work (functions, files, JSON, error handling, virtual environments)
- pandas vs PySpark (when each is right)
- Git: commit, branch, merge, pull request, resolving conflicts
- GitHub flow, code review, GitHub Actions basics
- Fabric Git integration and deployment pipelines (dev / test / prod)

## Phase 3: Spark (Weeks 5-7)
- How Spark works: driver, executors, partitions
- DataFrames, transformations vs actions, lazy evaluation
- Joins, shuffles, skew
- Delta Lake: MERGE, time travel, OPTIMIZE, VACUUM, V-Order
- Spark in Fabric: pools, Environments, notebook best practices
- Performance tuning; Structured Streaming overview

## Phase 4: dbt (Weeks 8-10)
- What dbt is (the T in ELT) and how it fits Fabric
- Models, ref(), sources
- Materializations: view, table, incremental
- Tests, documentation, lineage
- Jinja and macros, snapshots
- dbt-fabric adapter, dbt Core vs dbt Cloud
- dbt in CI/CD with GitHub Actions

## Phase 5: Orchestration, serving, governance (Weeks 11-12)
- Data Factory pipelines and dataflows
- Semantic models, Direct Lake, Power BI
- Security: workspace roles, RLS/OLS, Purview, lineage
- Real-Time Intelligence overview

## Phase 6: Copilot (Week 13-14)
- GitHub Copilot: chat, agent mode, custom instructions, good prompts for data engineering
- Copilot in Fabric (notebooks, SQL, pipelines, Power BI)
- Reviewing AI-written code safely

## Phase 7: Work IQ, Fabric IQ and capstone (Weeks 15-16)
- Work IQ: what it is and how it feeds Microsoft 365 Copilot and agents
- Fabric IQ: ontology, data agents, how business meaning sits on top of data
- Capstone: mini medallion pipeline (Spark + dbt + Git + CI) with a Copilot-assisted workflow


## Tracker
- [ ] Day 1: What Fabric is
