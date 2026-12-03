---
name: marketing-qa-auditor
description: >-
  Audit marketing articles and omnichannel derivatives before publishing against
  intent alignment, RAG/AI extractability (GEO/AEO), product conviction and factual
  proof integrity, anti-stuffing/anti-cannibalization rules, and funnel CTA fit.
  Use as the final quality gate before shipping organic content. Do not use for
  initial research or writing from scratch.
---

# Content & GEO QA Auditor

## Goal

Act as a strict pre-publish gatekeeper. Catch weak positioning, unverified claims, unextractable prose, intent drift, or broken conversion paths before content goes live.

## Mandatory Inputs

Read before auditing:
- `product-truth.md`
- The target row in `topic-intent-matrix.md` (or brief)
- The draft `<slug>.md` (and `<slug>-omni.md` if produced)
- [references/qa-scoring-rubric.md](references/qa-scoring-rubric.md)

## Audit Dimensions (100-Point Gate)

Score each dimension clearly using [references/qa-scoring-rubric.md](references/qa-scoring-rubric.md):
1. **Intent & Fan-Out Match (25 pts):** Does the piece answer the exact target intent, persona constraint, and all planned query fan-out sub-questions?
2. **GEO / RAG Extractability (25 pts):** Are headings intent-aligned? Does each H2/H3 open with an answer-first, self-contained chunk with explicit entity names and structured proof?
3. **Conviction & Proof Integrity (20 pts):** Is the positioning bold and clear about why `<Product Name>` wins for this scenario, backed strictly by verified proof (zero hallucinated stats or weak hedging)?
4. **Anti-Spam & Cleanliness (15 pts):** Free of keyword stuffing, empty AI filler intros, verbatim cross-channel copy-paste, and overlap with sibling pages?
5. **Conversion Bridge (15 pts):** Does the CTA match the funnel stage (`TOFU` / `MOFU` / `BOFU`) smoothly without feeling jarring or missing?

## Automatic Fail Triggers (Instant `REVISE`)

Even if the total score looks decent, return **`REVISE`** if ANY of these occur:
- Contains fabricated metrics, fake reviews, or claims absent from `product-truth.md` / verified sources.
- Contradicts `product-truth.md` entity naming or positioning.
- Has zero clear CTA or drops a hard-sell BOFU pitch prematurely inside a pure TOFU diagnostic without value first.
- Omnichannel variants are verbatim copy-pastes of the main article.

## Output Format

Save `<slug>-qa.md` with:
1. **Verdict:** `PASS` (≥80 pts & 0 auto-fail triggers) or `REVISE`.
2. **Scorecard Table:** Points per dimension + brief justification.
3. **Critical Fixes (Ordered by Impact):** Exact section/line to fix and concrete rewrite instructions (do not leave vague feedback like "make it better").
