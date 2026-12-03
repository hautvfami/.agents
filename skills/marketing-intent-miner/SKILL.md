---
name: marketing-intent-miner
description: >-
  Discover and analyze real-world, multi-dimensional search intents across SERPs, AI
  prompt patterns, community discussions (Reddit, forums, Q&A), competitor 1-3 star
  reviews, and social/video search. Use before topic clustering or content creation to
  capture authentic user pain points, natural phrasing, and competitor content gaps.
  Do not use for writing final articles.
---

# Multi-Source Intent Miner

## Goal

Uncover real, multi-dimensional user search intents from **live external sources**—not guesswork—so the content factory targets authentic pain points, exact customer language, and underserved gaps that both Google and AI search engines reward.

## Mandatory Principle: Evidence Over Guesswork

- Use available web search, browser, or research tools to inspect live results across multiple source types.
- Record **exact user phrasing** and **source URLs/types** for every intent. Never fabricate search volumes or fake user quotes.

## 4 Source Dimensions to Mine

Read [references/search-query-recipes.md](references/search-query-recipes.md) for ready-to-use query operators per source.

1. **SERP, PAA & Conversational AI Prompts (Active Search Demand):**
   - Look for informational questions, *"People Also Ask"* patterns, comparison modifiers (`vs`, `alternative to`, `best for`), and long constraint-heavy prompts users ask AI engines (e.g., *"best X for [specific constraint] without [common annoyance]"*).
2. **Communities & Forums (Unfiltered Voice of Customer):**
   - Mine Reddit, Quora, StackExchange, niche forums, and community threads to capture raw frustration, workarounds, objections, and non-SEO phrasing.
3. **Competitor Reviews & Content Gaps (Commercial & Switching Intent):**
   - Search 1–3 star reviews of top competitors (App Store, Google Play, G2, Trustpilot, marketplaces) to extract unmet needs and switching triggers.
   - Inspect top-ranking competitor articles to identify **Information Gaps** (missing benchmarks, outdated steps, vague answers, ignored constraints).
4. **Video & Social Search (How-To, Visual & Skepticism Intent):**
   - Check YouTube/TikTok search patterns and common tutorial/review angles (`"how to fix"`, `"honest review"`, `"worth it"`, `"problems with"`).

## 4 Classification Dimensions per Intent

Classify every discovered intent along all four axes:
1. **Funnel Stage:** `TOFU` (aware/learn) | `MOFU` (compare/evaluate) | `BOFU` (buy/install/switch) | `POST` (troubleshoot/retain)
2. **Intent Action:** `Informational` | `Commercial` | `Transactional` | `Troubleshooting`
3. **Persona & Constraint Angle:** Beginner vs power user, budget vs premium, specific device/OS/team constraint.
4. **Signal Strength & Urgency:** Cross-source frequency (`High` = seen in 3+ source types, `Medium` = 2 sources, `Niche` = 1 source with high pain) + urgency (`High`/`Medium`/`Low`).

## Workflow

1. Read `product-truth.md` to extract core problems, use-cases, target personas, and top competitor names.
2. Generate 8–15 targeted search queries spanning all **4 Source Dimensions** using [references/search-query-recipes.md](references/search-query-recipes.md).
3. Execute live searches using your available web search / research tools and synthesize findings:
   - Exact questions & natural phrases users use.
   - Recurring complaints & switching triggers against competitors.
   - Unanswered sub-questions (prime targets for AI query fan-out).
4. Deduplicate and structure findings into `raw-intent-pool.md` using [resources/raw-intent-pool-template.md](resources/raw-intent-pool-template.md).

## Verification

Before handing off to Stage 3 (`marketing-intent-cluster`):
- Confirm all 4 source dimensions were actively searched (or explicitly note any source unavailable for the niche).
- Confirm every logged intent cites its observed source type/URL, funnel stage, persona angle, and real user phrasing.
