import numpy as np
import pandas as pd
import pickle
import torch
import torch.nn as nn
import time
import os
from pathlib import Path
from hmmlearn.hmm import CategoricalHMM

# --- 1. Define Paths ---
MODEL_DIR = Path("models")
RESULTS_DIR = Path("results")
SYNTH_FILE = Path("data/synthetic/generated_traffic.csv")
ALERTS_LOG = RESULTS_DIR / "alerts.log"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# --- 2. Define Model Architectures ---
def build_windows(X, w): return np.stack([X[i:i+w] for i in range(len(X)-w+1)], axis=0)
def encode(X, pca, binner):
    Z = pca.transform(X); B = binner.transform(Z).astype(np.int64)
    p = (4 ** np.arange(B.shape[1])).astype(np.int64)
    return (B * p).sum(axis=1)

class DHMM:
    def __init__(self, state):
        self.pca = state["pca"]; self.binner = state["binner"]; self.hmm = state["hmm"]
        self.threshold = state["threshold"]; self.window = state["window"]
        
        # Padding fix (from your notebook)
        expected_features = 256
        if self.hmm.emissionprob_.shape[1] < expected_features:
            pad_size = expected_features - self.hmm.emissionprob_.shape[1]
            self.hmm.emissionprob_ = np.pad(self.hmm.emissionprob_, ((0, 0), (0, pad_size)), 
                                            mode='constant', constant_values=1e-10)
            self.hmm.emissionprob_ /= self.hmm.emissionprob_.sum(axis=1, keepdims=True)
            self.hmm.n_features = expected_features
            
    def score_norm(self, X):
        obs = encode(X, self.pca, self.binner)
        wins = build_windows(obs, self.window)
        scores = np.array([-self.hmm.score(w.reshape(-1,1)) for w in wins])
        scores = np.nan_to_num(scores, nan=1e5, posinf=1e5, neginf=-1e5)
        return 1 / (1 + np.exp(-(scores - self.threshold) / 10.0))

class Discriminator(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(40, 128), nn.LeakyReLU(0.2), nn.Dropout(0.2),
            nn.Linear(128, 128), nn.LeakyReLU(0.2), nn.Dropout(0.2),
            nn.Linear(128, 1))
    def forward(self, x): return self.net(x)

# --- 3. Load Models ---
print("Loading DHMM and DGAN models...")
with open(MODEL_DIR / "dhmm_model.pkl", "rb") as f:
    dhmm_state = pickle.load(f)
det = DHMM(dhmm_state)

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
D = Discriminator().to(DEVICE)
D.load_state_dict(torch.load(MODEL_DIR / "dgan_discriminator.pth", map_location=DEVICE))
D.eval()

def disc_prob(X):
    with torch.no_grad():
        Xt = torch.tensor(X, dtype=torch.float32, device=DEVICE)
        return torch.sigmoid(D(Xt)).cpu().numpy().ravel()

# --- 4. Run Real-Time Inference ---
alpha = 0.6  # Replace with your best alpha
tau = 0.5    # Replace with your best tau
buf = []

print("🚨 Starting Honeypot Live Stream Demo...")
with open(ALERTS_LOG, "w") as log:
    log.write("timestamp,event_idx,dhmm_score,dgan_prob,final_score,predicted,attack_type,latency_ms\n")
    
    for i, (_, row) in enumerate(pd.read_csv(SYNTH_FILE).iterrows()):
        if i >= 500: break # Process first 500 events
        
        fv = row.drop(labels=["label", "attack_type"]).values.astype(float)
        buf.append(fv)
        if len(buf) > det.window: buf.pop(0)
        if len(buf) < det.window: continue
        
        Xw = np.array(buf)
        t0 = time.time()
        
        dn1 = det.score_norm(Xw)[0]
        dp1 = disc_prob(Xw[-1:])[0]
        fin = (alpha * dn1) + ((1 - alpha) * dp1)
        lat = (time.time() - t0) * 1000
        
        if fin > tau:
            log.write(f"{time.time():.3f},{i},{dn1:.4f},{dp1:.4f},{fin:.4f},1,{row['attack_type']},{lat:.2f}\n")
            
print(f"✅ Demo Complete. Alerts saved to {ALERTS_LOG}")