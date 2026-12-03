# GEO, RAG Extractability & Schema Guide

## 1. How Generative Search Selects Chunks (GEO / RAG)
AI search systems split pages into chunks (often by heading or 150–400 token blocks), score semantic similarity against fan-out queries, rerank for authority/clarity, and synthesize answers.

### Optimize Every Section for Extraction:
- **Question/Intent-aligned Headings:** Make H2/H3 headings descriptive (`## How Offline Sync Works Without Data Loss` beats `## Overview`).
- **Lead with the Verdict:** Put the core answer, rule, or takeaway in the first 40–60 words under each heading.
- **Explicit Entities:** Name `<Product Name>`, `<Category>`, and `<Competitor/Concept>` clearly inside key answer sentences so extracted chunks retain full context.
- **Structured Proof:** Use Markdown tables for comparisons, numbered lists for workflows, and bold labels for criteria—LLMs extract structured facts with higher fidelity than dense walls of text.

## 2. Information Gain Checklist
To outrank and out-cite generic AI-spun summaries, include at least 2 of:
- Specific numeric constraints, benchmarks, or test conditions (verified only).
- Step-by-step decision matrix (`If condition A -> choose X; if condition B -> choose Y`).
- Common failure modes / "what breaks in real usage".
- Clear switching/migration guidance.

## 3. Ready-to-Use JSON-LD Schema Patterns
Adapt fields accurately to the published page; never populate fake ratings or review counts.

### `FAQPage` + `Article` Skeleton
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "headline": "<Article Title>",
      "description": "<Meta Description>",
      "author": { "@type": "Person", "name": "<Author Name>" },
      "publisher": { "@type": "Organization", "name": "<Brand Name>" },
      "datePublished": "<YYYY-MM-DD>",
      "dateModified": "<YYYY-MM-DD>",
      "about": { "@type": "Thing", "name": "<Core Entity / Category>" }
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "<Exact User Question>",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "<Direct 2-4 sentence self-contained answer>"
          }
        }
      ]
    }
  ]
}
```
