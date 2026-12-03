# Content & GEO QA Scoring Rubric

Pass threshold: **80 / 100** AND **zero automatic fail triggers**.

| Dimension | Max | Pass Criteria | Common Deductions |
| :--- | :-: | :--- | :--- |
| **1. Intent & Fan-Out Match** | 25 | Directly answers target persona + constraint; covers all planned fan-out sub-questions. | Generic advice ignoring persona constraint (-10); missing key sub-questions (-5 each). |
| **2. GEO / RAG Extractability** | 25 | Descriptive headings; answer-first openings; standalone chunks with explicit nouns; FAQ + valid JSON-LD. | Pronoun-heavy openings ("It helps...") (-5); walls of text without tables/lists (-5); missing FAQ/Schema (-5). |
| **3. Conviction & Proof Integrity** | 20 | Clear "best-for" stance; mechanism explained; verified proof cited; honest non-fit stated. | Weak hedging ("we're just one option") (-8); empty hype adjectives without mechanism (-6); missing proof tags (-6). |
| **4. Anti-Spam & Cleanliness** | 15 | Zero filler intros; natural entity flow; no duplicate intent vs siblings; unique omnichannel angles. | AI cliché intro (-4); mechanical keyword repetition (-6); copy-pasted social text (-5). |
| **5. Conversion Bridge** | 15 | Natural transition from problem solved → product solution → funnel-matched CTA. | Missing CTA (-10); mismatched CTA stage (-5); abrupt/pushy sales interruption (-5). |
