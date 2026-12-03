# Anti-Cannibalization & Query Fan-Out Rules

## 1. Preventing Keyword / Intent Cannibalization

Two pages on the same domain cannibalize each other when search engines and RAG retrievers cannot tell which URL is the canonical answer for a query.

### Keep Separate ONLY When Intent Clearly Diverges:
- **Different Funnel Stage:** `"what is X"` (TOFU) vs `"best X tools for Y"` (MOFU) vs `"X vs Competitor"` (BOFU).
- **Different Persona / Constraint:** `"how to do X for indie devs"` vs `"how to do X for enterprise compliance"` (only split if the workflow/criteria genuinely change).
- **Different Action:** `"fix error Y"` (Troubleshooting) vs `"migrate from Competitor to Product"` (Switching).

### Merge Into One Stronger Page When:
- Two keywords are mere synonyms asking for the same outcome (e.g., `"fast offline notes app"` vs `"quick no-internet note taking app"`).
- A sub-topic is too thin to stand alone (<400 words of distinct substance); fold it in as an H2/H3 section inside its parent Pillar.

## 2. Designing for AI Query Fan-Out

When a user asks an AI engine a complex prompt, the engine decomposes it into multiple retrieval sub-queries (fan-out). A page wins more citations when it resolves the full fan-out cluster cleanly:

- **Core Question:** What the user literally typed.
- **Prerequisite Sub-Query:** Definition / why it happens / criteria that matter.
- **Execution Sub-Query:** Exact steps, settings, or workflow.
- **Tradeoff Sub-Query:** Costs, limitations, edge cases, when NOT to use approach A.
- **Comparison Sub-Query:** How `<Product Name>` compares against the default alternative on the exact constraints mentioned.
