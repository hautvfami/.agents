# Pipeline Handoff Contract

Maintain consistent file naming under a shared campaign directory (e.g., `marketing/<product-slug>/`):

```text
marketing/<product-slug>/
├── product-truth.md              # Stage 1 output (reused across all campaigns)
├── raw-intent-pool.md            # Stage 2 output (live multi-source evidence)
├── topic-intent-matrix.md        # Stage 3 output (master editorial & funnel map)
└── content/
    ├── <article-slug>.md         # Stage 4 output (article + FAQ + Schema)
    ├── <article-slug>-omni.md    # Stage 5 output (platform-adapted derivatives)
    └── <article-slug>-qa.md      # Stage 6 output (audit score & fixes)
```

## Handoff Rules Between Stages

1. **Stage 1 → All Stages:** Every downstream skill must read `product-truth.md` first so entity names, USP claims, proof metrics, and disqualifiers stay 100% consistent across Google, AI answers, social posts, and store listings.
2. **Stage 2 → Stage 3:** Every topic in `topic-intent-matrix.md` must trace back to real pain points, queries, or competitor gaps logged in `raw-intent-pool.md`.
3. **Stage 3 → Stage 4:** Stage 4 executes **one assigned row** at a time from `topic-intent-matrix.md`, inheriting its exact target intent, funnel stage (TOFU/MOFU/BOFU), persona angle, query fan-out sub-questions, and CTA.
4. **Stage 4 → Stage 5:** Stage 5 never copy-pastes Stage 4 verbatim; it extracts the core thesis, proof, and entity link, then re-angles them to match native platform norms.
5. **Stage 4/5 → Stage 6:** Stage 6 audits against `product-truth.md` and the assigned matrix row. If verdict is `REVISE`, route fixes back to Stage 4 or Stage 5 before publishing.
