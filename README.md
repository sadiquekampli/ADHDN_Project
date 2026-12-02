# 🛡️ ADHDN: Adaptive Distributed Honeypot Detection Network

An advanced, containerized Machine Learning pipeline designed to detect Denial of Service (DoS) and Distributed Denial of Service (DDoS) attacks in highly interactive IoT honeypot environments.

## 📖 Project Overview
Traditional signature-based detection systems fail against modern, dynamic DDoS attacks. **ADHDN** solves this by utilizing a **Hybrid Machine Learning Architecture** that combines Deep Learning with Probabilistic modeling. It analyzes real-time network traffic, detects anomalies with millisecond latency, and logs real-time alerts for network administrators.

## 🧠 Core Architecture (How it works)
The ADHDN model uses a fusion-based approach, combining two distinct AI techniques:

1. **DGAN (Deep Generative Adversarial Network):** 
   * Acts as the "Feature Detective." Trained adversarially, the Discriminator analyzes 40 spatial features of network packets (size, protocol, flags) to identify known attack fingerprints.
2. **DHMM (Discrete Hidden Markov Model):** 
   * Acts as the "Timing Detective." It analyzes the sequential timing of packets over sliding windows to catch temporal anomalies, such as SYN floods or slow-rate attacks.
3. **Score Fusion:** 
   * The final prediction is a weighted fusion (e.g., 60% DGAN + 40% DHMM) optimized via grid search. If the combined score crosses the `tau` threshold, a real-time attack alert is triggered.

## 🚀 Key Features
*   **Real-Time Detection:** Processes network events and triggers alerts in **under 10 milliseconds**.
*   **High Accuracy:** Achieves a **99% F1-Score** on the IoT Network Intrusion Dataset.
*   **Production-Ready:** Fully containerized with Docker to ensure environment parity across any OS.
*   **DataOps Integrated:** Includes a dedicated data validation pipeline to ensure zero-downtime quality control.

## 🛠️ Technology Stack
*   **Machine Learning:** PyTorch (Deep Learning), HMMLearn (Probabilistic Models), Scikit-Learn (Data Preprocessing)
*   **Data Engineering:** Pandas, NumPy
*   **DevOps / MLOps:** Docker, Docker Compose, GitHub Actions (CI/CD), Makefile

## 📁 Project Structure
*   `app.py`: The main inference script simulating the live honeypot stream.
*   `pipeline.py`: DataOps script for validating input data quality.
*   `models/`: Contains the pre-trained `dhmm_model.pkl` and `dgan_discriminator.pth`.
*   `data/synthetic/`: Contains the simulated live traffic stream.
*   `Dockerfile`: Blueprint for containerizing the inference engine.
*   `model_card.md`: Documentation of the ML lifecycle, dataset version, and metrics.

## 🐳 How to Run Locally
You can run the entire pipeline without installing Python or PyTorch locally. Just ensure Docker Desktop is running.

1. **Build and Run using Docker Compose:**
   ```bash
   docker compose up --build