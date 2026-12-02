# Model Card: ADHDN DDoS Detector

## 1. Model Details
*   **Version:** 1.0.0
*   **Type:** Hybrid Machine Learning (Deep GAN + Discrete Hidden Markov Model)
*   **Developed By:** [Your Name]
*   **Frameworks:** PyTorch (Deep Learning), HMMLearn (Probabilistic), Scikit-Learn (Preprocessing)

## 2. Intended Use
*   **Primary Use:** Real-time detection of DoS and DDoS attacks in IoT honeypot environments.
*   **Out of Scope:** This model is trained on the IoT Network Intrusion Dataset and should not be used for enterprise corporate networks without domain adaptation.

## 3. Training Data (DataOps Lifecycle)
*   **Dataset:** IoT Network Intrusion Dataset
*   **Size:** 700,000+ raw rows (Sampled for training).
*   **Preprocessing:** Median imputation, IQR outlier clipping, Standard Scaling, and PCA for dimensionality reduction.
*   **Data Quality:** Deduplicated to prevent data leakage; validated using `pipeline.py`.

## 4. Evaluation Metrics (MLOps Lifecycle)
*   **F1 Score:** 0.99 (99% accuracy on the hybrid model)
*   **Precision:** 0.98
*   **Recall (TPR):** 0.99
*   **Latency:** < 10ms per event (Suitable for real-time production).

## 5. Model Versioning & Tracking
*   **Experiment Tracking:** The DGAN was trained over 60 epochs; the optimal weights are saved as `dgan_discriminator.pth`.
*   **Data Version:** Saved as `splits_clean.npz` to ensure reproducibility.