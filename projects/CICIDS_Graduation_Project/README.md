# CICIDS2017 Network Intrusion Detection

## Problem

### Description

Network intrusion occurs when malicious activities attempt to compromise, disrupt, or gain unauthorized access to a computer network. Detecting these activities helps organizations identify security threats, protect network resources, and respond to potential attacks.

The objective is to classify network traffic into three selected categories: benign, port scan, and SSH brute force, using network flow features from the CICIDS2017 dataset.

### Solution

Develop machine learning classification models to classify the selected CICIDS2017 network traffic into the three target classes.

The solution involves:

- Preprocessing and exploratory data analysis.
- Preparing network flow features for model training.
- Training and tuning classification models using five-fold cross-validation.
- Comparing models using macro-averaged F1 score.
- Evaluating model performance using classification metrics.

The project focuses on one three-class classification task:

1. **Benign:** Normal network traffic.
2. **Port scan:** Traffic associated with scanning network ports.
3. **SSH brute force:** Repeated SSH login attempts intended to guess credentials.

The goal is to build a machine learning-based intrusion detection model that identifies benign traffic and distinguishes the selected attack types.

## Insights

### Features

Network flow features describing traffic characteristics, including:

- Flow duration and inter-arrival times.
- Forward and backward packet counts.
- Forward and backward byte volumes.
- Packet lengths and flow rates.
- Header lengths and packet statistics.
- Active and idle time statistics.
- Destination port information.

### Target

| Encoded value | Traffic category |
| ------------: | ---------------- |
|             0 | `benign`         |
|             1 | `port_scan`      |
|             2 | `ssh_bruteforce` |
