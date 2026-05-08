# Logistics Observability: AI-Driven Dashboard Generation

## 📊 Overview
This project demonstrates a production-grade observability stack for logistics tracking. It leverages **Grafana AI Assist** to automate the creation of monitoring dashboards, significantly reducing the Mean Time to Detect (MTTD) and simplifying the SRE workflow.

The system monitors critical Logistics KPIs:
- **Failed Deliveries**: Real-time tracking of delivery status anomalies.
- **API Latency**: Monitoring the performance of logistics routing APIs.
- **Route Processing Failures**: Identifying bottlenecks in the automated route calculation engine.

## 🏗️ Architecture
The project follows a modern observability architecture:
1. **Metrics Source**: A Python-based synthetic metrics generator simulating logistics events.
2. **Collector**: **Prometheus** scrapes metrics from the generator.
3. **Visualization**: **Grafana** connects to Prometheus as a data source.
4. **Intelligence**: **Grafana AI Assist** generates panels and dashboards based on natural language prompts.

```mermaid
graph LR
    A[Logistics Generator] -->|Prometheus Metrics| B[Prometheus]
    B -->|Query| C[Grafana]
    D[Groq Llama 3.1] -.->|Prompt Refinement| C
    C -->|AI Assist| E[AI Dashboard]
```

## 🛠️ Tech Stack
- **Infrastructure**: Docker & Docker Compose
- **Monitoring**: Prometheus
- **Visualization**: Grafana Enterprise (with AI features)
- **AI Backend**: Groq Llama 3.1 8b (for prompt engineering)
- **Language**: Python 3.12

## 🚀 Quick Start
1. **Environment Setup**:
   ```bash
   # Add your GROQ_API_KEY to .env
   python -m pip install -r requirements.txt
   ```
2. **Deploy Stack**:
   ```bash
   python setup_infrastructure.py
   ```
3. **Provision Dashboard (Automated)**:
   ```bash
   python provision_grafana.py
   ```
4. **Start Telemetry**:
   ```bash
   python logistics_metrics_generator.py
   ```

## 📄 Documentation
Detailed step-by-step logs and engineering decisions are maintained in [archive.md](./archive.md).
