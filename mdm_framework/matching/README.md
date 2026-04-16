# Matching Layer

## Overview
The Matching Layer is the decision engine of the MDM system.

It determines whether two records represent the same real-world entity.

---

## Core Responsibilities

### 1. ML Scoring
- Predict match probability using trained model

---

### 2. Rule Scoring
- Deterministic business logic
- CTMS-specific constraints

---

### 3. Hybrid Scoring
- Weighted combination of ML + rules

---

### 4. Decision Engine
Produces final output:
- MATCH
- REVIEW
- REJECT

---

## Input
Feature-engineered dataset:
- similarity scores
- embeddings
- geo distances

---

## Output
Enriched match table:
- ml_score
- rule_score
- final_score
- decision

---

## Key Principle
Matching is a hybrid intelligence system:
ML + Rules + Business thresholds