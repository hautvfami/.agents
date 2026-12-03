---
name: marketing-content-factory
description: >-
  Orchestrate the end-to-end Organic Marketing Content Factory pipeline across product
  positioning, multi-source search intent mining, topic clustering, GEO/SEO/AEO writing,
  omnichannel distribution, and QA auditing. Use when the user wants to launch or run a
  full organic content campaign, build a marketing funnel from scratch, or ask which
  stage to execute next. Do not use for paid ad media buying or pure UI coding.
---

# Organic Content Factory

## Goal

Run a disciplined, evidence-backed content production line that wins both **traditional search (SEO/AEO)** and **generative AI search (GEO)** while driving measurable funnel conversions.

## Core Principles

1. **Conviction grounded in truth:** Never write vague or apologetic copy, and never fabricate claims. Establish why the product is genuinely the best choice for a specific user/problem, backed by real proof.
2. **Real demand over guessed keywords:** Always mine live user language and pain points across multiple sources before mapping topics.
3. **One sharp intent per asset:** Prevent internal cannibalization on owned properties while building multi-platform consensus externally.
4. **Extractable for AI, persuasive for humans:** Structure every piece so LLMs/RAG can quote clean chunks and humans see a clear path to convert.

## Pipeline Stages & Routing

Read [references/pipeline-handoff.md](references/pipeline-handoff.md) for exact artifact paths and handoff schemas.

| Stage | Skill to Invoke | Required Input | Primary Artifact |
| :--- | :--- | :--- | :--- |
| **1. Conviction & Truth** | `marketing-product-conviction` | Product specs, repo/docs, or user interview | `product-truth.md` |
| **2. Intent Discovery** | `marketing-intent-miner` | `product-truth.md` + target market/seed topics | `raw-intent-pool.md` |
| **3. Cluster Architecture** | `marketing-intent-cluster` | `product-truth.md` + `raw-intent-pool.md` | `topic-intent-matrix.md` |
| **4. Pillar Writing** | `marketing-geo-writer` | `product-truth.md` + 1 row from `topic-intent-matrix.md` | `<slug>.md` (article + schema) |
| **5. Consensus Distribution** | `marketing-omnichannel-kit` | `product-truth.md` + `<slug>.md` | `<slug>-omni.md` |
| **6. QA Gate** | `marketing-qa-auditor` | `product-truth.md` + `<slug>.md` (+ omnichannel) | `<slug>-qa.md` (Pass / Revise) |

## Entry Rules

- **Starting fresh:** Begin at Stage 1. Do not draft articles before `product-truth.md` exists unless the user explicitly provides positioning and proof upfront.
- **Existing `product-truth.md`:** Check if it is current, then jump directly to the requested stage (usually Stage 2 or Stage 4).
- **Single-asset request:** If the user asks for "just one article on X", still verify positioning + live intent quickly before running Stage 4 and Stage 6.

## Factory Workspace Convention

Store campaign artifacts inside a dedicated folder in the active project (for example `marketing/<product-slug>/` or `docs/marketing/`) unless the user specifies another location. Keep all 6 stage artifacts linked cleanly so later runs reuse `product-truth.md` and `topic-intent-matrix.md` without repeating work.

## Verification

Before declaring a factory run complete:
- Confirm all artifacts for the requested stages exist and reference the same `product-truth.md`.
- Confirm Stage 6 (`marketing-qa-auditor`) returned **PASS** with zero unresolved critical issues.
