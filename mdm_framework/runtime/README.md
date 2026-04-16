# Runtime Layer (Real-time Entity Resolution)

## Overview

The Runtime Layer enables **real-time entity matching and deduplication** for CTMS data (Sites, Studies, Investigators) as records arrive individually or in small streaming batches.

Unlike the batch pipeline, which performs clustering and golden record creation, the runtime layer focuses on:

- Low-latency inference
- Instant match decisions
- Lightweight feature computation
- Direct integration with APIs, Kafka, or event streams

---

## Purpose

This layer bridges the gap between:

### Batch MDM System
- Full dataset processing
- Clustering + golden record generation
- Scheduled execution (daily/hourly)

### Real-Time MDM System
- Single record processing
- Instant duplicate detection
- Immediate decision output

---

## Core Component

### `realtime_runner.py`

The main entry point for runtime inference.

It performs:

1. Feature generation (lightweight)
2. ML-based match prediction
3. Rule-based scoring
4. Hybrid score computation
5. Final decisioning (MATCH / REVIEW / REJECT)

---

## Input

A single CTMS record such as:

```json
{
  "entity_type": "SITE",
  "source_system": "CTMS_A",
  "source_id": "S12345",
  "site_name": "John Hopkins Hospital",
  "address": "Baltimore, MD",
  "country": "USA"
}