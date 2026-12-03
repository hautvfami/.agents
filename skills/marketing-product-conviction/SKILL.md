---
name: marketing-product-conviction
description: >-
  Establish a product's Single Source of Truth (product-truth.md): clear best-for
  positioning, core mechanism advantages, verified proof bank, honest non-fit
  boundaries, and brand entity framing. Use before writing marketing content or
  running intent research so both human readers and AI engines recognize the product's
  exact value proposition. Do not use for keyword clustering or drafting final articles.
---

# Product Conviction Builder

## Goal

Articulate **why this product is genuinely the best choice for a specific user and problem**—with total clarity, conviction, and verifiable evidence—so every downstream article and social post speaks with one authoritative voice.

## Core Rule: Conviction Without Fabrication

- **Never hedge with weak positioning** ("we are also an option", "pretty good for everyone"). State clearly what the product wins at and why.
- **Never invent metrics, testimonials, or fake claims.** If proof is missing, log it under `[PROOF NEEDED]` and ask the user or inspect the codebase/app store/docs to gather real evidence.
- **Scope "best" honestly:** Define *best for whom* and *best at what*, plus *who should NOT use it*. Explicit boundaries dramatically increase trust with both skeptical humans and cross-checking AI search models.

## Workflow

1. **Gather Ground Truth:**
   - Inspect available workspace assets (README, feature code, store listing, docs, landing page) or interview the user briefly for missing business details.
2. **Define the Sharp Positioning Core:**
   - **Canonical Entity Name & Category:** Exact product name, category label, and 1-sentence definition (crucial for AI entity recognition).
   - **Best-For Matrix:** Top 2–4 `[User Persona + Context + Pain]` combinations where the product outperforms alternatives.
   - **Mechanism Superiority:** *How* it solves the problem better (speed, architecture, offline support, UX, price model, privacy, etc.), not generic adjectives.
   - **Honest Non-Fit Boundaries:** Situations where another tool/approach is better.
3. **Build the Proof Bank:**
   - Collect concrete numbers, before/after scenarios, technical specs, user quotes, screenshots/demos, or milestones.
   - Tag every proof item as `[VERIFIED]` or `[PROOF NEEDED]`.
4. **Set Voice & Conviction Rules:**
   - Define forbidden fluff words, tone anchors (e.g., direct, practical, confident, jargon level), and canonical comparison framing against main competitor types.
5. **Write `product-truth.md`:**
   - Use [resources/product-truth-template.md](resources/product-truth-template.md).

## Verification

Before finishing Stage 1:
- Confirm the 1-sentence entity definition clearly binds `[Product Name] + [Category] + [Primary Problem Solved]`.
- Confirm every USP has either a concrete mechanism explanation or a `[VERIFIED]` proof item attached.
- Confirm non-fit boundaries and CTA offers (free trial, install link, demo, lead magnet) are explicitly documented.
