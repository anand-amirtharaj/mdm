# Utils Layer

## Overview

The Utils layer contains shared reusable utilities used across all MDM framework modules.

---

## Purpose

- Avoid code duplication
- Standardize common logic
- Provide reusable engineering primitives

---

## Categories

### 1. String Utilities
Normalization and text cleaning

### 2. Similarity Utilities
Jaro/sequence/jaccard similarity functions

### 3. Geo Utilities
Distance and spatial similarity calculations

### 4. Hash Utilities
Fingerprinting and dedup acceleration

### 5. Spark Utilities
Common DataFrame transformations

### 6. Config Loader
Centralized config access

### 7. Logging
Unified logging across system

### 8. Constants
System-wide constants

---

## Key Principle

> “Every repeated logic becomes a utility — never duplicate business primitives.”