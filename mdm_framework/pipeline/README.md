# Pipeline Layer

## Overview
The Pipeline Layer is the orchestration backbone of the MDM system.

It defines how all modules work together in a structured execution flow.

---

## Responsibilities

### 1. Orchestration
Controls execution order:
- ingestion
- features
- matching
- clustering
- golden record generation

---

### 2. Execution Management
- safe stage execution
- error handling
- pipeline tracking

---

### 3. Batch Processing
- supports scheduled runs
- entity-wise processing
- incremental execution

---

### 4. Context Management
- shared state across pipeline
- metrics tracking
- lineage tracking

---

## Key Principle
Pipeline layer contains NO business logic — only orchestration.