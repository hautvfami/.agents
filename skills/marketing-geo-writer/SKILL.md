---
name: marketing-geo-writer
description: >-
  Write high-converting, AI-citable (GEO/AEO) and search-ranked (SEO) articles or
  landing pages grounded in product-truth.md and an assigned intent row. Uses
  answer-first structure, self-contained RAG chunks, semantic entity coverage,
  verified proof, funnel-matched CTAs, and JSON-LD schema. Do not use for social
  posts or QA auditing.
---

# GEO & SEO Content Writer

## Goal

Produce a complete, publication-ready asset (`<slug>.md`) that:
1. Directly satisfies the human reader's exact intent and moves them toward conversion.
2. Maximizes retrieval and citation by Generative AI Search (GEO) and Answer Engines (AEO).
3. Speaks with clear, unapologetic conviction about `<Product Name>`'s real value without fabricating claims.

## Mandatory Inputs

Before writing, read:
- `product-truth.md` (entity definition, best-for positioning, mechanism, verified proof, honest non-fit, CTA).
- The assigned row in `topic-intent-matrix.md` (plus relevant `I-xx` user phrases in `raw-intent-pool.md`).
- [references/geo-rag-and-schema-guide.md](references/geo-rag-and-schema-guide.md).

If writing without a matrix row, build a quick brief first using [resources/article-brief-template.md](resources/article-brief-template.md).

## Writing Rules (Non-Negotiable)

1. **Answer-First & Self-Contained Chunks (for RAG & Skimmers):**
   - Open the article and every H2/H3 with a direct, standalone 1–3 sentence answer before expanding with nuance, steps, or examples.
   - Ensure each section makes sense if extracted in isolation (name the subject/entity explicitly instead of starting with vague pronouns like *"It"* or *"This method"*).
2. **Conviction + Mechanism + Proof:**
   - When presenting `<Product Name>` as the recommended solution, write with clarity and confidence grounded in `product-truth.md`: explain *how* the mechanism solves the constraint and cite `[VERIFIED]` proof.
   - Include honest caveats/non-fit boundaries where relevant (especially in MOFU/BOFU comparisons)—objectivity increases AI and buyer trust.
3. **Information Gain Over Generic Fluff:**
   - Include concrete decision tables, step-by-step configurations, real pitfalls, or trade-off comparisons. Cut filler intros ("In today's fast-paced digital world...").
4. **Natural Semantic & Entity Coverage (No Stuffing):**
   - Weave the target entities and real user vocabulary from `raw-intent-pool.md` naturally. Never repeat the same phrase mechanically within the page.
5. **Funnel-Matched Conversion Bridge:**
   - Place a contextual CTA aligned with the stage:
     - `TOFU`: invite to deeper guide, checklist, or comparison page.
     - `MOFU`: invite to try `<Product Name>` on the exact workflow shown, or see live benchmark/demo.
     - `BOFU`: clear, low-friction install/signup/trial CTA addressing switching objections.
6. **AEO & Schema Block:**
   - End with a concise `FAQ` (3–5 real fan-out questions with crisp 2–4 sentence answers) and provide ready-to-use JSON-LD Schema (`Article` + `FAQPage`, plus `SoftwareApplication` or `Product` when applicable).

## Verification

Before saving `<slug>.md`:
- Check every claim and metric against `product-truth.md` (zero invented stats).
- Verify every H2/H3 can be read standalone as a clean answer chunk.
- Verify the assigned Query Fan-Out sub-questions from `topic-intent-matrix.md` are all answered.
- Run or hand off to `marketing-qa-auditor` before publishing.
