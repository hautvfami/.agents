---
name: marketing-intent-cluster
description: >-
  Transform raw multi-source intents into a structured TOFU/MOFU/BOFU topic cluster
  matrix with AI query fan-out coverage, internal linking topology, and strict
  anti-cannibalization boundaries. Use after mining search intents to decide which
  articles or landing pages to build and in what priority order. Do not use for
  drafting full article prose.
---

# Intent Cluster Architect

## Goal

Convert `raw-intent-pool.md` and `product-truth.md` into an actionable **Topic & Intent Matrix** (`topic-intent-matrix.md`) that builds topical authority, captures AI query fan-out, prevents internal cannibalization, and prioritizes conversion impact.

## Core Architecture Rules

Read [references/anti-cannibalization-and-fanout.md](references/anti-cannibalization-and-fanout.md) before finalizing the matrix.

1. **Product-Led Scope:** Every cluster must connect cleanly back to a real problem `<Product Name>` solves in `product-truth.md`. Do not chase broad TOFU traffic that has zero path to conversion.
2. **One Primary Intent per URL:** Never assign two separate owned pages to the exact same search intent. Differentiate siblings by persona, constraint, use-case, or funnel stage.
3. **Query Fan-Out Expansion:** For every primary page, list the 3–6 follow-up sub-questions an AI search engine (or curious buyer) automatically fans out into—those become mandatory H2/H3 sections inside that single page.
4. **Priority Order (Bottom-Up First):** Unless the user requests broad awareness first, prioritize **BOFU → MOFU → TOFU** so high-converting pages and comparison anchors exist before top-of-funnel traffic arrives.

## Workflow

1. Read `product-truth.md` and `raw-intent-pool.md`.
2. Group related `I-xx` entries into 2–5 core **Topic Pillars** anchored to `<Product Name>`'s core use cases.
3. Within each Pillar, map individual pages across funnel stages:
   - **BOFU:** Alternatives, `vs` comparisons, pricing/worth-it, high-intent constraint landing pages.
   - **MOFU:** Best-method guides, workflow tutorials, decision frameworks, problem-solving case studies.
   - **TOFU:** Clear definitions, root-cause diagnostics, beginner misconceptions (always linking forward to MOFU/BOFU).
4. Run an **Anti-Cannibalization Check** across all planned URLs/slugs: merge any two rows whose core question and target reader overlap >70%.
5. Assign each surviving row:
   - Primary Intent & Persona Angle
   - Query Fan-Out Sub-Questions (H2/H3 roadmap)
   - Semantic Entities to include naturally
   - Internal Links (`links_to` MOFU/BOFU) + Funnel-matched CTA
   - Priority (`P1`, `P2`, `P3`)
6. Save `topic-intent-matrix.md` using [resources/topic-intent-matrix-template.md](resources/topic-intent-matrix-template.md).

## Verification

- Every row traces to at least one `I-xx` ID in `raw-intent-pool.md`.
- Zero duplicate primary intents across rows.
- Every TOFU/MOFU page has an explicit internal link target moving the reader closer to BOFU conversion.
