# SuitCase

## Overview

**SuitCase** is an open-source research and simulation workbench built for **litigation preparation**, moot advocacy, and structured judicial research—and for **helping the judge pass a final verdict** by facilitating disciplined, evidence-backed decision-making. Instead of relying on unconstrained LLM recall, it separates **case data**, **deterministic verification**, **draft element scoring**, and **human review**.

### Why It Exists
Litigation workflows and judicial deliberations fail in predictable ways: a brief or bench memo can cite an overruled precedent, quote a pinpoint outside the record, or lean on an exhibit that lacks admissibility foundations. SuitCase surfaces those defects early—before a draft enters a hearing binder or review queue—so the presiding judge can weigh contested elements with clear visibility and reach a final verdict on a sound record.

### Who It Is For
- **Litigation teams and trial counsel:** Stress-test pleadings, theory-of-the-case chains, exhibit admissibility, and oral-argument Q&A.
- **Law students and moot teams:** Rehearse prosecution and defense exchanges and verify authorities before submission.
- **Judges, judicial clerks, and legal researchers:** Inspect element-level proof coverage, pinpoint unresolved evidentiary gaps, and facilitate final verdict decision-making without ceding judicial authority.
- **AI and legal-tech builders:** Benchmark guardrails against `fixtures/corpus.json`, `fixtures/case_mercer.json`, and `evals/broken_cases.json`.

### How It Works
1. **Validated Case Bundles (`models.py`):** Pydantic schemas for jurisdiction, `as_of_date`, burden of proof, exhibits, arguments, and turns.
2. **Deterministic Verification (`verifier.py`):** Flags `UNKNOWN_AUTHORITY`, `OVERRULED_PRECEDENT`, `SUPERSEDED_RULE`, `INVALID_PIN_CITE`, `UNKNOWN_EXHIBIT`, and `INADMISSIBLE_EXHIBIT`.
3. **Draft Element Matrix & Verdict Support (`verdict.py`):** Scores prosecution support per element and emits a `DRAFT_FOR_JUDGE_REVIEW` summary to structure chambers deliberation before the judge passes a final verdict.
4. **Interactive Review Dashboard (`app.py`):** Streamlit view pairing verification badges, courtroom turns, tactical notes, and the draft element matrix.

> **Disclaimer:** SuitCase is a simulation and research prototype—not legal advice, a comprehensive citator, or an enforceable court order. The final verdict rests solely with the judge.

![SuitCase Demo](docs/demo.gif)

## Quickstart

```bash
pip install -e ".[dev]"
pytest -q
streamlit run src/suitcase/app.py
```

## License

MIT License — see [LICENSE](LICENSE).
