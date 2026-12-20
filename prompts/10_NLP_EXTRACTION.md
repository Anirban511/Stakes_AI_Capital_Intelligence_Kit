# Phase 10 Agent Prompt — NLP and LLM-Assisted Extraction

Read `AGENTS.md` and `NLP_EXTRACTION.md`. Use only permitted source documents. Build a small manually annotated gold set before evaluating models.

Implement FinBERT financial sentiment and evaluate it against human labels. Use sentence-transformer embeddings for semantic retrieval/skill matching. For structured capital-event extraction, use a provider-configurable LLM with schema-constrained JSON output, exact evidence spans and deterministic validation. Keep all extracted values in staging until human approval; this is mandatory for material financial amounts, IPO proceeds, debt and capex guidance.

Compare rule-based, LLM and hybrid extraction on held-out documents. Report per-class precision/recall/F1, numeric/date/basis accuracy, schema-valid rate and evidence-span correctness. Preserve prompt/model versions and source references. Stop after the gate.
