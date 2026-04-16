# Notebooks Layer

## Overview

The Notebooks layer provides **operational entry points** for the MDM framework inside Databricks.

It is NOT part of core logic — it is used for execution, testing, and debugging.

---

## Purpose

- Run full ingestion pipeline
- Execute batch MDM workflows
- Test real-time matching
- Rebuild XREF tables
- Debug pipeline stages
- Load configuration data

---

## Key Principles

### 1. No Business Logic
All logic resides in framework modules.

### 2. Operational Layer Only
Notebooks are execution wrappers.

### 3. Reusability
Same core modules used across notebooks.

---

## Notebook Categories

### 1. Pipeline Execution
- run_mdm_pipeline.py
- run_ingestion_pipeline.py

### 2. Runtime Testing
- run_realtime_match.py

### 3. Maintenance
- run_xref_rebuild.py

### 4. Debugging
- debug_pipeline.py

### 5. Configuration
- config_loader_demo.py

---

## Architecture Role
