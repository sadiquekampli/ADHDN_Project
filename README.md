# ADHDN: Adaptive Distributed Honeypot Detection Network

A complete MLOps and DevOps implementation for detecting DoS and DDoS attacks in IoT environments.

## 🚀 MLOps & DevOps Syllabus Implementation
*   **Unit 1 (DevOps & CI/CD):** Containerized using **Docker** (`Dockerfile`). Infrastructure as Code via `docker-compose.yml`. Automated Continuous Integration via **GitHub Actions** (`.github/workflows`).
*   **Unit 2 (DataOps & MLOps Lifecycle):** Data validation pipeline (`pipeline.py`), Model Lifecycle documented in `model_card.md`, and automation via `Makefile`.
*   **Unit 3 (Production & Security):** Real-time inference script (`app.py`), logging to `alerts.log`, and Docker security utilizing a non-root `appuser`.

## 🐳 How to Run Locally
```bash
docker compose up --build