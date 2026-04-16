# Config Layer (MDM Control Plane)

## Overview

The Config layer is the **decision engine of the MDM system**.

It controls:
- matching logic
- blocking rules
- ML models
- survivorship behavior
- thresholds
- entity behavior

---

## Why This Layer Exists

Without config layer:
- logic is hardcoded
- scaling requires code changes
- no experimentability
- no governance

With config layer:
- fully metadata-driven system
- dynamic tuning
- zero-code onboarding
- enterprise governance

---

## Core Config Tables

### 1. source_registry
Defines all onboarded systems

### 2. blocking_config
Controls candidate pair generation

### 3. feature_config
Defines ML + similarity features

### 4. model_config
Defines ML model lifecycle

### 5. threshold_config
Controls decision boundaries

### 6. survivorship_config
Defines golden record rules

### 7. entity_config
Controls entity-level behavior

---

## Architecture Role
