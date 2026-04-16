# Feature Engineering Layer

## Overview
This layer transforms entity pairs into similarity signals used for entity resolution.

It combines:
- deterministic similarity (rules)
- embedding-based semantic similarity
- structured numeric signals

---

## Core Components

### 1. Similarity Engine
Provides explainable similarity metrics:
- Jaro-Winkler
- Levenshtein
- Prefix matching
- Geo distance

Used for:
- rule-based matching
- ML features

---

### 2. Embedding Engine
Provides semantic similarity signals:
- text embeddings
- cosine similarity
- external AI model integration

Used for:
- fuzzy matching
- semantic entity resolution

---

### 3. Feature Engine
Combines all feature sources into a single ML-ready dataset.

---

## Input
Candidate pairs from Blocking Layer:
- (a.source_id, b.source_id)

---

## Output
Feature matrix:
- similarity scores
- distances
- embeddings (future-ready)

---

## Downstream Usage
- ML Matching Model
- Rule-based scoring engine
- Clustering confidence scoring

---

## Key Design Principle
Feature layer must be:
- deterministic (reproducible)
- extensible (AI-ready)
- explainable (for audits)