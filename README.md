# Awesome-OLAP-Paper [![666](https://awesome.re/badge.svg)](https://awesome.re)

[![Awesome OLAP Paper](https://img.shields.io/static/v1?label=&message=Awesome+OLAP+Paper&color=black&logo=awesomelists)](https://github.com/Wind-Gone/awesome-olap-paper)
![](https://img.shields.io/github/last-commit/Wind-Gone/awesome-olap-paper?color=green)
![visitor badge](https://visitor-badge.laobi.icu/badge?page_id=Wind-Gone.awesome-olap-paper)
[![GitHub Repo stars](https://img.shields.io/github/stars/Wind-Gone/awesome-olap-paper?style=social)](https://github.com/Wind-Gone/awesome-olap-paper)
[![GitHub Repo forks](https://img.shields.io/github/forks/Wind-Gone/awesome-olap-paper?style=social)](https://github.com/Wind-Gone/awesome-olap-paper)

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=120&section=header&text=Awesome%20OLAP%20Paper&fontSize=40" alt="Awesome OLAP Paper banner">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&duration=3000&pause=1000&color=36BCF7&center=true&vCenter=true&width=680&lines=Awesome+OLAP+Paper;643+papers+indexed" alt="Typing summary">
</div>

![papers](https://img.shields.io/badge/papers-643-blue?style=for-the-badge) ![categories](https://img.shields.io/badge/categories-7-purple?style=for-the-badge) ![VLDB 27](https://img.shields.io/badge/VLDB%2027-63-orange?style=for-the-badge) ![SIGMOD 27](https://img.shields.io/badge/SIGMOD%2027-110-red?style=for-the-badge) ![ICDE](https://img.shields.io/badge/ICDE-20-blueviolet?style=for-the-badge) [![license](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

[Changelog](CHANGELOG.md) · Web version: [Paper Explorer](https://wind-gone.top//papers/?repo=olap)

<details>
<summary><b>Quick Links</b></summary>

| Section | Papers |
| --- | ---: |
| [Architecture Design](#architecture-design) | 190 |
| [Query](#query) | 163 |
| [Storage](#storage) | 59 |
| [Database Kernel](#database-kernel) | 51 |
| [Testing](#testing) | 114 |
| [Benchmarking](#benchmarking) | 34 |
| [Data Management](#data-management) | 32 |

</details>

<details>
<summary><b>Legend</b></summary>

| 写法 | 含义 |
| --- | --- |
| `[VLDB 27]` / `[SIGMOD 27]` / `[ICDE 26]` | 会议与年份 |
| `[]()` | 官方页面暂未提供 PDF |
| GitHub badge | 开源实现 |
| TOC 中的 `(N)` | 该分类下论文数（含子分类） |

</details>

---

## Introduction

**A curated paper list for modern data systems.** It started with Online Analytical Processing and now covers query processing, storage and indexes, transactions and concurrency control, database architecture, DBMS testing, benchmarking, and AI4DB / agentic / vector / graph data systems.

## Contributing

The repository is under construction.  Welcome new PR, please conform to the committed rules:

```bash
paperName(with pdf link) (alias) [MeetingName Year] Github link if it has open-sourced code (optional)
```
## Acknowledge
Thanks to all authors of the paper/repository I cite :D

## Table of Content

- [Introduction](#introduction)
- [Contributing](#contributing)
- [Acknowledge](#acknowledge)
- [Architecture Design](#architecture-design)
  - [Cloud Database](#cloud-database)
    - [Survey](#survey)
  - [HTAP Database](#htap-database)
    - [Systems](#systems)
    - [Survey](#survey-1)
    - [Kernel Optimization](#kernel-optimization)
  - [Agentic Database](#agentic-database)
    - [Memory](#memory)
  - [Distributed Database](#distributed-database)
  - [Transaction Database](#transaction-database)
  - [Vector Database](#vector-database)
    - [Systems](#systems-1)
    - [Survey](#survey-2)
    - [Algorithms](#algorithms)
  - [Graph Database](#graph-database)
  - [Time-Series Database](#time-series-database)
  - [Multi-Modal Database](#multi-modal-database)
    - [Survey](#survey-3)
- [Query](#query)
  - [Query Schedule](#query-schedule)
  - [Query Optimization](#query-optimization)
    - [Robust Query Optimization](#robust-query-optimization)
    - [Query Rewrite](#query-rewrite)
    - [Cardinality Estimation](#cardinality-estimation)
      - [Histogram](#histogram)
      - [Sampling](#sampling)
      - [Learn Data Distribution Function](#learn-data-distribution-function)
      - [Others](#others)
      - [Survey](#survey-4)
      - [Special Case](#special-case)
    - [Join Order](#join-order)
    - [Join Algorithms](#join-algorithms)
    - [Subquery and View](#subquery-and-view)
    - [Cost Model](#cost-model)
    - [Survey](#survey-5)
  - [Query Execution](#query-execution)
- [Storage](#storage)
  - [LSM-Tree](#lsm-tree)
  - [Index](#index)
  - [Proxy, Transfer, and Loading](#proxy-transfer-and-loading)
- [Database Kernel](#database-kernel)
  - [Transactions](#transactions)
    - [Concurrency Control](#concurrency-control)
    - [MVCC](#mvcc)
    - [Survey](#survey-6)
  - [Optimization](#optimization)
  - [Survey](#survey-7)
- [Testing](#testing)
  - [Functional Bug](#functional-bug)
    - [Logical Bug](#logical-bug)
    - [Crash Bug](#crash-bug)
  - [Performance Bug](#performance-bug)
  - [Survey](#survey-8)
  - [Testing Tools](#testing-tools)
  - [Root Cause Analysis](#root-cause-analysis)
  - [Result Replay](#result-replay)
  - [Concurrency & Isolation Testing](#concurrency-isolation-testing)
  - [SQL Correctness Testing](#sql-correctness-testing)
  - [Non-Relational DBMS Testing](#non-relational-dbms-testing)
  - [Bug Reproduction](#bug-reproduction)
  - [Non-DBMS System Testing](#non-dbms-system-testing)
- [Benchmarking](#benchmarking)
  - [Survey](#survey-9)
  - [AI](#ai)
  - [OLTP](#oltp)
  - [OLAP](#olap)
  - [HTAP](#htap)
  - [Cloud](#cloud)
  - [Others](#others-1)
- [Data Management](#data-management)
  - [Query-Aware Database Generation](#query-aware-database-generation)
    - [Privacy](#privacy)
    - [Survey](#survey-10)
  - [Data Preparation and Integration](#data-preparation-and-integration)
  - [Data Mining and Applications](#data-mining-and-applications)
- [Related Paper Lists](#related-paper-lists)
  - [AI4DB](#ai4db)
  - [Industry](#industry)
- [Star History](#star-history)

## Architecture Design

### Cloud Database
#### Survey
1. [OLTP in the cloud: architectures, tradeoffs, and cost](https://www.cs.cit.tum.de/fileadmin/w00cfj/dis/papers/CloudOLTP.pdf) [VLDBJ 25]

### HTAP Database
#### Systems
1. [Perseus: Achieving Strong Consistency and High Data Freshness for Scalable Geo-distributed HTAP](https://dl.acm.org/doi/pdf/10.1145/3749178) [SIGMOD 25]
2. [veDB-HTAP：a Highly Integrated， Efficient and Adaptive HTAP System](https://www.vldb.org/pvldb/vol18/p4896-chen.pdf) [VLDB 25]
3. [Hermes: Off-the-Shelf Real-Time Transactional Analytics](https://www.vldb.org/pvldb/vol18/p2334-milkai.pdf) [VLDB 25]
4. [OceanBase Paetica: A Hybrid Shared-Nothing/Shared-Everything Database for Supporting Single Machine and Distributed Cluster](https://dl.acm.org/doi/pdf/10.14778/3611540.3611560) [VLDB 23]
5. [PolarDB-IMCI: A Cloud-Native HTAP Database System at Alibaba](https://browse.arxiv.org/pdf/2305.08468.pdf) [SIGMOD 23]
6. [ByteHTAP: ByteDance’s HTAP System with High Data Freshness and Strong Data Consistency](https://www.vldb.org/pvldb/vol15/p3411-chen.pdf) [VLDB 22]
7. [Retrofitting High Availability Mechanism to Tame Hybrid Transaction/Analytical Processing](https://www.usenix.org/system/files/osdi21-shen.pdf) [ATC 21]
8. [TiDB: A raft-based htap database](https://www.vldb.org/pvldb/vol13/p3072-huang.pdf) [VLDB 20]
9. [F1 Lightning: HTAP as a Service](http://www.vldb.org/pvldb/vol13/p3313-yang.pdf) [VLDB 20]
10. [PolarFS: An Ultra-low Latency and Failure Resilient Distributed File System for Shared Storage Cloud Database](https://www.vldb.org/pvldb/vol11/p1849-cao.pdf) [VLDB 18]
11. [BatchDB: Efficient Isolated Execution of Hybrid OLTP+OLAP Workloads for Interactive Applications](https://db.in.tum.de/~giceva/papers/SIGMOD_batchdb.pdf?lang=de) [SIGMOD 17]
12. [HyPer: A Hybrid OLTP&OLAP Main Memory Database System Based on Virtual Memory Snapshots](https://cs.brown.edu/courses/cs227/archives/2012/papers/olap/hyper.pdf) [ICDE 12]

#### Survey
1. [HTAP Databases: A Survey](https://arxiv.org/pdf/2404.15670) [TKDE 24]
2. [A survey on hybrid transactional and analytical processing](https://link.springer.com/article/10.1007/s00778-024-00858-9) [VLDB Journal 24]
3. [Survey on Benchmarking Ability of HTAP Benchmarks](https://www.jos.org.cn/jos/article/abstract/7225) [Journal of Software 24]
4. [Data Sharing Model and Optimization Strategies in HTAP Database Systems](https://www.jos.org.cn/josen/article/pdf/6901) [Journal of Software 23]
5. [HTAP Databases: What is New and What is Next](https://dl.acm.org/doi/pdf/10.1145/3514221.3522565) [SIGMOD 22]

#### Kernel Optimization
1. [HeraDB: Towards Real-time Analysis of Transaction-Centric HTAP with CPU-GPU Hybrid Query Execution]() [SIGMOD 27]
2. [Counting Is All You Need for Instant Tuple Discovery: Enabling Real-Time HTAP in Standalone DBMSs](https://dl.acm.org/doi/pdf/10.1145/3769775) [SIGMOD 26]
3. [AQD: Online Adaptive Query Dispatcher for HTAP Databases]() [VLDB 26]
4. [Breaking the Isolation-Freshness Trade-off: Joint Adaptive Storage Optimization for HTAP Systems](https://www.vldb.org/pvldb/vol19/p1142-ding.pdf) [VLDB 26]
5. [A Single-Index Store for Hybrid Transactional and Analytical Processing on Modern Computational Storage Drives](https://dl.acm.org/doi/pdf/10.1145/3806230) [SIGMOD 26]
6. [Twisted Twin: A Collaborative and Competitive Memory Management Approach in HTAP Systems](https://dl.acm.org/doi/pdf/10.14778/3748191.3748197?__cf_chl_tk=wII2Ti_pN0yqsVs3WEHQTHCJmf2uQYaUryBdJ2Q5ycc-1758098227-1.0.1.1-W7iJAUumhYhdEqNghpw_a1QYSUeWJMVmqw.bjovTCaA) [VLDB 25]
7. [PUSHtap: PIM-based In-Memory HTAP with Unified Data Storage Format](https://people.iiis.tsinghua.edu.cn/~huanchen/publications/pushtap-asplos25.pdf) [ASPLOS 25]
8. [Log Replaying for Real-Time HTAP: An Adaptive Epoch-based Two-Stage Framework](https://www.computer.org/csdl/proceedings-article/icde/2024/171500c096/1YOtqw9cWJ2) [ICDE 24]
9. [Two Birds With One Stone: Designing a Hybrid Cloud Storage Engine for HTAP](https://vldb.org/pvldb/vol17/p3290-schmidt.pdf) [VLDB 24]
10. [TiQuE: Improving the Transactional Performance of Analytical Systems for True Hybrid Workloads](https://www.vldb.org/pvldb/vol16/p2274-faria.pdf) [VLDB 23]
11. [Deploying Computational Storage for HTAP DBMSs Takes More Than Just Computation Offloading](https://www.vldb.org/pvldb/vol16/p1480-jung.pdf) [VLDB 23]
12. [Hybrid transactional/analytical processing amplifies io in lsm-trees](https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9940292) [IEEE 22]
13. [Proteus: Autonomous Adaptive Storage for Mixed Workloads](https://cs.uwaterloo.ca/~mtabebe/publications/abebeProteus2022TR.pdf) [SIGMOD 22]
14. [Adaptive HTAP through elastic resource scheduling](https://arxiv.org/pdf/2004.05437) [SIGMOD 20]

### Agentic Database

1. [Chronos: Efficient Bolt-on Branching Across Data Stores for Stateful Agentic Applications](https://arxiv.org/pdf/2609.14889) [arXiv 26]
#### Memory
1. [What Should an Agent Remember? Disentangling Retention from Retrieval in Bounded-Memory Evaluation](https://arxiv.org/pdf/2610.00366) [arXiv 26]
2. [Beyond Downstream QA: Rethinking How We Evaluate Agent Memory (FEB-30)](https://arxiv.org/pdf/2610.22209) [arXiv 26]
3. [MemoryTax: The Bitter Lesson of Agent Memory](https://arxiv.org/pdf/2610.29823) [arXiv 26]
4. [AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications](https://proceedings.mlr.press/v306/zhao26bs.html) [ICML 26]
5. [Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks (MemoryArena)](https://arxiv.org/pdf/2602.16313) [ICML 26]
6. [Are We Ready For An Agent-Native Memory System?](https://arxiv.org/pdf/2606.24775) [arXiv 26]
7. [VikingMem: A Memory Base Management System for Stateful LLM-based Applications](https://www.vldb.org/pvldb/vol19/p4344-ke.pdf) [VLDB 26 Industry]
8. [Hierarchical Long-Term Semantic Memory for LinkedIn's Hiring Agent](https://arxiv.org/pdf/2604.26197) [KDD 26 ADS Track]
9. [Dynamic Memory Forest: Constructing and Tracing Conversational Trajectories for Long-Term Conversation](https://dl.acm.org/doi/pdf/10.1145/3805712.3809646) [SIGIR 26]
10. [TAPE: A Temporal Graph-Based Memory System for Personal LLM Agents](https://ieeexplore.ieee.org/ielx8/11629178/11629165/11629352.pdf?arnumber=11629352) [ICDE 26 Demo]
11. [Cloudless Tomorrow: A Memory-Centric System for Self-Improving Device-Cloud LLM Agents](https://dl.acm.org/doi/pdf/10.1145/3828523.3857092) [ATC 26]
12. [Arming Data Agents with Tribal Knowledge](https://www.vldb.org/pvldb/vol19/p5134-biswal.pdf) [VLDB 27]
13. [SuperDRI: Graph-Guided Autonomous Troubleshooting for Cloud Databases](https://www.vldb.org/pvldb/vol19/p4678-zhu.pdf) [VLDB 26 Demo]
14. [AgenticData: An Agentic Data System on Heterogeneous Data](https://www.vldb.org/2026/Workshops/VLDB-Workshops-2026/DATAI-ADS/ADS26_16.pdf) [VLDB 26 Workshop]
15. [MemGraphRAG: Memory-based Multi-Agent System for Graph Retrieval-Augmented Generation](https://arxiv.org/pdf/2606.00610) [KDD 26]
16. [Networked Agent Memory and Causality Representation: Experiences towards Interpretable Cloud-Scale Root-Causing](https://cs.nju.edu.cn/_upload/tpl/01/65/357/template357/lunwen/2026/sigcomm26-renyanyu.pdf) [SIGCOMM 26]
17. [MemLens: A Value-Aware Memory Management System with Interactive Analytics for LLM-based Agents](https://www.vldb.org/pvldb/vol19/p4606-wei.pdf) [VLDB 26 Demo]
18. [SagaLLM: Context Management, Validation, and Transaction Guarantees for Multi-Agent LLM Planning](https://www.vldb.org/pvldb/vol18/p4874-chang.pdf) [VLDB 25 Industry]
19. [Data Management for Agentic Memory: Foundations, Systems, and Challenges](https://www.vldb.org/pvldb/vol19/p4888-li.pdf) [VLDB 26 Tutorial]

### Distributed Database
1. [Kaviar: Auditable and Privacy-Preserving Cross-Chain Transfers](https://www.vldb.org/pvldb/vol20/p191-ren.pdf) [VLDB 27]
2. [Federated Computation of ROC and PR Curves](https://www.vldb.org/pvldb/vol20/p325-xu.pdf) [VLDB 27]
3. [DQSim: Does the Task Assignment Slow Down Your Distributed Database System?]() [SIGMOD 27]
4. [NOC-NOC: Towards Performance-optimal Distributed Transactions](https://dl.acm.org/doi/pdf/10.1145/3639264#page=1.52) [SIGMOD 24]
5. [Native Distributed Databases: Problems, Challenges and Opportunities](https://www.vldb.org/pvldb/vol17/p4217-xu.pdf) [VLDB 24 Tutorial]
6. [Consistency in Non-Transactional Distributed Storage Systems](https://arxiv.org/pdf/1512.00168) [arXiv 15]

### Transaction Database

1. [Interoperable ACID Transactions for Open Table Formats (LakeVilla)](https://www.vldb.org/pvldb/vol19/p3216-goetz.pdf) [VLDB 26]
2. [Low-Latency Transaction Scheduling via Userspace Interrupts: Why Wait or Yield When You Can Preempt?](https://dl.acm.org/doi/pdf/10.1145/3725319) [SIGMOD 25]
3. [Are database system researchers making correct assumptions about transaction workloads?](https://dl.acm.org/doi/pdf/10.1145/3725268) [SIGMOD 25]
4. [BPF-DB: A Kernel-Embedded Transactional Database Management System For eBPF Applications](https://dl.acm.org/doi/pdf/10.1145/3725272) [SIGMOD 25]
5. [Styx: Transactional Stateful Functions on Streaming Dataflows](https://dl.acm.org/doi/pdf/10.1145/3725363) [SIGMOD 25]
6. [GTX: A Write-Optimized Latch-free Graph Data System with Transactional Support](https://dl.acm.org/doi/pdf/10.1145/3725305) [SIGMOD 25]
7. [Moving on From Group Commit: Autonomous Commit Enables High Throughput and Low Latency on NVMe SSDs](https://dl.acm.org/doi/pdf/10.1145/3725328) [SIGMOD 25]
8. [Low-latency transaction scheduling via userspace interrupts](https://kaisonghuang.github.io/resources/preemptdb-preprint.pdf) [SIGMOD 25]
9. [Sonata: Multi-Database Transactions Made Fast and Serializable](https://doi.org/10.14778/3748191.3748207) [VLDB 25]
10. [Many faces of ad hoc transactions](https://dl.acm.org/doi/10.1145/3708552) [ACM Comm. 25]
11. [TXSQL: lock optimizations towards high contented workloads](https://dl.acm.org/doi/10.1145/3722212.3724457) [SIGMOD 25]
12. [Lion: Minimizing Distributed Transactions through Adaptive Replica Provision](https://arxiv.org/pdf/2403.11221) [ICDE 24]
13. [FC: Adaptive Atomic Commit via Failure Detection](https://ieeexplore.ieee.org/document/10597727) [ICDE 24]
14. [NOMAD: Non-Exclusive Memory Tiering via Transactional Page Migration](https://www.usenix.org/system/files/osdi24-xiang.pdf) [OSDI 24]
15. [DRust: Language-Guided Distributed Shared Memory with Fine Granularity, Full Transparency, and Ultra Efficiency](https://www.usenix.org/system/files/osdi24-ma-haoran.pdf) [OSDI 24]
16. [GaussDB: A Cloud-Native Multi-Primary Database with Compute-Memory-Storage Disaggregation](https://www.vldb.org/pvldb/vol17/p3786-li.pdf) [VLDB 24]
17. [TDSQL: Tencent Distributed Database System](https://www.vldb.org/pvldb/vol17/p3869-chen.pdf) [VLDB 24]
18. [LazyLog: A New Shared Log Abstraction for Low-Latency Applications](https://doi.org/10.1145/3694715.3695983) [[SOSP](https://github.com/dassl-uiuc/LazyLog-Artifact) 24]
19. [Towards Optimal Transaction Scheduling](https://dl.acm.org/doi/10.14778/3681954.3681956) [[VLDB](https://github.com/audreyccheng/transaction-scheduling) 24]
20. [Fine-Grained Re-Execution for Efficient Batched Commit of Distributed Transactions](https://www.vldb.org/pvldb/vol16/p1930-dong.pdf) [VLDB 23]
21. [Epoxy: ACID Transactions Across Diverse Data Stores](https://www.vldb.org/pvldb/vol16/p2742-kraft.pdf) [VLDB 23]
22. [Transaction Scheduling: From Conflicts to Runtime Conflicts](https://dl.acm.org/doi/abs/10.1145/3588706) [SIGMOD 23]
23. [Knock Out 2PC with Practicality Intact: a High-performance and General Distributed Transaction Protocol](https://arxiv.org/pdf/2302.12517) [ICDE 23]
24. [Chardonnay: Fast and General Datacenter Transactions for On-Disk Databases](https://www.usenix.org/conference/osdi23/presentation/eldeeb) [OSDI 23]
25. [Efficient Distributed Transaction Processing in Heterogeneous Networks](https://www.vldb.org/pvldb/vol16/p1372-lu.pdf) [VLDB 23]
26. [GeoGauss: Strongly Consistent Coordinator-Free OLTP for Geo-Replicated SQL Database](https://dl.acm.org/doi/abs/10.1145/3588916) [SIGMOD 23]
27. [Progressive Partitioning for Parallelized Query Execution in Google's Napa](https://www.vldb.org/pvldb/vol16/p3475-sankaranarayanan.pdf) [VLDB 23]
28. [Krypton: Real-time Serving and Analytical SQL Engine at ByteDance](https://www.vldb.org/pvldb/vol16/p3528-chen.pdf) [VLDB 23]
29. [PolarDB-SCC: A Cloud-Native Database Ensuring Low Latency for Strongly Consistent Reads](https://www.vldb.org/pvldb/vol16/p3754-chen.pdf) [VLDB 23]
30. [Natural Language Interfaces for Databases with Deep Learning](https://www.vldb.org/pvldb/vol16/p3878-katsogiannis-meimarakis.pdf) [VLDB 23]
31. [ScaleDB: A Scalable, Asynchronous In-Memory Database](https://www.usenix.org/conference/osdi23/presentation/mehdi) [OSDI 23]
32. [Towards a Practical Database Management System with Verifiable ACID Properties and Transaction Correctness](https://doi.org/10.1145/3514221.3517851) [SIGMOD 22]
33. [Skeena: Efficient and Consistent Cross-Engine Transactions](https://doi.org/10.1145/3514221.3526171) [SIGMOD 22]
34. [Natto: Providing Distributed Transaction Prioritization for High-Contention Workloads](https://doi.org/10.1145/3514221.3526161) [SIGMOD 22]
35. [P4DB - The Case for In-Network OLTP](https://doi.org/10.1145/3514221.3517825) [SIGMOD 22]
36. [GaccO - A GPU-accelerated OLTP DBMS](https://doi.org/10.1145/3514221.3517876) [SIGMOD 22]
37. [Cornus: atomic commit for a cloud DBMS with storage disaggregation](https://dl.acm.org/doi/10.14778/3565816.3565837) [VLDB 22]
38. [Making Cache Monotonic and Consistent](https://www.vldb.org/pvldb/vol16/p891-cao.pdf) [VLDB 22]
39. [Plor: General Transactions with Predictable, Low Tail Latency](https://doi.org/10.1145/3514221.3517879) [SIGMOD 22]
40. [Epoch-based Commit and Replication in Distributed OLTP Databases](https://www.vldb.org/pvldb/vol14/p743-lu.pdf) [VLDB 21]
41. [CoroBase: coroutine-oriented main-memory database engine](https://dl.acm.org/doi/10.14778/3430915.3430932) [VLDB 21]
42. [Long-lived Transactions Made Less Harmful](https://dl.acm.org/doi/pdf/10.1145/3318464.3389714) [SIGMOD 20]
43. [Contention-aware lock scheduling for transactional databases](http://dl.acm.org/citation.cfm?doid=3187009.3177740) [VLDB 18]

### Vector Database

#### Systems
1. [Can You Trust the Vectors in Your Vector Database? Black-Hole Attack from Embedding Space Defects](https://www.vldb.org/pvldb/vol20/p31-li.pdf) [VLDB 27]
2. [Phantom Neighbors: Information Leakage and Its Prevention in Access-Controlled Vector Databases]() [SIGMOD 27]

#### Survey
1. [Advances of Query Processing in Vector Databases](https://vdb-query-processing.github.io/static/pdfs/vector_tutorial_vldb2026.pdf) [VLDB 26 Tutorial]
2. [A Survey on Query Processing in Vector Databases](https://xiejiadong.github.io/files/paper/vector_survey.pdf) [arXiv 26]
3. [Filtered Approximate Nearest Neighbor Search in Vector Databases: System Design and Performance Analysis](https://arxiv.org/pdf/2602.11443) [arXiv 26]
4. [Vector Search for the Future: From Memory-Resident, Static Heterogeneous Storage, to Cloud-Native Architectures](https://arxiv.org/pdf/2601.01937) [SIGMOD 26 tutorial]
5. [BigVectorBench: Heterogeneous Data Embedding and Compound Queries are Essential in Evaluating Vector Databases](https://www.vldb.org/pvldb/vol18/p1536-zhan.pdf) [VLDB 25]
6. [向量数据库及DB4LLM技术](https://www.jos.org.cn/jos/news/view/20250909140220001) [JOS 25]
7. [Evaluating and Generating Query Workloads for High Dimensional Vector Similarity Search](https://dl.acm.org/doi/pdf/10.1145/3711896.3737383) [KDD 25]
8. [Survey of Filtered Approximate Nearest Neighbor Search over the Vector-Scalar Hybrid Data](https://arxiv.org/pdf/2505.06501) [arXiv 25]
9. [Filtered Approximate Nearest Neighbor Search Cost Estimation](https://arxiv.org/pdf/2602.06721) [arXiv 25]
10. [Benchmarking Filtered Approximate Nearest Neighbor Search Algorithms on Transformer-based Embedding Vectors](https://arxiv.org/pdf/2507.21989) [arXiv 25]
11. [Are There Fundamental Limitations in Supporting Vector Data Management in Relational Databases? A Case Study of PostgreSQL](https://www.cs.purdue.edu/homes/csjgwang/pubs/ICDE24_VecDB.pdf) [ICDE 24]
12. [Survey of Vector Database Management Systems](https://arxiv.org/pdf/2310.14021#page=3.39) [VLDBJ 24]
13. [Vector Database Management Techniques and Systems](https://dl.acm.org/doi/pdf/10.1145/3626246.3654691) [SIGMOD 24]
14. [𝑺𝒕𝒆𝒊𝒏𝒆𝒓-Hardness: A Query Hardness Measure for Graph-Based ANN Indexes](https://www.vldb.org/pvldb/vol17/p4668-wang.pdf) [VLDB 24]
15. [ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data](https://arxiv.org/pdf/2403.04871) [arXiv 24]

#### Algorithms
1. [CORAL: Cross-modal Vector Retrieval via Incremental Graph Construction at Scale](https://www.vldb.org/pvldb/vol20/p95-wan.pdf) [VLDB 27]
2. [HNSecW: A Logarithmic-Time MPC Protocol for Approximate Nearest Neighbor Search](https://www.vldb.org/pvldb/vol20/p284-zhang.pdf) [VLDB 27]
3. [CAMP-HNSW: Hardware-Topological Co-Design for OOD-Robust ANNS via Cache Alignment and Targeted Rewiring](https://www.vldb.org/pvldb/vol20/p438-jin.pdf) [VLDB 27]
4. [NAVIS: Concurrent Search and Update with Low Position-Seeking Overhead in On-SSD Graph-Based Vector Search](https://www.vldb.org/pvldb/vol20/p481-song.pdf) [VLDB 27]
5. [Alloy: Fault-Tolerant ANN Search at Near-Zero Storage Overhead via Redundancy Unification](https://www.vldb.org/pvldb/vol20/p496-bi.pdf) [VLDB 27]
6. [Prior-Free Indexing for Cross-Modal Vector Search](https://www.vldb.org/pvldb/vol20/p581-xie.pdf) [VLDB 27]
7. [PolyGraph: An Efficient Multi-Vector Index for Approximate Nearest-Neighbor Search on Multi-Vector Data](https://www.vldb.org/pvldb/vol20/p663-xu.pdf) [VLDB 27]
8. [SparsePath: Efficient Search and Updates for Distributed In-Memory Graph-Based ANNS](https://www.vldb.org/pvldb/vol20/p770-oh.pdf) [VLDB 27]
9. [StreamPLAID: Efficient Incremental Indexing via Monotonic Radius Hierarchical Partitioning for Multi-Vector Retrieval](https://www.vldb.org/pvldb/vol20/p899-ma.pdf) [VLDB 27]
10. [Federated Vector Retrieval across Heterogeneous VectorDBs](https://www.vldb.org/pvldb/vol20/p912-lim.pdf) [VLDB 27]
11. [VADER: Filtered Vector Search with Declarative Recall](https://www.vldb.org/pvldb/vol20/p927-chatzakis.pdf) [VLDB 27]
12. [Metric Algebra: Embedding-Independence in Vector Databases]() [SIGMOD 27]
13. [Exploiting Structural Properties for Efficient Constraint-Aware HNSW Hyperparameter Tuning]() [SIGMOD 27]
14. [Fast Label-Filtering Approximate Nearest Neighbor Search via Progressive Label Set Stratification]() [SIGMOD 27]
15. [Hardware-Optimized Quantized Graphs for Fast Similarity Search]() [SIGMOD 27]
16. [Catching Inconsistencies in Vector Similarity Retrieval]() [SIGMOD 27]
17. [Reverse Neighbor Sliding and Order Selection for Efficient Multi-Proximity Graph Merging]() [SIGMOD 27]
18. [TITAN: A High-Throughput Distributed System for Approximate Nearest Neighbor Search on Large-scale Datasets]() [SIGMOD 27]
19. [All-in-one Graph-based Indexing for Hybrid Search on GPUs]() [SIGMOD 27]
20. [Dynamic Graph Indexing for Label-Filtered Approximate Nearest Neighbor Search]() [SIGMOD 27]
21. [RaP: A Redirect-and-Patch Framework for Efficient Dynamic Updates in Graph-Based ANN Indexes]() [SIGMOD 27]
22. [Amora: Communication-Efficient Private Approximate Nearest Neighbors Search]() [SIGMOD 27]
23. [Revisiting the Index Construction of Proximity Graph-Based Approximate Nearest Neighbor Search](https://www.vldb.org/pvldb/vol18/p1825-liu.pdf) [VLDB 26]
24. [TRIM: Accelerating High-Dimensional Vector Similarity Search with Enhanced Triangle-Inequality-Based Pruning](https://dl.acm.org/doi/10.1145/3769838) [SIGMOD 26]
25. [HARMONY: A Scalable Distributed Vector Database for High-Throughput Approximate Nearest Neighbor Search](https://dl.acm.org/doi/pdf/10.1145/3749167) [SIGMOD 26]
26. [Beyond Vector Search: Querying With and Without Predicates](https://dl.acm.org/doi/pdf/10.1145/3769765) [SIGMOD 26]
27. [Dynamically Detect and Fix Hardness for Efficient Approximate Nearest Neighbor Search](https://dl.acm.org/doi/10.1145/3769783) [SIGMOD 26]
28. [Generalized Range Filtering Approximate Nearest Neighbor Search: Containment and Overlap](https://arxiv.org/pdf/2605.26474) [KDD 26]
29. [To GPU or Not to GPU: Vector Search in Relational Engines](https://arxiv.org/pdf/2605.15957) [arXiv 26]
30. [Attribute Filtering in Approximate Nearest Neighbor Search: An In-depth Experimental Study](https://www.arxiv.org/pdf/2508.16263) [SIGMOD 26]
31. [TigerVector: Supporting Vector Search in Graph Databases for Advanced RAGs](https://dl.acm.org/doi/10.1145/3722212.3724456) [SIGMOD 26]
32. [Fast Vector Search in PostgreSQL: A Decoupled Approach](https://www.vldb.org/cidrdb/papers/2026/p2-liu.pdf) [CIDR 26]
33. [An Experimental Evaluation of Hybrid Querying on Vectors](https://www.vldb.org/pvldb/vol19/p183-zheng.pdf) [VLDB 26]
34. [Practical and Asymptotically Optimal Quantization of High-Dimensional Vectors in Euclidean Space for Approximate Nearest Neighbor Search](https://arxiv.org/pdf/2409.09913) [SIGMOD 25]
35. [MIRAGE-ANNS: Mixed Approach Graph-based Indexing for Approximate Nearest Neighbor Search](https://dl.acm.org/doi/pdf/10.1145/3725325) [SIGMOD 25]
36. [UNIFY: Unified Index for Range Filtered Approximate Nearest Neighbors Search](https://www.vldb.org/pvldb/vol18/p1118-yao.pdf) [VLDB 25]
37. [FlowWalker: A Memory-efficient and High-performance GPU-based Dynamic Graph Random Walk Framework](https://www.vldb.org/pvldb/vol17/p1788-mei.pdf) [VLDB 24]

### Graph Database

1. [Single-Pass Estimation of the Clustering Coefficient Distribution in Graph Streams](https://www.vldb.org/pvldb/vol20/p381-boldrin.pdf) [VLDB 27]
2. [From Large to Small Graphs: A Data Management Perspective on Sampling in Graph Neural Network Training](https://www.vldb.org/pvldb/vol20/p566-vatter.pdf) [VLDB 27]
3. [EmbedPart: Embedding-Driven Graph Partitioning for Scalable Graph Neural Network Training](https://www.vldb.org/pvldb/vol20/p885-merkel.pdf) [VLDB 27]
4. [Efficient Querying of Maximum Connectivity-Based Quasi-Cliques in Large Graphs]() [SIGMOD 27]
5. [Break Iteration Barrier: Parallelize Priority-Based Graph Processing]() [SIGMOD 27]
6. [To Learn or Not to Learn? An in-depth Empirical Analysis of Community Search Approaches: [Experiments & Analysis]]() [SIGMOD 27]
7. [Budgeted Interactive Property Graph Repair with GNN]() [SIGMOD 27]
8. [SCOUT: Coupling-Free Bounds for Trillion-Scale Top-k Retrieval in Sparse Tensor Factorization]() [SIGMOD 27]
9. [Effective Structurally Similar Community Search in Large Temporal Graphs]() [SIGMOD 27]
10. [Algebraic Subgraph Counting]() [SIGMOD 27]
11. [Exact Graph Structure Learning with Tensor Affinity for Topology-Refined Deep Clustering]() [SIGMOD 27]
12. [FenWalker: Towards FPGA Accelerated Dynamic Graph Random Walks on Massive Graphs]() [SIGMOD 27]
13. [Crane: An Accurate and Scalable Neural Sketch for Graph Stream Summarization]() [SIGMOD 27]
14. [Robust Coreness Estimation via H-index under Edge LDP]() [SIGMOD 27]
15. [FastTGM: Efficient Seed-Rooted Temporal Motif Counting with Compressed States]() [SIGMOD 27]
16. [Computing d-separation on Causal Property Graphs]() [SIGMOD 27]
17. [FROST: Accelerating Temporal Graph Neural Network Training via a Unified Multi-GPU Framework]() [SIGMOD 27]
18. [Hybrid-Sketching Methods for Dynamic Connectivity on Sparse Graphs]() [SIGMOD 27]
19. [EDGE-CSM: Edge-Driven Graph Engine for Continuous Subgraph Matching]() [SIGMOD 27]
20. [Counting hypertriangles through hypergraph orientations]() [SIGMOD 27]
21. [Efficient Higher Order Truss Decomposition on Graphs]() [SIGMOD 27]
22. [Efficient Personalized PageRank Computation for Arbitrary Damping Factors: A Gradient-Based Approach]() [SIGMOD 27]
23. [Algorithm Support for Graph Databases, Done Right]() [SIGMOD 27]

### Time-Series Database
1. [QUALS: Corpus Equilibrium for Universal Forecasting via Pattern Quantization and Learnability Synchronization](https://www.vldb.org/pvldb/vol20/p108-li.pdf) [VLDB 27]
2. [Seasonal Time Series Compression with Decomposition](https://www.vldb.org/pvldb/vol20/p552-chen.pdf) [VLDB 27]
3. [SCAMPI – Fast Pattern Discovery in Massive Time Series]() [SIGMOD 27]
4. [An Experimental Evaluation of Anomaly Detection in Time Series](https://www.vldb.org/pvldb/vol17/p483-zhang.pdf) [VLDB 24]

### Multi-Modal Database
1. [When RAG Meets Query Planning: Logical Query Trees for Exploratory Reasoning Problems]() [SIGMOD 27]
2. [The Stretto Execution Engine for Semantic Data Systems]() [SIGMOD 27]
3. [Morrila: Cost-Based Placement of Semantic Operators in Hybrid Query Plans]() [SIGMOD 27]
4. [OntoTKGE: Ontology-Enhanced Temporal Knowledge Graph Extrapolation](https://www.vldb.org/pvldb/vol20/p220-lin.pdf) [VLDB 27]
5. [Exqutor: Extended Query Optimizer for Vector-augmented Analytical Queries](https://arxiv.org/pdf/2512.09695) [ICDE 26]
6. [KathDB: Explainable Multimodal Database Management System with Human-AI Collaboration](https://www.vldb.org/cidrdb/papers/2026/p14-xiao.pdf) [CIDR 26]
7. [Graph-centric Cross-model Data Integration and Analytics in a Unified Multi-model Database](https://arxiv.org/pdf/2603.01598) [arXiv 26]
8. [Beyond Relational: Semantic-Aware Multi-Modal Analytics with LLM-Native Query Optimization](https://arxiv.org/pdf/2511.19830) [arXiv 25]
#### Survey

## Query

### Query Schedule
1. [Unfair by design: eBPF-based scheduling of mixed database workloads](https://www.vldb.org/pvldb/vol20/p649-bilodeau-savaria.pdf) [VLDB 27]
2. [Taming Multi-Dimensional Skew in Sparse Matrix Multiplication with Contention-Aware Scheduling](https://www.vldb.org/pvldb/vol20/p835-huang.pdf) [VLDB 27]
3. [EASE: Resource-aware Query Scheduling across Heterogeneous Cloud Compute Services](https://dl.acm.org/doi/pdf/10.1145/3837108) [SIGMOD 26]
4. [Laser: Buffer-Aware Learned Query Scheduling in Master-Standby Databases](https://www.vldb.org/pvldb/vol18/p743-li.pdf) [VLDB 25]
5. [Improving DBMS Scheduling Decisions with Accurate Performance Prediction on Concurrent Queries](https://www.vldb.org/pvldb/vol18/p4185-wu.pdf) [VLDB 25]
6. [Rotary: A Resource Arbitration Framework for Progressive Iterative Analytics](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10184533) [ICDE 23]
7. [Memory Efficient Scheduling of Query Pipeline Execution](https://www.cidrdb.org/cidr2022/papers/p82-landgraf.pdf) [CIDR 22]
8. [LSched: A Workload-Aware Learned Query Scheduler for Analytical Database Systems](https://dl.acm.org/doi/pdf/10.1145/3514221.3526158) [SIGMOD 22]
9. [Self-Tuning Query Scheduling for Analytical Workloads](https://15721.courses.cs.cmu.edu/spring2024/papers/08-scheduling/wagner-sigmod21.pdf) [SIGMOD 21]

### Query Optimization
1. [OpenMind: Query-Time Diversification via Logical Rules](https://www.vldb.org/pvldb/vol20/p524-fan.pdf) [VLDB 27]
2. [Optimizing Queries with Approximate Common Subexpressions](https://www.vldb.org/pvldb/vol20/p623-bruno.pdf) [VLDB 27]
3. [Fast Discovery of Conditional Functional Dependencies via Transformer-Guided Relation Partitioning](https://www.vldb.org/pvldb/vol20/p395-jin.pdf) [VLDB 27]
4. [Auto-Configuration for Effective Rule Discovery](https://www.vldb.org/pvldb/vol20/p538-chen.pdf) [VLDB 27]
5. [JSON Schema Inclusion through Refutational Normalization: Reconciling Efficiency and Completeness](https://www.vldb.org/pvldb/vol20/p858-baazizi.pdf) [VLDB 27]
6. [Alignment-Guided Largest Table Overlap Size Estimation]() [SIGMOD 27]
7. [Unleashing Data Dependency-based Query Optimization](https://openproceedings.org/2026/conf/edbt/paper-138.pdf) [EDBT 26]
8. [Rethink Query Optimization in HTAP Databases](https://dl.acm.org/doi/pdf/10.1145/3626750) [SIGMOD 24]
9. [SPQO: Learning to Safely Reuse Cached Plans for Dynamic Workloads](https://link.springer.com/chapter/10.1007/978-981-97-5552-3_21) [DASFAA 24]
10. [Optimizing Nested Recursive Queries](https://dl.acm.org/doi/pdf/10.1145/3639271) [SIGMOD 24]
11.  [Efficient Enumeration of Recursive Plans in Transformation-based Query Optimizers](https://www.vldb.org/pvldb/vol17/p3095-geneves.pdf) [VLDB 24]
12. [Presto's History-based Query Optimizer](https://www.vldb.org/pvldb/vol17/p4077-shankhdhar.pdf) [VLDB 24]
13. [Discovering Functional Dependencies through Hitting Set Enumeration](https://dl.acm.org/doi/pdf/10.1145/3639298) [SIGMOD 24]
14. [Efficient Massively Parallel Join Optimization for Large Queries](https://15799.courses.cs.cmu.edu/spring2025/papers/09-parallelization1/mancini-sigmod2022.pdf) [SIGMOD 22]
15. [Adaptive Optimization of Very Large Join Queries](https://15799.courses.cs.cmu.edu/spring2025/papers/07-joins1/neumann-sigmod2018.pdf) [SIGMOD 18]
16. [Leveraging Re-costing for Online Optimization of Parameterized Queries with Guarantees](https://15799.courses.cs.cmu.edu/spring2025/papers/16-parametric/dutt-sigmod2017.pdf) [SIGMOD 17]
17. [Sampling-Based Query Re-Optimization](https://pages.cs.wisc.edu/~wentaowu/papers/sigmod16-reoptimization.pdf) [SIGMOD 16]
#### Robust Query Optimization
1. [Approximate Query Processing under Updates](https://dl.acm.org/doi/pdf/10.1145/3769760) [SIGMOD 26]
2. [ROME: Robust Query Optimization via Parallel Multi-Plan Execution](https://dl.acm.org/doi/10.1145/3654973) [SIGMOD 24]
3. [Efficient Query Re-optimization with Judicious Subquery Selections](https://dl.acm.org/doi/pdf/10.1145/3589330) [SIGMOD 23]
4. [Robust Query Optimization Methods With Respect to Estimation Errors: A Survey](https://dl.acm.org/doi/pdf/10.1145/2854006.2854012) [SIGMOD 15]
5. [Robust query processing through progressive optimization](https://dl.acm.org/doi/abs/10.1145/1007568.1007642) [SIGMOD 04]

#### Query Rewrite
1. [Efficient Dialect-Agnostic SQL Equivalence Refutation]() [SIGMOD 27]
2. [VPJoin: Verifiable and Privacy-Preserving Multi-Way Join Verification via Zero-Knowledge Proofs]() [SIGMOD 27]
3. [PoneglyphDB: Efficient Non-interactive Zero-Knowledge Proofs for Arbitrary SQL-Query Verification](https://dl.acm.org/doi/pdf/10.1145/3709713) [SIGMOD 25]
4. [Query Weak Equivalence and Its Verification in Analytical Databases]() [ICDE 25]
5. [Proving Cypher Query Equivalence]() [ICDE 25]
6. [GEqO: ML-Accelerated Semantic Equivalence Detection](https://dl.acm.org/doi/pdf/10.1145/3626710) [SIGMOD 24]
7. [Proving Query Equivalence Using Linear Integer Arithmetic](https://dl.acm.org/doi/pdf/10.1145/3626768) [SIGMOD 24]
8. [QED: A Powerful Query Equivalence Decider for SQL](https://www.vldb.org/pvldb/vol17/p3602-wang.pdf) [VLDB 24]
9. [VeriEQL: Bounded Equivalence Verification for Complex SQL Queries with Integrity Constraints](https://pinhanzhao.com/papers/oopsla24.pdf) [OOPSLA 24]
10. [QueryBooster: Improving SQL Performance Using Middleware Services for Human-Centered Query Rewriting](https://www.vldb.org/pvldb/vol16/p2911-bai.pdf) [VLDB 23]
11. [SlabCity: Whole-Query Optimization using Program Synthesis](https://dl.acm.org/doi/pdf/10.14778/3611479.3611515) [VLDB 23]

#### Cardinality Estimation
##### Histogram
1. [On Rectangular Partitionings in Two Dimensions: Algorithms, Complexity, and Applications](https://link.springer.com/chapter/10.1007/3-540-49257-7_16) [ICDT 99]
2. [Selectivity Estimation Without the  Attribute Value Independence Assumption](https://www.madgik.di.uoa.gr/sites/default/files/2018-06/vldb97_pp486-495.pdf) (**MHIST**) [SIGMOD 97]
3. [Optimal Histograms for Limiting Worst-Case Error Propagation in the Size of Join Results](https://dl.acm.org/doi/pdf/10.1145/169725.169708) [ACM Transactions on Database Systems 93]
4. [Equi-Depth Histograms For Estimating Selectivity Factors For Multi-Dimensional Queries](https://dl.acm.org/doi/pdf/10.1145/971701.50205) [None 87]
5. [TKHist: Cardinality Estimation for Join Queries via Histograms with Dominant Attribute Correlation Finding](https://arxiv.org/pdf/2510.15368) [arXiv 25]
6. [Improving Accuracy and Robustness of Self-Tuning Histograms by Subspace Clustering](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=7067401) [TKDE 15]
7. [Efficiently adapting graphical models for selectivity estimation](https://www.cl.cam.ac.uk/~ey204/teaching/ACS/R244_2020_2021/papers/tzoumas_VLDB_2013.pdf) [VLDB 13]
8. [Consistent Histograms In The Presence of Distinct Value Counts](https://dl.acm.org/doi/pdf/10.14778/1687627.1687723) [VLDB 08]
9. [Join Over Histograms](http://www.adellera.it/static_html/investigations/join_over_histograms/JoinOverHistograms.pdf) [Alberto Dell'Era 07]
10. [ISOMER: Consistent histogram construction using query feedback](https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=55708905fb9ecd1ffa2f41638410f672147ccdaa) [ICDE 06]
11. [A multi-dimensional histogram for selectivity estimation and fast approximate query answering](https://dl.acm.org/doi/pdf/10.5555/961322.961374) [CASCON 03]
12. [The history of histograms (abridged)](https://www.vldb.org/conf/2003/papers/S02P01.pdf) [VLDB 03]
13. [SASH: A Self-Adaptive Histogram Set for Dynamically Changing Workloads](https://www.ittc.ku.edu/~jsv/Papers/LWV03.sash.pdf)[VLDB 03]
14. [Selectivity estimators for multidimensional range queries over real attributes](https://cs.gmu.edu/~carlotta/publications/vldb090.pdf) (**GENHIST**) [VLDB 03]
15. [Independence is good: Dependency-based histogram synopses for high-dimensional data](https://dl.acm.org/doi/pdf/10.1145/376284.375685) (**DBHist**) [SIGMOD 01]
16. [STHoles: a multidimensional workload-aware histogram](http://www.cs.columbia.edu/~gravano/Papers/2001/sigmod01b.pdf) [SIGMOD 01]
17. [Selectivity Estimation using Probabilistic Models](https://dl.acm.org/doi/pdf/10.1145/375663.375727)[SIGMOD 01]
18. [Approximating multi-dimensional aggregate range queries over real attributes](https://dl.acm.org/doi/pdf/10.1145/335191.335448) (**GENHIST**) [SIGMOD 00]

##### Sampling
1. [Combining Aggregation and Sampling (Nearly) Optimally for Approximate Query Processing](https://arxiv.org/pdf/2103.15994.pdf) [SIGMOD 21]
2. [Two-Level Sampling for Join Size Estimation](https://15721.courses.cs.cmu.edu/spring2023/papers/18-costmodels/p759-chen.pdf) [SIGMOD 17]

##### Learn Data Distribution Function
1. [CoLSE: A Lightweight and Robust Hybrid Learned Model for Single-Table Cardinality Estimation using Joint CDF](https://renata.borovica-gajic.com/data/2026_icde_lankadinee.pdf) [ICDE 26]
2. [LHist: Towards Learning Multidimensional Histogram for Massive Spatial Data](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=9458896) [ICDE 21]
3. [Estimating Join Selectivities using  Bandwidth-Optimized Kernel Density Models](https://www.vldb.org/pvldb/vol10/p2085-kiefer.pdf) [VLDB 17]

##### Others
1. [Access path selection in a relational database management system](https://courses.cs.duke.edu/compsci516/cps216/spring03/papers/selinger-etal-1979.pdf) [SIGMOD 79]
2. [Near-Optimal Per-Key Streaming Quantile Estimation]() [SIGMOD 27]
3. [Sample-based Distinct Cardinality Estimation for Multiple Attributes in Multi-Dataset Queries](https://www.vldb.org/pvldb/vol19/p1115-mahin.pdf) [VLDB 26]
4.  [Cardinality Estimation for Having-Clauses](https://www.vldb.org/pvldb/vol18/p28-moerkotte.pdf) [VLDB 25]
5.  [Faper: Join Tree with Uncertainty Awareness for Faster, More Precise and Robust Cardinality Estimation](https://link.springer.com/chapter/10.1007/978-981-96-8170-9_33) [PAKDD 25]
6. [Downsizing Diffusion Models for Cardinality Estimation](https://arxiv.org/pdf/2510.20681) [arXiv 25]
7.  [JoinSketch: A Sketch Algorithm for Accurate and Unbiased Inner-Product Estimation](https://yangtonghome.github.io/uploads/JoinSketch_2023.pdf) [SIGMOD 23]
8.  [Efficient and Effective Cardinality Estimation for Skyline Family](https://dl.acm.org/doi/abs/10.1145/3588958) [SIGMOD 23]
9.  [Exact Cardinality Query Optimization with Bounded Execution Cost](https://dl.acm.org/doi/pdf/10.1145/3299869.3300087) [SIGMOD 19]
10.  [Plan Bouquets: Query Processing without Selectivity Estimation](https://dsl.cds.iisc.ac.in/~course/DBMS/papers/planBouquet.pdf) [SIGMOD 14]

##### Survey
1. [Analyzing the Impact of Cardinality Estimation on Execution Plans in Microsof SQL Server](https://www.vldb.org/pvldb/vol16/p2871-dutt.pdf) [VLDB 23]
2. [Preventing bad plans by bounding the impact of cardinality estimation errors](https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=986d26dd8fa2355e9356ab2740b76e691cb22a15) [VLDB 09]
3. [Synopses for Massive Data: Samples, Histograms, Wavelets, Sketches](https://dsf.berkeley.edu/cs286/papers/synopses-fntdb2012.pdf) [A detailed book published in 2012]

##### Special Case
1. [TraHist: Fast and Accurate Cardinality Estimation for Trajectory Data]() [SIGMOD 27]
2. [Bridging the Gap: Cardinality Estimation for Semantic Queries on Unstructured Data](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/SIGMOD26-SemanticCE.pdf) [SIGMOD 26]
3. [Selectivity Estimation for Queries Containing Predicates over Set-Valued Attributes](https://dl.acm.org/doi/pdf/10.1145/3626755) [SIGMOD 24]

#### Join Order
1. [DPconv: Super-Polynomially Faster Join Ordering](https://15799.courses.cs.cmu.edu/spring2025/papers/07-joins1/stoian-sigmod2025.pdf) [SIGMOD 25]
2. [Debunking the Myth of Join Ordering: Toward Robust SQL Analytics](https://arxiv.org/pdf/2502.15181) [SIGMOD 25]
3. [AJOSC: Adaptive join order selection for continuous queries on data streams]() [SIGMOD 25]
4. [Quantum-Inspired Digital Annealing for Join Ordering](https://www.vldb.org/pvldb/vol17/p511-schonberger.pdf) [[VLDB 24](https://github.com/lfd/vldb24)]
5. [POLAR: Adaptive and Non-invasive Join Order Selection via Plans of Least Resistance](https://www.vldb.org/pvldb/vol17/p1350-justen.pdf) [VLDB 24] [![](https://img.shields.io/github/stars/damslab/reproducibility?style=social&label=Code+Stars)](https://github.com/damslab/reproducibility/tree/master/vldb2024-POLAR)
6. [Sub-optimal Join Order Identification with L1-error](https://dl.acm.org/doi/pdf/10.1145/3639272) [SIGMOD 24]
7. [Join Order Selection with Deep Reinforcement Learning: Fundamentals, Techniques, and Challenges](https://www.vldb.org/pvldb/vol16/p3882-yan.pdf) [VLDB 23]
8. [Efficiently Computing Join Orders with Heuristic Search](https://dl.acm.org/doi/pdf/10.1145/3588927) [SIGMOD 23]
9. [Ready to Leap (by Co-Design)? Join Order Optimisation on Quantum Hardware](https://dl.acm.org/doi/pdf/10.1145/3588946) [SIGMOD 23]
10. [Counter Strike: Generic Top-Down Join Enumeration for Hypergraphs](https://15799.courses.cs.cmu.edu/spring2025/papers/08-joins2/fender-vldb2013.pdf) [VLDB 13]
11. [A New, Highly Efficient, and Easy To Implement Top-Down Join Enumeration Algorithm](https://15799.courses.cs.cmu.edu/spring2025/papers/08-joins2/fender-icde2011.pdf) [VLDB 11]
12. [Optimal Top-Down Join Enumeration](https://15799.courses.cs.cmu.edu/spring2025/papers/08-joins2/dehaan-sigmod2007.pdf) [SIGMOD 07]

#### Join Algorithms
1. [MEPID-Join: Scaling Processing-in-DIMM Joins Using Adaptive Key-Level Replication](https://www.vldb.org/pvldb/vol20/p66-lee.pdf) [VLDB 27]
2. [GJP: Fast and Efficient Join-Project Query Processing on GPUs Using Density-Aware Matrix Multiplication]() [SIGMOD 27]
3. [Joining Large String Collections with Jaro-Winkler Similarity]() [SIGMOD 27]
4. [Efficiently Processing Joins and Grouped Aggregations on GPUs](https://dl.acm.org/doi/pdf/10.1145/3709689) [SIGMOD 25]
5. [HoneyComb: A Parallel Worst-Case Optimal Join on Multicores](https://dl.acm.org/doi/pdf/10.1145/3725307) [SIGMOD 25]
6. [SwiftSpatial: Spatial Joins on Modern Hardware](https://dl.acm.org/doi/pdf/10.1145/3725361) [SIGMOD 25]
7. [Accelerate Distributed Joins with Predicate Transfer](https://dl.acm.org/doi/pdf/10.1145/3725259) [SIGMOD 25]
8. [Reservoir Sampling over Joins](https://arxiv.org/pdf/2404.03194.pdf#page=1.48) [SIGMOD 24]
9. [Predicate Transfer: Efficient Pre-Filtering on Multi-Join Queries](https://www.cidrdb.org/cidr2024/papers/p22-yang.pdf) [CIDR 24]
10. [Robust Join Processing with Diamond Hardened Joins](https://www.vldb.org/pvldb/vol17/p3215-birler.pdf) [VLDB 24]
11. [Free Join: Unifying Worst-Cast Optimal and Traditional Joins](https://arxiv.org/pdf/2301.10841.pdf) [arXiv 23]
12. [Adopting Worst-Case Optimal Joins in Relational Database Systems](https://www.vldb.org/pvldb/vol13/p1891-freitag.pdf) [VLDB 20]
13. [Worst-Case Optimal Join Algorithms: Techniques, Results, and Open Problems](https://arxiv.org/pdf/1803.09930.pdf) [SIGMOD 18]
14. [An Experimental Comparison of Thirteen Relational Equi-Joins in Main Memory](https://15721.courses.cs.cmu.edu/spring2018/papers/19-hashjoins/schuh-sigmod2016.pdf) [SIGMOD 16]
15. [Lightning Fast and Space Efficient Inequality Joins](https://vldb.org/pvldb/vol8/p2074-khayyat.pdf) [VLDB 15]
16. [Massively Parallel Sort-Merge Joins in Main Memory Multi-Core Database Systems](https://15721.courses.cs.cmu.edu/spring2023/papers/12-sortmergejoins/p1064-albutiu.pdf) [VLDB 12]
17. [Leapfrog Triejoin: a worst-case optimal join algorithm](https://arxiv.org/pdf/1210.0481.pdf) [International Conference on Database Theory 12]

#### Subquery and View
1. [Foreign Keys Open the Door for Faster Incremental View Maintenance](https://dl.acm.org/doi/pdf/10.1145/3588720) [SIGMOD 23]
2. [Unnesting Arbitrary Queries](https://btw-2015.informatik.uni-hamburg.de/res/proceedings/Hauptband/Wiss/Neumann-Unnesting_Arbitrary_Querie.pdf) [15]
#### Cost Model
1. [Embrace Overfitting: Memory-Augmented Query Costing at Databricks](https://www.vldb.org/pvldb/vol20/p826-zhang.pdf) [VLDB 27]
2. [Rethinking Learned Cost Models: Why Start from Scratch?](https://dl.acm.org/doi/pdf/10.1145/3626769) [SIGMOD 24]
3. [Cackle: Analytical Workload Cost and Performance Stability With Elastic Pools](https://dl.acm.org/doi/pdf/10.1145/3626720) [SIGMOD 24]
4. [Query Performance Prediction for Concurrent Queries using Graph Embedding](http://www.vldb.org/pvldb/vol13/p1416-zhou.pdf) [VLDB 20]
5. [Forecasting the cost of processing multi-join queries via hashing for main-memory databases](https://arxiv.org/pdf/1507.03049.pdf) [SoCC 15]
6. [Predicting query execution time: are optimizer cost models really unusable?](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=6544899) [ICDE 13]
7. [Towards Predicting Query Execution Time for Concurrent and Dynamic Database Workloads](https://pages.cs.wisc.edu/~wentaowu/papers/vldb13-prediction-cc.pdf) [VLDB 13]
8. [LEO – DB2’s LEarning Optimizer](https://15721.courses.cs.cmu.edu/spring2023/papers/18-costmodels/stillger-vldb2001.pdf) [VLDB 11]

#### Survey
1. [How to Optimize SQL Queries? A Comparison Between Split, Holistic, and Hybrid Approaches](https://www.vldb.org/pvldb/vol18/p3910-gretscher.pdf) [VLDB 25]
2. [Workload Insights From The Snowflake Data Cloud: What Do Production Analytic Queries Really Look Like?](https://www.vldb.org/pvldb/vol18/p5126-bress.pdf) [VLDB 25]
3. [Simple Adaptive Query Processing vs. Learned Query Optimizers: Observations and Analysis](https://www.vldb.org/pvldb/vol16/p2962-zhang.pdf) [VLDB 23]
4. [Have query optimizers hit the wall?](https://link.springer.com/article/10.1007/s00778-021-00689-y) [VLDBJ 22]
5. [Data dependencies for query optimization: a survey](https://link.springer.com/article/10.1007/s00778-021-00676-3) [VLDBJ 22]
6. [A Survey on Advancing the DBMS Query Optimizer: Cardinality Estimation, Cost Model, and Plan Enumeration](https://arxiv.org/pdf/2101.01507.pdf) [VLDB 21]
7. [Query optimization through the looking glass, and what we found running the Join Order Benchmark](https://15799.courses.cs.cmu.edu/spring2025/papers/13-cardinalities1/leis-vldbj2017.pdf) [VLDBJ 17]
8. [How Good Are Query Optimizers, Really?](https://www.vldb.org/pvldb/vol9/p204-leis.pdf) [VLDB 15]

### Query Execution
1. [MIEX: A Scalable and High-Performance Execution Framework for Blockchain Systems under Mixed Workloads](https://www.vldb.org/pvldb/vol20/p81-tang.pdf) [VLDB 27]
2. [Unleashing the Full Potential of Heterogeneous CPU-GPU Resources for Efficient and Scalable Subgraph Matching](https://www.vldb.org/pvldb/vol20/p256-wang.pdf) [VLDB 27]
3. [ObliGraph: Graph Pattern Query Processing with Full and Differential Obliviousness](https://www.vldb.org/pvldb/vol20/p510-xu.pdf) [VLDB 27]
4. [BAG: A Bound-Aware Graph Partitioned Framework for Spatial Queries over Moving Objects on Road Networks](https://www.vldb.org/pvldb/vol20/p706-yu.pdf) [VLDB 27]
5. [Oasis: Hiding the Cost of Querying Parquet Files in the Datapath](https://www.vldb.org/pvldb/vol20/p941-dann.pdf) [VLDB 27]
6. [NeutronSparse: Coordinating Heterogeneous Engines for Sparse Matrix Multiplication on NPUs]() [SIGMOD 27]
7. [AdaBool: Sparse Boolean Matrix Processing with Adaptive Data Representation]() [SIGMOD 27]
8. [Functions Become Data: Implementing Higher-Order SQL Lambda Functions]() [SIGMOD 27]
9. [Efficient Path Query Processing in Relational Database Systems]() [SIGMOD 27]
10. [Tile-Based Decompression in Compiled GPU Engines](https://www.vldb.org/pvldb/vol20/p352-boffa.pdf) [VLDB 27]
11. [I Can’t Believe It’s Not Yannakakis: Pragmatic Bitmap Filters in Microsoft SQL Server](https://www.vldb.org/cidrdb/papers/2026/p29-zhao.pdf) [CIDR 26]
12. [End-to-End Declarative Data Analytics: Co-designing Engines, Interfaces, and Cloud Infrastructure](https://www.vldb.org/cidrdb/papers/2026/p15-li.pdf) [CIDR 26]
13. [On the Vexing Difficulty of Evaluating IN Predicates](https://www.vldb.org/cidrdb/papers/2026/p3-birler.pdf) [CIDR 26]
14. [Hash Joins Meet CXL: A Fresh Look](https://www.vldb.org/cidrdb/papers/2026/p1-huang.pdf) [CIDR 26]
15. [Robust Predicate Transfer with Dynamic Execution](https://www.vldb.org/pvldb/vol19/p1278-qiao.pdf) [VLDB 26]
16. [The Key to Effective UDF Optimization: Before Inlining, First Perform Outlining](https://www.vldb.org/pvldb/vol18/p1-arch.pdf) [VLDB 25]
17. [High-Performance Query Processing with NVMe Arrays: Spilling without Killing Performance](https://www.cs.cit.tum.de/fileadmin/w00cfj/dis/papers/umami.pdf) [SIGMOD 25]
18. [Data Chunk Compaction in Vectorized Execution](https://dl.acm.org/doi/pdf/10.1145/3709676) [SIGMOD 25]
19. [FAAQP: Fast and Accurate Approximate Query Processing based on Bitmap-augmented Sum-Product Network](https://dl.acm.org/doi/abs/10.1145/3725292) [SIGMOD 25]
20. [ChainedFilter: Combining Membership Filters by Chain Rule](https://dl.acm.org/doi/pdf/10.1145/3626721) [SIGMOD 24]
21. [Saving Money for Analytical Workloads in the Cloud](https://dl.acm.org/doi/pdf/10.14778/3681954.3682018) [VLDB 24]
22. [Adaptive and Robust Query Execution for Lakehouses at Scale](https://www.vldb.org/pvldb/vol17/p3947-bu.pdf) [VLDB 24]
23. [DuckDB-SGX2: The Good, The Bad and The Ugly within Confidential Analytical Query Processing](https://dl.acm.org/doi/pdf/10.1145/3662010.3663447) [DaMoN 24]
24. [SkinnerMT: Parallelizing for Efficiency and Robustness in Adaptive Query Processing on Multicore Platforms](https://www.vldb.org/pvldb/vol16/p905-wei.pdf) [VLDB 22]
25. [Building Advanced SQL Analytics From Low-Level Plan Operators](https://db.in.tum.de/~kohn/papers/lolepops-sigmod21.pdf) [SIGMOD 21]
26. [Adaptive Execution of Compiled Queries](https://15721.courses.cs.cmu.edu/spring2023/papers/09-compilation/kohn-icde2018.pdf) [ICDE 18]
27. [Access Path Selection in Main-Memory Optimized Data Systems: Should I Scan or Should I Probe?](https://15721.courses.cs.cmu.edu/spring2023/papers/06-execution/kester-sigmod17.pdf) [SIGMOD 17]
28. [Looking Ahead Makes Query Plans Robust](https://15799.courses.cs.cmu.edu/spring2025/papers/18-aqp/p889-zhu.pdf) [VLDB 17]
29. [How to Architect a Query Compiler](https://15721.courses.cs.cmu.edu/spring2023/papers/09-compilation/shaikhha-sigmod2016.pdf) [SIGMOD 16]
30. [Adaptive Query Processing in the Looking Glass](https://15799.courses.cs.cmu.edu/spring2025/papers/18-aqp/babu-cidr2015.pdf) [CIDR 15]
31. [Rethinking SIMD Vectorization for In-Memory Databases](https://15721.courses.cs.cmu.edu/spring2024/papers/06-vectorization/p1493-polychroniou.pdf) [SIGMOD 15]
32. [Efficient Processing of Window Functions in Analytical SQL Queries](https://www.vldb.org/pvldb/vol8/p1058-leis.pdf) [VLDB 15]
33. [Materialization Strategies in the Vertica Analytic Database: Lessons Learned](https://15721.courses.cs.cmu.edu/spring2023/papers/06-execution/shrinivas-icde2013.pdf) [ICDE 13]
34. [DSM vs. NSM: CPU performance tradeoffs in block-oriented query processing](https://dl.acm.org/doi/10.1145/1457150.1457160) [DaMoN 08]
35. [MonetDB/X100: Hyper-Pipelining Query Execution](https://www.cidrdb.org/cidr2005/papers/P19.pdf) [CIDR 05]

## Storage
1. [Eliminating the Hidden Cost of Zone Management in ZNS SSDs](https://www.vldb.org/pvldb/vol20/p270-bagashvili.pdf) [VLDB 27]
2. [ExpHash: Scaling KV-stores with the Explosive Growth of Memory Capacity via Schedulable Hash Table Expansion](https://www.vldb.org/pvldb/vol20/p367-liu.pdf) [VLDB 27]
3. [Colossus: An In-Memory Storage System Tailored for Lifelong User Behavior Sequences](https://www.vldb.org/pvldb/vol20/p692-zhao.pdf) [VLDB 27]
4. [Closing the Hole with OzoneKV: Supporting Multiple Writers in Embedded Key-Value Stores](https://www.vldb.org/pvldb/vol20/p734-zheng.pdf) [VLDB 27]
5. [Dual-Density: Trading Cycles for Memory in the Buffer Pool](https://www.vldb.org/pvldb/vol20/p748-laspias.pdf) [VLDB 27]
6. [On the Performance and Storage Implications of Key Schemes for Ethereum’s Merkle Patricia Trie](https://www.vldb.org/pvldb/vol20/p798-lee.pdf) [VLDB 27]
7. [G-CasDec: General Cascaded Decompression on GPUs]() [SIGMOD 27]
8. [SapphMap: A Differentially Oblivious Map for Enclaves]() [SIGMOD 27]
9. [Making Array-Based Translation Practical for Modern, High-Performance Buffer Management]() [SIGMOD 27]
10. [Cache Replacement in Direct-Access Cloud OLAP—An Experimental Comparison and Practical Guidance: [Experiments & Analysis]]() [SIGMOD 27]
11. [Machine-Generated Text Compression via Adaptive Template Mining]() [SIGMOD 27]
12. [Hemu: A Scalable In-Memory Key-Value Cache for Modern Storages]() [SIGMOD 27]
13. [F3: The Open-Source Data File Format for the Future](https://dl.acm.org/doi/pdf/10.1145/3749163) [SIGMOD 26]
14. [ArceKV: Towards Workload-driven LSM-compactions for Key-Value Store Under Dynamic Workloads](https://www.vldb.org/pvldb/vol19/p958-liu.pdf) [VLDB 26]
15. [Terark-DS: A High-Performance and Storage-Efficient Key-Value Separation Storage Engine on Disaggregated Storage](https://www.vldb.org/pvldb/vol19/p822-zhang.pdf) [VLDB 26]
16. [Boosting OLTP Performance with Per-Page Logging on NVDIMM](https://dl.acm.org/doi/pdf/10.1145/3709667) [SIGMOD 25]
17. [Data formats in analytical DBMSs: performance trade-offs and future directions](https://link.springer.com/article/10.1007/s00778-025-00911-1) [VLDBJ 25]
18. [Lance: Efficient Random Access in Columnar Storage through Adaptive Structural Encodings](https://arxiv.org/pdf/2504.15247) [arXiv 25]
19. [From FASTER to F2: Evolving Concurrent Key-Value Store Designs for Large Skewed Workloads](https://www.vldb.org/pvldb/vol18/p4910-kanellis.pdf) [[VLDB](https://github.com/microsoft/FASTER/tree/main/cc) 25]
20. [Skybridge: Bounded Staleness for Distributed Caches](https://www.usenix.org/system/files/osdi25-lyerly.pdf) [OSDI 25]
21. [An Empirical Evaluation of Columnar Storage Formats](https://www.vldb.org/pvldb/vol17/p148-zeng.pdf) [VLDB 24]
22. [Leco: Lightweight compression via learning serial correlations](https://dl.acm.org/doi/abs/10.1145/3639320) [SIGMOD 24]
23. [Apache Arrow DataFusion: A Fast, Embeddable, Modular Analytic Query Engine](https://dl.acm.org/doi/pdf/10.1145/3626246.3653368) [SIGMOD 24]
24. [NULLS! Revisiting Null Representation in Modern Columnar Formats](https://db.cs.cmu.edu/papers/2024/zeng-damon24.pdf) [DaMoN 24]
25. [Understanding the Performance Implications of the Design Principles in Storage-Disaggregated Databases](https://dl.acm.org/doi/pdf/10.1145/3654983) [SIGMOD 24]
26. [Structural Designs Meet Optimality: Exploring Optimized LSM-tree Structures in A Colossal Configuration Space](https://dl.acm.org/doi/pdf/10.1145/3654978) [SIGMOD 24]
27. [LavaStore: ByteDance’s Purpose-built, High-performance, Cost-effective Local Storage Engine for Cloud Services](https://www.vldb.org/pvldb/vol17/p3799-jiao.pdf) [VLDB 24]
28. [LeanStore: A High-Performance Storage Engine for NVMe SSDs](https://www.vldb.org/pvldb/vol17/p4536-leis.pdf) [VLDB 24]
29. [PALF: Replicated Write-Ahead Logging for Distributed Databases](https://www.vldb.org/pvldb/vol17/p3745-xu.pdf) [[VLDB](https://github.com/oceanbase/oceanbase/tree/develop/src/logservice/palf) 24]
30. [What Modern NVMe Storage Can Do, And How To Exploit It: High-Performance I/O for High-Performance Storage Engines](https://www.vldb.org/pvldb/vol16/p2090-haas.pdf) [VLDB 23]
31. [NVM: Is it Not Very Meaningful for Databases?](https://www.vldb.org/pvldb/vol16/p2444-koutsoukos.pdf) [VLDB 23]
### LSM-Tree
1. [Mind the Buffer: Dissecting the LSM-Buffer Design Space](https://www.vldb.org/pvldb/vol20/p784-chen.pdf) [VLDB 27]
2. [Entropy-based compaction for LSM-trees]() [SIGMOD 27]
3. [Don't Forget Range Delete! Enhancing LSM-based Key-Value Stores with More Compatible Lookups and Deletes]() [SIGMOD 27]
4. [Disco: A Compact Index for LSM-trees](https://dl.acm.org/doi/pdf/10.1145/3709683) [SIGMOD 25]
5. [Randomized Sketches for Quantile in LSM-tree based Store](https://dl.acm.org/doi/pdf/10.1145/3709717) [SIGMOD 25]
6. [Rethinking The Compaction Policies in LSM-trees](https://dl.acm.org/doi/10.1145/3725344) [SIGMOD 25]
7. [DFlush: DPU-Offloaded Flush for Disaggregated LSM-based Key-Value Stores](https://dl.acm.org/doi/10.1145/3725284) [SIGMOD 25]
8.  [Rethinking LSM-tree based Key-Value Stores: A Survey](https://arxiv.org/pdf/2507.09642) [arXiv 25]
9. [How to Grow an LSM-tree? Towards Bridging the Gap Between Theory and Practice](https://dl.acm.org/doi/pdf/10.1145/3725310) [SIGMOD 25]
10. [CaaS-LSM: Compaction-as-a-Service for LSM-based Key-Value Stores in Storage Disaggregated Infrastructure](https://qiaolin-yu.github.io/pubs/V2mod124-yu.pdf) [SIGMOD 24]
11. [Dissecting, Designing, and Optimizing LSM-based Data Stores](https://dl.acm.org/doi/pdf/10.1145/3514221.3522563) [SIGMOD 22 Tutorial]
12. [Magma: A High Data Density Storage Engine Used in Couchbase](https://www.vldb.org/pvldb/vol15/p3496-lakshman.pdf#page=1.23) [VLDB 22]

### Index
1. [Prune Early, Intersect Fast: PRISM, a Prefix-based Radix Integer Set with Morphing Nodes](https://www.vldb.org/pvldb/vol20/p53-riedl.pdf) [VLDB 27]
2. [Gisma: Giant-Step-Small-Step Indexing for Approximate Similarity Search in Graph Databases](https://www.vldb.org/pvldb/vol20/p177-gong.pdf) [VLDB 27]
3. [AITTI: Augmented Interval Tree for Temporal Indexing]() [SIGMOD 27]
4. [Tree+DAG: An Efficient Index for Resistance Distance Computation on Core-Periphery Graphs]() [SIGMOD 27]
5. [TIDY: Temporal Indexing for Die-Young Objects]() [SIGMOD 27]
6. [One-for-All: An Efficient Index for Preference-Optimal Path Queries over Multi-Cost Graphs]() [SIGMOD 27]
7. [In-memory Multidimensional Indexing Using the skd-tree](https://www.vldb.org/pvldb/vol20/p466-michalopoulos.pdf) [VLDB 27]
8. [CUBIT: Concurrent Updatable Bitmap Indexing](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf) [VLDB 25]
9. [B-Trees Are Back: Engineering Fast and Pageable Node Layouts](https://dl.acm.org/doi/pdf/10.1145/3709664) [SIGMOD 25]
10. [Parallel kd-tree with Batch Updates](https://dl.acm.org/doi/pdf/10.1145/3709712) [SIGMOD 25]
11. [Column Sketches: A Scan Accelerator for Rapid and Robust Predicate Evaluation](https://15721.courses.cs.cmu.edu/spring2023/papers/04-olapindexes/hentschel-sigmod18.pdf) [SIGMOD 18]
12. [The Adaptive Radix Tree: ARTful Indexing for Main-Memory Databases](https://db.in.tum.de/~leis/papers/ART.pdf) [ICDE 13]
13. [SQL Server Column Store Indexes](https://15721.courses.cs.cmu.edu/spring2023/papers/04-olapindexes/p1177-larson.pdf) [SIGMOD 11]

### Proxy, Transfer, and Loading
1. [Fast and Scalable Data Transfer Across Data Systems](https://dl.acm.org/doi/pdf/10.1145/3725294) [SIGMOD 25]
2. [Tigger: A Database Proxy That Bounces With User-Bypass](https://www.vldb.org/pvldb/vol16/p3335-butrovich.pdf) [[VLDB 23](https://github.com/mbutrovich/tigger)]
3. [ConnectorX: Accelerating Data Loading From Databases to Dataframes](https://15721.courses.cs.cmu.edu/spring2024/papers/12-networking/p2994-wang.pdf) [VLDB 22]

## Database Kernel
### Transactions

#### Concurrency Control

1. [PRDCC: PRedictive Deterministic Concurrency Control under High Contention]() [SIGMOD 27]
2. [Wait and See: A Delayed Transactions Partitioning Approach in Deterministic Database Systems for Better Performance](https://dl.acm.org/doi/pdf/10.1145/3725422) [SIGMOD 25]
3. [A Hybrid Approach to Integrating Deterministic and Non-deterministic Concurrency Control in Database Systems](https://www.vldb.org/pvldb/vol18/p1376-lu.pdf) [VLDB 25]
4. [VerIso: Verifiable Isolation Guarantees for Database Transactions](https://www.vldb.org/pvldb/vol18/p1362-ghasemirad.pdf#page=1.25) [VLDB 25]
5. [TxnSails: Achieving Serializable Transaction Scheduling with Self-Adaptive Isolation Level Selection](https://www.vldb.org/pvldb/vol18/p4227-lu.pdf) [[VLDB](https://github.com/dbiir/TxnSailsServer) 25]
6. [CCaas: Concurrency Control As a Service](https://github.com/iDC-NEU/CCaaS) [[VLDB](https://github.com/iDC-NEU/CCaaS) 25]
7. [OOCC: One-round Optimistic Concurrency Control for Read-Only Disaggregated Transactions](https://madsys.cs.tsinghua.edu.cn/publication/oocc-one-round-optimistic-concurrency-control-for-read-only-disaggregated-transactions/ICDE25-wu.pdf) [ICDE 25]
8. [OptiQL: Robust Optimistic Locking for Memory-Optimized Indexes](https://www2.cs.sfu.ca/~tzwang/optiql.pdf) [[SIGMOD](https://github.com/sfu-dis/optiql) 24]
9. [LCL: A Lock Chain Length-based Distributed Algorithm for Deadlock Detection and Resolution](https://ieeexplore.ieee.org/document/10184686) [ICDE 23]
10. [Strictly Serializable Timestamp Ordering by Avoiding the Timestamp-Inversion Pitfall](https://arxiv.org/abs/2305.14270) [OSDI 23]
11. [NCC: Natural Concurrency Control for Strictly Serializable Datastores by Avoiding the Timestamp-Inversion Pitfall](https://www.usenix.org/conference/osdi23/presentation/lu) [OSDI 23]
12. [Polaris: Enabling Transaction Priority in Optimistic Concurrency Control](https://dl.acm.org/doi/abs/10.1145/3588724) [SIGMOD 23]
13. [Opportunities for optimism in contended main-memory multicore transactions](https://link.springer.com/10.1007/s00778-021-00719-9) [VLDB 22]
14. [Polyjuice: High-Performance Transactions via Learned Concurrency Control](https://www.usenix.org/conference/osdi21/presentation/wang-jiachen) [OSDI 21]
15. [An evaluation of distributed concurrency control](https://dl.acm.org/doi/10.14778/3055540.3055548) [VLDB 17]
16. [CCaaLF: concurrency control as a learnable function](http://arxiv.org/abs/2503.10036) [preprint]
17. [Reasoning about weak isolation levels in separation logic](http://arxiv.org/abs/2501.14421) [preprint]

#### MVCC

1. [Enhancing Transaction Processing through Indirection Skipping](https://www.vldb.org/pvldb/vol18/p4104-otaki.pdf) [[VLDB](https://github.com/rotaki/LIPAH/tree/vldb2025) 25]
2. [MD-MVCC: Multi-version Concurrency Control for Schema Changes in Azure SQL Database](https://www.vldb.org/pvldb/vol18/p4791-antonopoulos.pdf) [VLDB 25]
3. [Motor: Enabling Multi-Versioning for Distributed Transactions on Disaggregated Memory](https://www.usenix.org/system/files/osdi24-zhang-ming.pdf) [OSDI 24]
4. [Massively Parallel Multi-Versioned Transaction Processing](https://www.usenix.org/system/files/osdi24-qian.pdf) [OSDI 24]
5. [Online Schema Evolution is (Almost) Free for Snapshot Databases](https://www.vldb.org/pvldb/vol16/p140-hu.pdf) [VLDB 23]
6. [Scalable and Robust Snapshot Isolation for High-Performance Storage Engines](https://www.vldb.org/pvldb/vol16/p1426-alhomssi.pdf) [VLDB 23]
7. [One-shot Garbage Collection for In-memory OLTP through Temporality-aware Version Storage](https://dl.acm.org/doi/pdf/10.1145/3588699) [SIGMOD 23]
8. [Verifying vMVCC, a high-performance database using multi-version concurrency control](https://www.usenix.org/system/files/osdi23-chang.pdf) [OSDI 23]
9. [Diva: Making MVCC Systems HTAP-Friendly](https://dl.acm.org/doi/pdf/10.1145/3514221.3526135) [SIGMOD 22]
10. [Memory-Optimized Multi-Version Concurrency Control for Disk-Based Database Systems](https://db.in.tum.de/~freitag/papers/p2797-freitag.pdf) [VLDB 22]
11. [Unifying Timestamp with Transaction Ordering for MVCC with Decentralized Scalar Timestamp](https://www.usenix.org/conference/nsdi21/presentation/wei) [NSDI 21]
12. [Rethink the Scan in MVCC Databases](https://dl.acm.org/doi/pdf/10.1145/3448016.3452783) [SIGMOD 21]
13. [Accelerating Analytical Processing in MVCC using Fine-Granular High-Frequency Virtual Snapshotting](https://bigdata.uni-saarland.de/publications/AnKer_SIGMOD2018.pdf) [SIGMOD 18]
14. [An Empirical Evaluation of In-Memory Multi-Version Concurrency Control](https://www.vldb.org/pvldb/vol10/p781-Wu.pdf) [VLDB 17]
15. [Rethinking serializable multiversion concurrency control](https://browse.arxiv.org/pdf/1412.2324.pdf) [VLDB 15]
16. [Scalable Garbage Collection for In-Memory MVCC Systems](https://users.cs.utah.edu/~pandey/courses/cs6530/fall22/papers/mvcc/p128-bottcher.pdf) [VLDB 13]

#### Survey

1. [CacheServer: Disaggregated Caching for Cloud Databases]() [SIGMOD 27]
2. [Nemo: Efficient Caching with Index Pushdown for Disaggregated OLTP Databases]() [SIGMOD 27]
3. [Understanding and Optimizing Database Pushdown on Disaggregated Storage](https://dl.acm.org/doi/pdf/10.1145/3779212.3790243) [ASPLOS 26]
4. [Lakebase: Serverless Postgres over Open Lake Storage](https://www.vldb.org/pvldb/vol19/p4385-pandis.pdf) [VLDB 26]
5. [Rapid Data Ingestion through DB-OS Co-design](https://dl.acm.org/doi/pdf/10.1145/3709718) [SIGMOD 25]
6. [Practical DB-OS Co-Design with Privileged Kernel Bypass](https://dl.acm.org/doi/pdf/10.1145/3709714) [SIGMOD 25]
7. [GPU Database Systems Characterization and Optimization](https://www.vldb.org/pvldb/vol17/p441-cao.pdf) [[VLDB 24](https://github.com/jiashenC/gpudb-char-and-opt)]
8. [The Art of Latency Hiding in Modern Database Engines](https://www.vldb.org/pvldb/vol17/p577-huang.pdf) [[VLDB 24](https://github.com/sfu-dis/mosaicdb)]
9. [A survey on transactional stream processing](https://link.springer.com/article/10.1007/s00778-023-00814-z) [VLDBJ 23]
10. [Disaggregated Database Systems](https://www.cs.purdue.edu/homes/csjgwang/pubs/SIGMOD23_Tutorial_DisaggregatedDB.pdf) [VLDB 23 Tutorial]
11. [Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf) [CIDR 21]

### Optimization
1. [Should Your Database Systems Use Hardware-Assisted Memory Safety Extensions in Production?: [Experiments & Analysis]]() [SIGMOD 27]
2. [Techniques and Efficiencies from Building a Real-Time DBMS](https://www.vldb.org/pvldb/vol16/p3676-srinivasan.pdf) [VLDB 23]
### Survey
1. [Anarchy in the Database: A Survey and Evaluation of Database Management System Extensibility](https://www.vldb.org/pvldb/vol18/p1962-kim.pdf) [VLDB 25]
2. [OLTP Through the Looking Glass 16 Years Later: Communication is the New Bottleneck](https://vldb.org/cidrdb/papers/2025/p17-zhou.pdf) [CIDR 25]
3. [Survivorship Bias in Industrial Database Workloads](https://mail.vldb.org/cidrdb/papers/2026/p22-marcus.pdf) [VLDB 25]
4. [What Goes Around Comes Around... And Around...](https://db.cs.cmu.edu/papers/2024/whatgoesaround-sigmodrec2024.pdf) [SIGMOD 24]
5. [Cloud-Native Database Systems and Unikernels: Reimagining OS Abstractions for Modern Hardware](https://www.vldb.org/pvldb/vol17/p2115-leis.pdf) [VLDB 24]

## Testing

### Functional Bug
#### Logical Bug
1. [Distribution-Aware Distributed Database Testing](https://www.vldb.org/pvldb/vol20/p163-zhou.pdf) [VLDB 27]
2. [OraclePlate: Detecting Logic Bugs in DBMSs via Cascaded Rewriting-Based Test Oracle Composition]() [SIGMOD 27]
3. [Anomaly Pattern-guided Transaction Bug Testing in Relational Databases](https://arxiv.org/pdf/2511.17377) [SIGMOD 26]
4. [Automated Discovery of Test Oracles for Database Management Systems Using LLMs](https://arxiv.org/pdf/2510.06663) [arXiv 26]
5. [Understanding Query Optimization Bugs in Graph Database Systems](https://dl.acm.org/doi/pdf/10.1145/3779212.3790244) [ASPLOS 26]
6. [BugForge: Constructing and Utilizing DBMS Bug Repository to Enhance DBMS Testing](https://arxiv.org/pdf/2604.03024) [arXiv 26]
7. [Understanding and Detecting SQL Function Bugs](http://wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/soft_eurosys25.pdf) [EuroSys 25]
8. [Understanding and Reusing Test Suites Across Database Systems](https://arxiv.org/pdf/2410.21731) [SIGMOD 25]
9. [THANOS: DBMS Bug Detection via Storage Engine Rotation Based Differential Testing](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/Thanos_ICSE25.pdf) [ICSE 25]
10. [Semantic Conformance Testing of Relational DBMS](https://dl.acm.org/doi/pdf/10.14778/3712221.3712247) [VLDB 25]
11. [Finding Logic Bugs in Spatial Database Engines via Affine Equivalent Input](https://www.arxiv.org/pdf/2410.12496) [SIGMOD 25]
12. [Constant Optimization Driven Database System Testing](https://dl.acm.org/doi/pdf/10.1145/3709674) [SIGMOD 25]
13. [Blackbox Fuzzing of Distributed Systems with Multi-Dimensional Inputs and Symmetry-Based Feedback Pruning](https://jzuming.github.io/paper/ndss25-zou.pdf) [NDSS 25]
14. [Finding Logic Bugs in Graph-processing Systems via Graph-cutting](https://dl.acm.org/doi/pdf/10.1145/3725300) [SIGMOD 25]
15. [Model Checking Guided Incremental Testing for Distributed Systems](https://dl.acm.org/doi/pdf/10.1145/3728883) [ISSTA 25]
16. [Scaling Automated Database System Testing](https://arxiv.org/pdf/2503.21424) [arXiv 25]
17. [Testing Database Systems with Large Language Model Synthesized Fragments](https://arxiv.org/pdf/2505.02012) [arXiv 25]
18. [Detecting Schema-Related Logic Bugs in Relational DBMSs via Equivalent Database Construction](https://wsdou.github.io/papers/2025-vldb-ddlcheck.pdf) [VLDB 25]
19. [Simple Testing Can Expose Most Critical Transaction Bugs: Understanding and Detecting Write-Specific Serializability Violations in Database Systems](https://wsdou.github.io/papers/2025-vldb-writecheck.pdf) [VLDB 25]
20. [Detecting Isolation Anomalies in Relational DBMSs](https://wsdou.github.io/papers/2025-issta-isorel.pdf) [ISSTA 25]
21. [Vbox: Efficient Black-Box Serializability Verification](https://arxiv.org/pdf/2503.05163) [arXiv 25]
22. [Fucci: Database Transaction Fuzzing via Random Conflict Construction and Multilevel Constraint Solving](https://www.vldb.org/pvldb/vol18/p1879-li.pdf) [VLDB 25]
23. [DDLUMOS: Understanding and Detecting Atomic DDL Bugs in DBMSs](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/atomic_ddl_ATC25.pdf) [ATC 25]
24. [Detecting Logic Bugs in DBMSs via Equivalent Data Construction](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/edc_sigmod25.pdf) [SIGMOD 25]
25. [SRS: Detecting Logic Bugs of Join Implementation in DBMSs via Set Relation Synthesis](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/srs_sigmod25.pdf#page=13.79) [SIGMOD 25]
26. [ARG: Testing Query Rewriters via Abstract Rule Guided Fuzzing](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/arg_ase25.pdf) [ASE 25]
27. [Detecting Metadata-Related Logic Bugs in Database Systems via Raw Database Construction](https://www.vldb.org/pvldb/vol17/p1884-song.pdf) [VLDB 24]
28. [CONI: Detecting Database Connector Bugs via State-Aware Test Case Generation](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/coni_ICSE25.pdf) [ICSE 24]
29. [WINGFUZZ: Implementing Continuous Fuzzing for DBMSs](https://www.usenix.org/system/files/atc24-liang.pdf) [ATC 24]
30. [Keep It Simple: Testing Databases via Differential Query Plans](https://bajinsheng.github.io/assets/pdf/dqp_sigmod24.pdf) [SIGMOD 24]
31. [DBStorm: Generating Various Effective Workloads for Testing Isolation Levels](https://dl.acm.org/doi/10.1145/3650212.3680318) [ISSTA 24]
32. [SQLaser: Detecting DBMS Logic Bugs with Clause-Guided Fuzzing](https://arxiv.org/pdf/2407.04294) [arXiv 24]
33. [Detecting Logic Bugs in Database Engines via Equivalent Expression Transformation](https://www.usenix.org/system/files/osdi24-jiang.pdf) [ATC 24]
34. [Testing Database Engines via Query Plan Guidance](https://dl.acm.org/doi/10.1109/ICSE48619.2023.00174) [ICSE 23]
35. [GDsmith: Detecting Bugs in Cypher Graph Database Engines](https://taoxiease.github.io/publications/issta23-gdsmith.pdf) [ISSTA 23]
36. [Snowcat: Efficient Kernel Concurrency Testing using a Learned Coverage Predictor](https://dl.acm.org/doi/pdf/10.1145/3600006.3613148) [SOSP 23]
37. [Detecting Isolation Bugs via Transaction Oracle Construction](https://wsdou.github.io/papers/2023-icse-troc.pdf) [ICSE 23]
38. [Detecting Logic Bugs of Join Optimizations in DBMS](https://dl.acm.org/doi/pdf/10.1145/3588909) [SIGMOD 23 Best Paper]
39. [Fonte: Finding Bug Inducing Commits from Failures](https://dl.acm.org/doi/pdf/10.1109/ICSE48619.2023.00059) [ICSE 23]
40. [Finding Bugs in Database Systems via Query Partitioning](https://dl.acm.org/doi/pdf/10.1145/3428279) [OOPSLA 20]
41. [Detecting Optimization Bugs in Database Engines via Non-Optimizing Reference Engine Construction](https://arxiv.org/pdf/2007.08292) [FSE 20]
42. [Search-Based Test Data Generation for SQL Queries](https://dl.acm.org/doi/10.1145/3180155.3180202) [ICSE 18]
43. [Plume: Efficient and Complete Black-Box Checking of Weak Isolation Levels](https://dl.acm.org/doi/pdf/10.1145/3689742) [OOPSLA2 2024]

#### Crash Bug
1. [DepState: Detecting Synchronization Failure Bugs in Distributed Database Management Systems](https://dl.acm.org/doi/10.1145/3728965) [ISSTA 25]
2. [Fawkes: Finding Data Durability Bugs in DBMSs via Recovered Data State Verification](https://dl.acm.org/doi/pdf/10.1145/3731569.3764841) [SOSP 25]
3. [Sedar: Obtaining High-Quality Seeds for DBMS Fuzzing via Cross-DBMS SQL Transfer](https://dl.acm.org/doi/abs/10.1145/3597503.3639210) [ICSE 24]
4. [Sequence-Oriented DBMS Fuzzing](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10184875) [ICDE 23]
5. [DynSQL: Stateful Fuzzing for Database Management Systems with Complex and Valid SQL Query Generation](https://www.usenix.org/system/files/usenixsecurity23-jiang-zu-ming.pdf) [ATC 23]

### Performance Bug
1.  [Finding Missed Optimizations in DBMSs through Unbalanced Short-Circuit Query Construction](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_26/SCor_ready.pdf) [SIGMOD 26]
2.  [PUPPY: Finding Performance Degradation Bugs in DBMSs via Limited-Optimization Plan Construction](http://www.wingtecher.com/themes/WingTecherResearch/assets/papers/paper_from_25/Puppy_ICSE25.pdf) [ICSE 25]
3.  [Hulk: Exploring Data-Sensitive Performance Anomalies in DBMSs via Data-Driven Analysis](https://dl.acm.org/doi/pdf/10.1145/3728973) [ISSTA 25]
4.  [CERT: Finding Performance Issues in Database Systems Through the Lens of Cardinality Estimation](https://arxiv.org/pdf/2306.00355) [ICSE 24]
5. [APOLLO: automatic detection and diagnosis of performance regressions in database systems](https://dl.acm.org/doi/pdf/10.14778/3357377.3357382) [VLDB 19]

### Survey
1. [Survey on Database Management System Fuzzing Techniques](https://jos.org.cn/jos/article/pdf/7048) [Journal of Software 24]
2. [A Comprehensive Survey on Database Management System Fuzzing: Techniques, Taxonomy and Experimental Comparison](https://arxiv.org/pdf/2311.06728) [arXiv 23]
3. [10 Years of research on debugging concurrent and multicore software: a systematic mapping study](http://link.springer.com/10.1007/s11219-015-9301-7) [Software Quality Journal 17]
### Testing Tools
1. [Fault Localization via Fine-tuning Large Language Models with Mutation Generated Stack Traces](https://arxiv.org/pdf/2501.18005) [arXiv 25]
2. [Enhancing Static Analysis for Practical Bug Detection: An LLM-Integrated Approach](https://dl.acm.org/doi/pdf/10.1145/3649828) [PACMPL 24]
3. [SQLess: Dialect-Agnostic SQL Query Simplification](https://dl.acm.org/doi/pdf/10.1145/3650212.3680317) [ISSTA 24]
### Root Cause Analysis
1. [Substructure-aware Log Anomaly Detection](https://www.vldb.org/pvldb/vol18/p213-tang.pdf) [VLDB 25]
2. [From Logs to Causal Inference: Diagnosing Large Systems](https://www.vldb.org/pvldb/vol18/p158-markakis.pdf) [VLDB 25]
3. [RCRank: Multimodal Ranking of Root Causes of Slow Queries in Cloud Database Systems](https://www.vldb.org/pvldb/vol18/p1169-ouyang.pdf) [VLDB 25]
4. [OpDiag: Unveiling Database Performance Anomalies through Query Operator Attribution](https://github.com/hjhhsy120/opdiag) [TKDE 25]
5. [DBPecker: A Graph-Based Compound Anomaly Diagnosis System for Distributed RDBMSs](https://www.vldb.org/pvldb/vol18/p5383-wu.pdf) [VLDB 25]
6. [Efficient Reproduction of Fault-Induced Failures in Distributed Systems with Feedback-Driven Fault Injection](https://doi.org/10.1145/3694715.3695979) [[SOSP](https://github.com/OrderLab/Anduril) 24]
7. [BALANCE: Bayesian Linear Attribution for Root Cause Localization](http://arxiv.org/abs/2301.13572) [SIGMOD 23]
8. [Relational Debugging --- Pinpointing Root Causes of Performance Problems](https://www.usenix.org/system/files/osdi23-ren.pdf) [[OSDI](https://gitlab.dsrg.utoronto.ca/dsrg/perspect) 23]
9. [Effective fault localization and context‐aware debugging for concurrent programs](https://onlinelibrary.wiley.com/doi/10.1002/stvr.1797) [Softw Test Verif Reliab 22]
10. [Fault Localization with Code Coverage Representation Learning](https://dl.acm.org/doi/10.1109/ICSE43902.2021.00067) [ICSE 21]
11. [How are distributed bugs diagnosed and fixed through system logs?](https://linkinghub.elsevier.com/retrieve/pii/S0950584919302496) [Information and Software Technology 20]
12. [Towards Effective Bug Triage with Software Data Reduction Techniques](https://ieeexplore.ieee.org/document/6815966/) [TKDE 15]
### Result Replay
1. [DoppelGanger++: Towards Fast Dependency Graph Generation for Database Replay](https://dl.acm.org/doi/pdf/10.1145/3639322) [SIGMOD 24]
2. [Fast Parallel Recovery for Transactional Stream Processing on Multicores](https://ieeexplore.ieee.org/document/10597762/) [ICDE 24]

### Concurrency & Isolation Testing

1. [Addressing Test Flakiness: Practical Approaches in a Database-Reliant Industrial System](https://carolin-brandt.de/publications/vegelien-icseseip26.pdf) [ICSE 26]
2. [On the Flakiness of LLM-Generated Tests for Industrial and Open-Source Database Management Systems](https://arxiv.org/pdf/2601.08998) [ICSE 26]
3. [Boosting End-to-End Database Isolation Checking via Mini-Transactions](https://www.arxiv.org/abs/2504.02344) [ICDE 25]
4. [Fast Verification of Strong Database Isolation](https://doi.org/10.14778/3785297.3785300) [[VLDB](https://github.com/CzxingcHen/VeriStrong) 25]
5. [Online Timestamp-based Transactional Isolation Checking of Database Systems](https://arxiv.org/abs/2504.01477) [ICDE 25]
6. [IsoVista: Black-box Checking Database Isolation Guarantees](https://www.vldb.org/pvldb/vol17/p4325-liu.pdf) [[VLDB](https://github.com/hengxin/IsoVista) 24]
7. [Detecting Transactional Bugs in Database Engines via Graph-Based Oracle Construction](https://www.usenix.org/system/files/osdi23-jiang.pdf) [[OSDI](https://github.com/JZuming/TxCheck) 23]
8. [Leopard: A Black-Box Approach for Efficiently Verifying Various Isolation Levels](https://ieeexplore.ieee.org/abstract/document/10184872) [ICDE 23]
9. [Viper: A Fast Snapshot Isolation Checker](https://dl.acm.org/doi/10.1145/3552326.3567492) [EuroSys 23]
10. [Coo: Consistency Check for Transactional Databases](http://arxiv.org/abs/2206.14602) [arXiv 22]
11. [Differentially testing database transactions for fun and profit](http://tcse.cn/~wsdou/papers/2022-issta-grand.pdf) [[ISSTA](https://github.com/tcse-iscas/Grand) 22]

### SQL Correctness Testing

1. [Detecting Join Bugs in Database Engines via Join Implication Reasoning](https://nus-test.github.io/publication/2026-sigmod-join-bugs/) [SIGMOD 26]
2. [EPSC: Testing Database Management Systems via Equivalent Prepared Statement Construction](http://www.wingtecher.com/blog/post/news-20260320) [SIGMOD 26]
3. [Dialect-Agnostic SQL Parsing via LLM-Based Segmentation](https://arxiv.org/abs/2603.16155) [SIGMOD 26]
4. [QTRAN: Extending Metamorphic-Oracle based Logical Bug Detection Techniques for Multiple-DBMS Dialect Support](https://conf.researchr.org/details/issta-2025/issta-2025-papers/33/QTRAN-Extending-Metamorphic-Oracle-based-Logical-Bug-Detection-Techniques-for-Multip) [ISSTA 25]
5. [Finding Logic Bugs in Spatial Database Engines via Affine Equivalent Inputs](https://nus-test.github.io/publication/2025-sigmod-aei/) [SIGMOD 25]
6. [PINOLO: Detecting Logical Bugs in Database Management Systems with Approximate Query Synthesis](https://www.usenix.org/system/files/atc23-hao.pdf) [ATC 23]
7. [Griffin: Grammar-Free DBMS Fuzzing](https://dl.acm.org/doi/abs/10.1145/3551349.3560431) [ASE 22]
8. [Repairing serializability bugs in distributed database programs via automated schema refactoring](http://arxiv.org/abs/2103.05573) [PLDI 21]
9. [Testing Database Engines via Pivoted Query Synthesis](https://www.usenix.org/system/files/osdi20-rigger.pdf) [[OSDI](https://www.usenix.org/conference/osdi20/presentation/rigger) 20]
10. [Semantic fuzzing with zest](https://dl.acm.org/doi/10.1145/3293882.3330576) [ISSTA 19]
### Non-Relational DBMS Testing

1. [VDBFuzz: Understanding and Detecting Crash Bugs in Vector Database Management Systems](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/97/VDBFuzz-Understanding-and-Detecting-Crash-Bugs-in-Vector-Database-Management-Systems) [ICSE 26]
2. [Dinkel: State-Aware and Granular Framework for Validating Graph Databases](https://arxiv.org/abs/2408.07525) [VLDB 26]
3. [ACME: Automated Clause Mapping Engine for Testing Emerging Database Systems](https://conf.researchr.org/details/fse-2026/fse-2026-research-papers/105/ACME-Automated-Clause-Mapping-Engine-for-Testing-Emerging-Database-Systems) [FSE 26]
4. [Unicorn: detect runtime errors in time-series databases with hybrid input synthesis](https://dl.acm.org/doi/10.1145/3533767.3534364) [ISSTA 23]

### Bug Reproduction

1. [Pisco: An Isolation Bug Case Reduction and Deduplication Framework](https://pure.ecnu.edu.cn/zh/publications/pisco-an-isolation-bug-case-reduction-and-deduplication-framework/) [VLDB 26]
2. [When Amnesia Strikes: Understanding and Reproducing Data Loss Bugs with Fault Injection](https://dl.acm.org/doi/10.14778/3681954.3681980) [[VLDB](https://github.com/dsrhaslab/lazyfs) 24]
3. [R^3: Record-Replay-Retroaction for Database-Backed Applications](https://www.vldb.org/pvldb/vol16/p3085-li.pdf) [VLDB 23]
4. [LEAN: simplifying concurrency bug reproduction via replay-supported execution reduction](https://dl.acm.org/doi/10.1145/2398857.2384649) [OOPSLA 12]

### Non-DBMS System Testing

1. [Understanding and Detecting Fail-Slow Hardware Failure Bugs in Cloud Systems](https://www.usenix.org/system/files/atc25-dong.pdf) [ATC 25]
2. [Ozz: identifying kernel out-of-order concurrency bugs with In-vivo memory access reordering](https://gts3.org/assets/papers/2024/jeong:ozz.pdf) [[SOSP](https://github.com/casys-kaist/ozz) 24]
3. [Robust and Transferable Log-based Anomaly Detection](http://arxiv.org/abs/2102.11570) [SIGMOD 23]
4. [Greybox Fuzzing of Distributed Systems](https://dl.acm.org/doi/10.1145/3576915.3623097) [CCS 23]
5. [Adaptive Performance Anomaly Detection for Online Service Systems via Pattern Sketching](http://arxiv.org/abs/2201.02944) [ICSE 22]
6. [Demystifying and Checking Silent Semantic Violations in Large Distributed Systems](https://www.usenix.org/system/files/osdi22-lou-demystifying.pdf) [OSDI 22]
7. [Automatic Reliability Testing for Cluster Management Controllers](https://www.usenix.org/system/files/osdi22-sun.pdf) [OSDI 22]
8. [Sound and Efficient Concurrency Bug Prediction](https://dl.acm.org/doi/10.1145/3468264.3468549) [ESEC/FSE 21]
9. [Krace: Data Race Fuzzing for Kernel File Systems](https://ieeexplore.ieee.org/document/9152693/) [SP 20]
10. [An Analysis of Network-Partitioning Failures in Cloud Systems](https://www.usenix.org/conference/osdi18/presentation/alquraan) [OSDI 18]
11. [Why Is Random Testing Effective for Partition Tolerance Bugs?](https://dl.acm.org/doi/10.1145/3158134) [POPL 17]
12. [Race Directed Random Testing of Concurrent Programs](https://dl.acm.org/doi/10.1145/1375581.1375584) [PLDI 08]
## Benchmarking
### Survey
1. [Surprise Benchmarking: The Why, What, and How](https://dl.acm.org/doi/pdf/10.1145/3662165.3662763) [DBTest 24]

### AI
1. [TPCx-AI - An Industry Standard Benchmark for Artificial Intelligence and Machine Learning Systems](https://dl.acm.org/doi/pdf/10.14778/3611540.3611554) [VLDB 23]

### OLTP
1. [Transaction Order Under Attack: Benchmarking MEV in DAG-based BFT Consensus Protocols: [Experiments & Analysis]]() [SIGMOD 27]
2. [Dike: A Benchmark Suite for Distributed Transactional Databases](https://dl.acm.org/doi/pdf/10.1145/3555041.3589710) [SIGMOD 23]
3. [DBPA: A Benchmark for Transactional Database Performance Anomalies](https://dl.acm.org/doi/pdf/10.1145/3588926) [SIGMOD 23]
### OLAP
1. [Introducing Skew into the TPC-H Benchmark]() [21]
2. [Why You Should Run TPC-DS: A Workload Analysis](https://www.vldb.org/conf/2007/papers/industrial/p1138-poess.pdf) [VLDB 07]
3. [The Making of TPC-DS](https://vldb.org/conf/2006/p1049-othayoth.pdf) [VLDB 06]
4. [Generating Thousands of Benchmark Queries in Seconds](https://www.vldb.org/archives/website/2004/protected/eProceedings/contents/pdf/IND2P3.PDF) [VLDB 04]
5. [TPC-DS, Taking Decision Support Benchmarking to the Next Level](https://dl.acm.org/doi/abs/10.1145/564691.564759) [SIGMOD 02]
### HTAP
1. [How Good is My HTAP System?](https://dl.acm.org/doi/pdf/10.1145/3514221.3526148) [SIGMOD 22] [![](https://img.shields.io/github/stars/UWHustle/HATtrick?style=social&label=Code+Stars)](https://github.com/UWHustle/HATtrick)
2. [OLxPBench: Real-time, Semantically Consistent, and Domain-specific are Essential in Benchmarking, Designing, and Implementing HTAP Systems](https://ieeexplore.ieee.org/document/9835647) [ICDE 22]

### Cloud
1. [Redbench: Workload Synthesis From Cloud Traces](https://arxiv.org/pdf/2511.13059) [VLDB 26]
2. [ResQ: Realistic Performance-Aware Query Generation](https://arxiv.org/pdf/2602.02999) [arXiv 26]
3. [PBench: Workload Synthesizer with Real Statistics for Cloud Analytics Benchmarking](https://www.arxiv.org/abs/2506.16379) [VLDB 25]
4. [CloudyBench: A Testbed for A Comprehensive Evaluation of Cloud-Native Databases](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/ICDE25-CloudyBench.pdf) [ICDE 25]
5. [Cloud Analytics Benchmark](https://www.vldb.org/pvldb/vol16/p1413-renen.pdf) [VLDB 23]

### Others
1. [InferQ: A Database-Oriented Benchmark for Quantum Circuits Simulation: [Experiments & Analysis]]() [SIGMOD 27]
2. [Benchmarking Robust Aggregation in Gradient Data Marketplaces: [Experiments & Analysis]]() [SIGMOD 27]
3. [The LDBC Financial Benchmark: Transaction Workload](https://www.vldb.org/pvldb/vol18/p3007-qi.pdf) [VLDB 25]
4. [Why TPC Is Not Enough: An Analysis of the Amazon Redshift Fleet](https://assets.amazon.science/24/3b/04b31ef64c83acf98fe3fdca9107/why-tpc-is-not-enough-an-analysis-of-the-amazon-redshift-fleet.pdf) [VLDB 24]
5. [LST-Meter: Benchmarking Log-Structured Tables in the Cloud](https://arxiv.org/pdf/2305.01120.pdf) [SIGMOD 24]
6. [DB-MAGS: Multi-Anomaly Data Generation System for Transactional Databases](https://www.vldb.org/pvldb/vol17/p4497-shen.pdf) [[VLDB](https://github.com/qifeng1128/DB-MAGS) 24]
7. [MMDBench: A Benchmark for Hybrid Query in Multimodal Database](https://bluejoe2008.github.io/pub/MMDBench__A_Benchmark_for_Hybrid_Query_in_Multimodal_Database.pdf) [24]
8. [M2Bench: A Database Benchmark for Multi-Model Analytic Workloads](https://www.vldb.org/pvldb/vol16/p747-moon.pdf) [VLDB 23]
9. [Pollock: A Data Loading Benchmark](https://www.vldb.org/pvldb/vol16/p1870-vitagliano.pdf) [VLDB 23]
10. [VeriBench: Analyzing the Performance of Database Systems with Verifiability](https://www.vldb.org/pvldb/vol16/p2145-ooi.pdf) [VLDB 23]
11. [TSM-Bench: Benchmarking Time Series Database Systems for Monitoring Applications](https://www.vldb.org/pvldb/vol16/p3363-khelifati.pdf) [VLDB 23]
12. [CDSBen: Benchmarking the Performance of Storage Services in Cloud-native Database System at ByteDance](https://www.vldb.org/pvldb/vol16/p3584-tang.pdf) [VLDB 23]
13.  [FEBench: A Benchmark for Real-Time Relational Data Feature Extraction](https://www.vldb.org/pvldb/vol16/p3597-lu.pdf) [VLDB 23]
14.  [ScienceBenchmark: A Complex Real-World Benchmark for Evaluating Natural Language to SQL Systems](https://www.vldb.org/pvldb/vol17/p685-stockinger.pdf) [VLDB 23] [![](https://img.shields.io/github/stars/yizhang-unifr/nl-ql-data-augmentation?style=social&label=Code+Stars)](https://github.com/yizhang-unifr/nl-ql-data-augmentation)
15. [MMSBench-Net: Scenario-Based Evaluation of Multi-Model Database Systems](https://gvdb23.informatik.uni-stuttgart.de/wp-content/uploads/2023/06/GvDB2023_Lengweiler.pdf) [23]
16. [A study of database performance sensitivity to experiment settings](https://dl.acm.org/doi/10.14778/3523210.3523221) [VLDB 22]
17. [Scientific benchmarking of parallel computing systems: twelve ways to tell the masses when reporting performance results](https://dl.acm.org/doi/10.1145/2807591.2807644) [SC 15]
## Data Management

### Query-Aware Database Generation
1. [A Query-Aware Enormous Database Generator For System Performance Evaluation](https://dl.acm.org/doi/pdf/10.1145/3722212.3725076) [SIGMOD 25]
2. [Mirage: Generating Enormous Databases for Complex Workloads](https://www.computer.org/csdl/proceedings-article/icde/2024/171500d989/1YOtBpuCaTS) [ICDE 24]
3. [Query Aware Database Generation for Match Operators](https://link.springer.com/chapter/10.1007/978-981-97-5552-3_18) [DASFAA 24]
4. [Controllable Tabular Data Synthesis Using Diffusion Models](https://dl.acm.org/doi/pdf/10.1145/3639283#page=1.57) [SIGMOD 24]
5. [Projection-Compliant Database Generation](https://www.vldb.org/pvldb/vol15/p998-sanghi.pdf) [VLDB 22]
6. [SAM: Database Generation from Query Workloads with Supervised Autoregressive Models](https://dl.acm.org/doi/pdf/10.1145/3514221.3526168) [SIGMOD 22] [![](https://img.shields.io/github/stars/Jamesyang2333/SAM?style=social&label=Code+Stars)](https://github.com/Jamesyang2333/SAM)
7. [Synthesizing Linked Data Under Cardinality and Integrity Constraints](https://dl.acm.org/doi/pdf/10.1145/3448016.3457242) [SIGMOD 21]
8. [Scalable and Dynamic Regeneration of Big Data Volumes](https://openproceedings.org/2018/conf/edbt/paper-114.pdf) [EDBT 18]
9. [Touchstone: Generating Enormous Query-Aware Test Databases](https://www.usenix.org/system/files/conference/atc18/atc18-li-yuming.pdf) [OSDI 18]
10. [MyBenchmark: generating databases for query workloads](https://link.springer.com/article/10.1007/s00778-014-0354-1) [VLDB 14]
11. [Data Generation using Declarative Constraints](https://dl.acm.org/doi/pdf/10.1145/1989323.1989395) [SIGMOD 11]
12. [Generating Databases for Query Workloads](https://dl.acm.org/doi/pdf/10.14778/1920841.1920950) [VLDB 10]
13.  [Generating Targeted Queries for Database Testing](https://dl.acm.org/doi/pdf/10.1145/1376616.1376668) [SIGMOD 08]
14.  [QAGen: Generating Query-Aware Test Databases](https://cs.uwaterloo.ca/~tozsu/publications/other/sigmod07-final.pdf) [SIGMOD 07]

#### Privacy
1. [Privacy-Enhanced Database Synthesis for Benchmark Publishing](https://www.vldb.org/pvldb/vol18/p413-zheng.pdf) [VLDB 25]
2. [PrivLava: Synthesizing Relational Data with Foreign Keys under Differential Privacy](https://dl.acm.org/doi/pdf/10.1145/3589287) [SIGMOD 23]
3. [PrivSyn: Differentially Private Data Synthesis](https://www.usenix.org/system/files/sec21-zhang-zhikun.pdf) [ATC 21]
4.  [Data Synthesis via Differentially Private Markov Random Fields](https://dl.acm.org/doi/pdf/10.14778/3476249.3476272#page=9.47) [VLDB 21]

#### Survey
1. [Synthetic Data Generation for Enterprise DBMS](https://dsl.cds.iisc.ac.in/publications/conference/ICDE_DataGen_Tutorial.pdf) [ICDE 23]

### Data Preparation and Integration

1. [Towards Data-Centric Counterfactual Analysis](https://www.vldb.org/pvldb/vol20/p849-bern.pdf) [VLDB 27]
2. [From Global Search to Local Lookup: Scalable Knowledge Base Completion via Differentiable Guarded Logic]() [SIGMOD 27]
3. [Taxonomy Maintenance In The Wild Over Evolving Scholarly Data: Reliability, Efficiency, and Cost-Effectiveness]() [SIGMOD 27]
4. [Scholarly Data Taxonomy Management: From Faithful Paper-Review Assignment to Scalable Panel Expansion]() [SIGMOD 27]
5. [A Two-Way Street: On Jointly Repairing Positions and Attributes in Trajectory Data]() [SIGMOD 27]
6. [Product Costing in Data Pipelines]() [SIGMOD 27]
7. [TrustTrade: Privacy-Aware Brokerless Data Trading]() [SIGMOD 27]
8. [LLM for Data Management](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/p2031-li-vldb2024.pdf) [VLDB 24]
### Data Mining and Applications

1. [Adaptive Sequential Recommendation under Uncertain Scores](https://www.vldb.org/pvldb/vol20/p312-scharf.pdf) [VLDB 27]
2. [Rethinking Multi-View Fusion for Urban Representation Learning](https://www.vldb.org/pvldb/vol20/p871-yang.pdf) [VLDB 27]
3. [Approximating Contribution in Misinformation Mitigation]() [SIGMOD 27]
4. [Efficient Swing Computation for Retrieval in Large-Scale Recommender Systems]() [SIGMOD 27]
5. [UnifiedLC: A Unified Data-Centric Framework for Imbalanced Lands Classification [Data-Intensive & Data Science Application]]() [SIGMOD 27]

## Related Paper Lists

### [AI4DB](https://github.com/Wind-Gone/Ai4DB-Paper)

### [Industry](https://github.com/Wind-Gone/DBGiant-Industry-Paper)

## Star History

<a href="https://star-history.com/#Wind-Gone/awesome-olap-paper&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Wind-Gone/awesome-olap-paper&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Wind-Gone/awesome-olap-paper&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Wind-Gone/awesome-olap-paper&type=Date" />
  </picture>
</a>
