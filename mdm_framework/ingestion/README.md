# Ingestion Layer

## Overview
The ingestion layer is the entry point for all CTMS and external data sources.

It ensures raw data is safely brought into the MDM system in a standardized format.

---

## Responsibilities

### 1. Source Management
- Maintains active sources
- Handles multi-source ingestion

---

### 2. Schema Profiling
- Detects schema drift
- Profiles nulls and distributions

---

### 3. Standardization
- Normalizes names
- Aligns CTMS fields into canonical format

---

### 4. Validation
- Ensures data quality before downstream processing
- Prevents corrupt data from entering MDM pipeline

---

## Output
Clean standardized dataset ready for:
- canonical layer
- blocking layer
- feature engineering

---

## Key Principle
Ingestion must be deterministic, safe, and schema-consistent.