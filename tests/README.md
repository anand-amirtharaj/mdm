# MDM Test Suite

## Overview

This folder contains all unit and integration tests for the MDM platform.

---

## Coverage

### Config Layer
- validation of all config tables

### Ingestion Layer
- schema mapping
- standardization
- ingestion engine

### Matching Layer
- entity resolution validation

### Clustering Layer
- cluster formation checks

### Golden Layer
- survivorship validation

### XREF Layer
- cross-source mapping validation

---

## Test Types

### 1. Unit Tests
- config validation
- transformation logic

### 2. Integration Tests
- ingestion → canonical flow

### 3. End-to-End Tests
- full pipeline execution

---

## How to Run

```bash
pytest tests/