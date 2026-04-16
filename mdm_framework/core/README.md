# Core Layer

## Overview
The Core Layer is the runtime execution brain of the MDM system.

It does NOT perform data transformation or ML processing.
Instead, it orchestrates all downstream components.

---

## Responsibilities

### 1. Pipeline Orchestration
Controls execution flow of:
- ingestion
- blocking
- matching
- clustering
- golden record generation

---

### 2. Configuration Management
Loads and validates all system configs:
- blocking
- feature
- model
- threshold
- survivorship

---

### 3. Runtime State Management
Tracks:
- execution stage
- pipeline history
- runtime context

---

## Key Components

### Orchestrator
Single entry point for MDM execution

### Registry
Access layer for config tables

### Context
Shared runtime memory

### Pipeline State
Execution tracking and observability

---

## Design Principles
- No business logic inside core
- Fully config-driven execution
- Fail-fast on invalid configs
- Stateless orchestrator design