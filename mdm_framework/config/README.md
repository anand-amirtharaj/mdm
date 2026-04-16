# Config Layer

## Overview
The Config Layer is the control plane of the MDM system. It defines all runtime behavior using metadata stored in Delta tables.

---

## Purpose
- Eliminate hardcoded logic
- Enable dynamic behavior changes
- Support multi-entity, multi-source scaling
- Provide governance over matching logic

---

## Config Types

### 1. Blocking Config
Defines candidate generation rules.

Examples:
- exact match
- prefix match
- geo distance
- phonetic match

---

### 2. Feature Config
Defines ML feature importance.

Includes:
- name similarity
- address similarity
- geo distance
- embeddings

---

### 3. Model Config
Defines ML model behavior:
- model type
- threshold
- version

---

### 4. Threshold Config
Defines decision boundaries:
- reject
- review
- match

---

### 5. Survivorship Config
Defines golden record field selection rules:
- latest record wins
- highest confidence
- source priority

---

## Key Principle
All system behavior is driven by config — not code.

---

## Safety Layer
All configs are validated before runtime execution to prevent:
- invalid ML thresholds
- broken blocking logic
- incorrect survivorship rules