# SuitCase

## Overview

**SuitCase** is an open-source research and simulation workbench built for **litigation preparation**, moot advocacy, and structured judicial research. Instead of relying on unconstrained LLM recall, it separates **case data**, **deterministic verification**, **draft element scoring**, and **human review**.

### Why It Exists
Litigation workflows and draft judgments fail in predictable ways: a brief can cite an overruled precedent, quote a pinpoint outside the record, or lean on an inadmissible exhibit. SuitCase surfaces those defects before a draft enters a hearing binder or review queue.

### Who It Is For
- **Litigation teams and trial counsel:** Stress-test pleadings, theory-of-the-case chains, exhibit admissibility, and oral-argument Q&A.
- **Law students and moot teams:** Rehearse prosecution and defense exchanges and verify authorities before submission.
- **Judicial clerks and legal researchers:** Inspect element-level proof coverage and draft review status.
- **AI and legal-tech builders:** Benchmark guardrails against `fixtures/corpus.json`, `fixtures/case_mercer.json`, and `evals/broken_cases.json`.

### How It Works
1. **Validated Case Bundles (`models.py`):** Pydantic schemas for jurisdiction, `as_of_date`, burden of proof, exhibits, arguments, and turns.
2. **Deterministic Verification (`verifier.py`):** Flags `UNKNOWN_AUTHORITY`, `OVERRULED_PRECEDENT`, `SUPERSEDED_RULE`, `INVALID_PIN_CITE`, `UNKNOWN_EXHIBIT`, and `INADMISSIBLE_EXHIBIT`.
3. **Draft Element Matrix (`verdict.py`):** Scores prosecution support per element and emits a `DRAFT_FOR_JUDGE_REVIEW` summary.
4. **Interactive Review Dashboard (`app.py`):** Streamlit view pairing verification badges, courtroom turns, tactical notes, and the draft element matrix.

> **Disclaimer:** SuitCase is a simulation and research prototype, not legal advice or an enforceable court order.

![SuitCase Demo](docs/demo.gif)

## Quickstart

```bash
pip install -e ".[dev]"
pytest -q
streamlit run src/suitcase/app.py
```

## License

MIT License — see [LICENSE](LICENSE).
