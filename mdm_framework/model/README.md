# Model Layer

## Overview
The Model Layer is responsible for training, evaluating, and managing ML models used in entity matching.

---

## Responsibilities

### 1. Training
- Train classification models for entity matching

### 2. Evaluation
- Measure precision, recall, F1 score

### 3. Registry
- Version control for models

### 4. Feature Schema Enforcement
- Ensures training/inference consistency

### 5. Artifact Management
- Save/load models for production use

---

## Input
- Feature matrix from Feature Engine
- Labels (match / no match)

---

## Output
- Trained ML model
- Versioned artifact
- Evaluation metrics

---

## Key Principle
Model layer is independent of business logic and matching decisions.