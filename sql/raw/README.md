# Raw Layer (Source Data Landing Zone)

## Overview

The Raw layer stores data exactly as received from source systems.

It is the foundation of:
- auditability
- replay capability
- debugging
- schema evolution tracking

---

## Purpose

- Store unmodified source data
- Enable reprocessing
- Capture ingestion events
- Track schema evolution

---

## Tables

### 1. raw_site / raw_investigator / raw_study
- entity-specific raw data
- includes payload + optional flattened fields

---

### 2. ingestion_log
Tracks:
- ingestion batches
- file processing status
- errors

---

### 3. schema_history
Tracks:
- schema evolution over time
- column-level changes

---

## Architecture Role
