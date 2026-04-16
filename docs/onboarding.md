# Source Onboarding Guide

## Purpose
Enable new CTMS / external systems to be onboarded without code changes.

---

## Steps to onboard a new source

### 1. Register Source
Add entry in:
- mdm_config.source_registry

Fields:
- source_system
- entity_type
- landing_table
- ingestion_mode

---

### 2. Map Entity
Define mapping in:
- mdm_config.source_entity_mapping

---

### 3. Validate Schema
System auto-profiles:
- null rates
- field distribution
- type inference

Stored in:
- mdm_config.source_schema_profile

---

### 4. Activate Source
Set: