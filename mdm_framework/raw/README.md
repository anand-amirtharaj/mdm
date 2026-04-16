# Raw Layer (Bronze Layer)

## Overview

The Raw Layer is the **first landing zone** for all CTMS and external data sources.

It stores data exactly as received, without transformation or enrichment.

---

## Purpose

- Preserve original source data
- Enable full replayability
- Support audit and compliance
- Act as input for ingestion layer

---

## Key Characteristics

### 1. Immutable Storage
Data is never updated — only appended.

### 2. Source Fidelity
No transformations or business logic applied.

### 3. Schema Flexibility
Supports schema drift from multiple CTMS systems.

---

## Input Sources

- CTMS systems (multiple vendors)
- Study management systems
- Investigator databases
- Site management feeds

---

## Output

Delta tables in: