---
type: Architecture Component
title: System Overview
description: High-level architecture, runtime components, and key design boundaries for {{PROJECT_NAME}}.
status: draft
tags: [architecture, overview]
generated:
  by: scaffold_project/v1
  at: {{TIMESTAMP_UTC}}
---

# System Overview

## Purpose & Scope

Describe what `{{PROJECT_NAME}}` does, who uses it, and its primary runtime boundaries.

## Components

* **Entrypoints**: Document main CLI, app, or service entrypoints here.
* **Data & Storage**: Document databases, local state, or external APIs here.
* **Security & Secrets**: Credentials live in local ignored `.env*` files (never committed); variable names are documented in `.env.example`.
