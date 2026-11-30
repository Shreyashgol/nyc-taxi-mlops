# NYC Taxi MLOps & RAG Platform (Production-Grade End-to-End ML System)

A production-grade, enterprise-scale Machine Learning Operations (MLOps) and Retrieval-Augmented Generation (RAG) platform built on **AWS Academy Learner Lab** with **ARM64 Graviton** architecture. 

The platform predicts NYC yellow-taxi travel durations in real-time with sub-5ms model latency, backed by zero-downtime blue-green deployments, automated data and training pipelines, observability, disaster recovery, and an LLM-powered Operations Assistant equipped with Model Context Protocol (MCP) tool-calling into Amazon Redshift.

---

## 🌟 Live Demo & Web Dashboard
- **Public URL**: [http://54.80.247.209/](http://54.80.247.209/)
- **Features**:
  - **Real-Time Duration Quoting**: Interactive TLC Zone selector querying LightGBM `champion` model behind Traefik reverse proxy.
  - **AI Ops Assistant (RAG + MCP)**: Grounded by `pgvector` semantic retrieval over TLC policies, with tool execution directly querying Redshift analytical marts.
  - **Live Telemetry & Provenance**: Live status, Git SHA provenance, and Langfuse trace introspection.

---

## 🏗️ System Architecture & Data Flow

```mermaid
flowchart TD
    User([User or Browser]) -->|HTTP /| Traefik[Traefik Reverse Proxy :80]
    
    subgraph Serving["App and Serving Tier - ARM64 Graviton"]
        Traefik -->|POST /predict| App[FastAPI App Gateway]
        Traefik -->|GET /| App
        App -->|Internal HTTP| Champion[Serving Champion :8001]
        App -->|POST /assist| Assistant[RAG and MCP Assistant]
    end

    subgraph DataWarehousing["Storage and Analytical Tier"]
        S3Raw[(Raw TLC Parquet S3)] --> DagsterData[Dagster Ingestion Sensor]
        DagsterData --> Redshift[(Amazon Redshift Warehouse)]
        Redshift --> Marts[(Marts: zone_hour_stats)]
    end

    subgraph MLOpsPipeline["Model Training and Governance"]
        Redshift --> DagsterTrain[Dagster Training Pipeline]
        DagsterTrain --> LightGBM[LightGBM Regressor]
        LightGBM --> MLflow[(MLflow Model Registry on RDS)]
        MLflow -->|Gate: MAE < 5m, p95 < 20ms| ChallengerAlias[Alias: challenger]
        ChallengerAlias -->|Approval Workflow| ChampionAlias[Alias: champion]
    end

    subgraph GenAI["RAG and Agent Tooling"]
        Assistant -->|pgvector HNSW / IVFFlat| RDSVector[(RDS PostgreSQL pgvector)]
        Assistant -->|MCP Client| MCPHost[MCP Server :8002]
        MCPHost -->|Read-only lab_ro| Redshift
        MCPHost -->|Inference Call| Champion
        Assistant -->|Observability| Langfuse[Langfuse Cloud]
        Assistant -->|LLM and Embeddings| LocalLLM[Qwen3-4B + Nomic-Embed on Graviton]
    end

    subgraph Observability["Telemetry and Monitoring"]
        App --> Alloy[Grafana Alloy Daemon]
        Alloy --> GrafanaCloud[(Grafana Cloud Prometheus)]
    end
```

---

## 📊 Key Results & Metrics

| Component | Target / Gate | Achieved Production Metric |
| :--- | :--- | :--- |
| **Model Quality** | MAE < 5.0 minutes | **3.63 minutes** (LightGBM on 13M+ trips) |
| **Inference Latency** | p95 < 20.0 ms | **3.68 ms** |
| **Deployment Strategy** | Zero-downtime | Blue-Green with atomic Traefik cutover |
| **RAG Ingestion** | Full idempotence | 100% duplicate-free via HTTP ETag & chunk hashing |
| **MCP Database Security**| Least Privilege | `lab_ro` role, `PASSWORD DISABLE`, write denied |
| **Disaster Recovery** | Point-in-time recovery | Complete cold restore in under 3 minutes |

---

## 🚀 Key Engineering Highlights

1. **Production Infrastructure (Terraform & AWS Learner Lab)**
   - Deployed entirely on Graviton `arm64` EC2 instances, PostgreSQL RDS, and Redshift Data Warehouse.
   - Built under strict least-privilege cloud constraints: no IAM writes (`LabRole`), SSM Session Manager without port 22, and temporary IAM tokens.

2. **Automated Data & ML Orchestration (Dagster + MLflow)**
   - Partition sensors monitoring S3 data lake landings.
   - MLflow registry gating promotion: only models outperforming baseline thresholds receive `challenger`, promoting to `champion` upon approval.

3. **GenAI / RAG & MCP Architecture**
   - Hybrid semantic search utilizing `pgvector` with HNSW indexing.
   - Model Context Protocol (MCP) server providing structured tools (`predict_duration`, `query_zone_stats`, `get_model_info`).
   - Indirect prompt injection defenses and strict read-only database isolation.
   - Distributed LLM tracing with Langfuse.

4. **Reliability & Observability**
   - Prometheus metrics scraped by Grafana Alloy and forwarded to Grafana Cloud.
   - Automated disaster recovery scripts (`scripts/restore.sh`) with documented runbooks (`runbooks/restore.md`).
   - Rigorous CI/CD gating using GitHub Actions, ensuring 100% contract compliance (`make check`).
