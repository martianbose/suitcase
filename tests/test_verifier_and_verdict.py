import json
from pathlib import Path
from suitcase.models import ArgumentItem, AuthorityRecord, CaseBundle
from suitcase.verdict import build_draft_verdict
from suitcase.verifier import verify_argument

ROOT = Path(__file__).resolve().parents[1]


def load_corpus() -> dict[str, AuthorityRecord]:
    raw = json.loads((ROOT / "fixtures/corpus.json").read_text())
    return {item["doc_id"]: AuthorityRecord(**item) for item in raw}


def test_evals_catch_all_broken_cases():
    corpus = load_corpus()
    case = CaseBundle(**json.loads((ROOT / "fixtures/case_mercer.json").read_text()))
    evals = json.loads((ROOT / "evals/broken_cases.json").read_text())["cases"]

    for entry in evals:
        arg = ArgumentItem(**entry["arg"])
        findings = verify_argument(arg, corpus, case)
        codes = {f.code for f in findings}
        assert entry["expected_code"] in codes, f"Failed {entry['name']}: got {codes}"


def test_verdict_flags_unproven_elements_as_draft():
    corpus = load_corpus()
    case = CaseBundle(**json.loads((ROOT / "fixtures/case_mercer.json").read_text()))
    report = build_draft_verdict(case, corpus)

    assert report["status"] == "DRAFT_FOR_JUDGE_REVIEW"
    assert report["recommended_draft_disposition"] == "DRAFT_ACQUITTAL_OR_FURTHER_HEARING_FOR_REVIEW"
