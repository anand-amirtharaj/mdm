# Observability SQL Layer

## Overview

This layer stores all monitoring, lineage, and alerting data for the MDM system.

---

## Purpose

- Track pipeline execution metrics
- Store lineage for traceability
- Capture drift detection signals
- Log system alerts

---

## Tables

### 1. pipeline_metrics
Tracks:
- record counts
- match rates
- cluster counts
- stage-level KPIs

---

### 2. data_lineage
Tracks:
- source → canonical → golden flow
- record-level traceability

---

### 3. drift_metrics
Tracks:
- schema drift
- volume drift
- feature drift (future)

---

### 4. alert_log
Tracks:
- system alerts
- drift alerts
- failures

---

## Architecture Role
