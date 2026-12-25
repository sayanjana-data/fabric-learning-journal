# Day 1: What is Microsoft Fabric?

## One sentence
Fabric is one product that bundles everything a data team needs (ingest, transform, store, analyze, report) on top of one shared storage layer called OneLake, paid for through one pool of compute called a capacity.

## Analogy
Before Fabric: you buy a fridge, oven and dishwasher from different brands. Each has its own plug, its own bill, its own manual (Data Factory, Synapse, Data Lake, Power BI).
With Fabric: a fitted kitchen. One power supply (capacity), one pantry (OneLake), and every appliance (workload) takes from the same pantry.

## The 4 ideas to remember
1. OneLake: the single storage for the whole organization. Think "OneDrive for data". Data is stored as Delta/Parquet files, so every engine (Spark, SQL, Power BI) reads the same copy. No copying data between tools.
2. Workloads (experiences): the tools inside Fabric.
   - Data Engineering: Lakehouse, Spark notebooks
   - Data Factory: pipelines, dataflows
   - Data Warehouse: T-SQL warehouse
   - Real-Time Intelligence: streaming data
   - Data Science: ML
   - Power BI: reports
3. Capacity: the pool of compute you buy (F2, F4 ... F2048 sizes). All workloads share it. Measured in Capacity Units (CU).
4. Workspace: a folder-like container where items (lakehouses, notebooks, pipelines) live, and where you assign permissions.

Hierarchy: Tenant > Capacity > Workspace > Items (lakehouse, notebook, pipeline...)

## If you know Synapse
- Synapse dedicated SQL pool ~ Fabric Warehouse
- Synapse Spark pool ~ Fabric Spark (Lakehouse + notebooks)
- Synapse/ADF pipelines ~ Fabric Data Factory pipelines
- ADLS Gen2 storage ~ OneLake

## Check yourself
1. In your own words, why is "one copy of data in OneLake" a big deal?
2. What is the difference between a capacity and a workspace?
3. If a report author and a Spark engineer both need the same sales table, how many copies of the data exist in Fabric?

## Optional hands-on (10 min)
Open app.fabric.microsoft.com, find your workspace, and list which item types you see (lakehouse, warehouse, pipeline...). Note which capacity the workspace is assigned to.

## Tomorrow
Day 2: OneLake and Delta/Parquet, how the data is physically stored.
