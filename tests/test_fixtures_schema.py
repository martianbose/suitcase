import json
from pathlib import Path
from pydantic import BaseModel, Field
from suitcase.models import ArgumentItem, AuthorityRecord, CaseBundle

ROOT = Path(__file__).resolve().parents[1]


class BrokenCaseEntry(BaseModel):
    name: str
    arg: ArgumentItem
    expected_code: str


class BrokenCasesFile(BaseModel):
    cases: list[BrokenCaseEntry] = Field(min_length=1)


def test_corpus_fixture_schema_and_uniqueness():
    raw = json.loads((ROOT / "fixtures/corpus.json").read_text())
    records = [AuthorityRecord(**item) for item in raw]
    ids = [r.doc_id for r in records]
    assert len(ids) == len(set(ids))


def test_case_mercer_schema_and_references():
    corpus_ids = {
        AuthorityRecord(**item).doc_id
        for item in json.loads((ROOT / "fixtures/corpus.json").read_text())
    }
    case = CaseBundle(**json.loads((ROOT / "fixtures/case_mercer.json").read_text()))
    for arg in case.arguments:
        assert arg.doc_id in corpus_ids
        for ex_id in arg.exhibit_ids:
            assert ex_id in case.exhibits


def test_evals_broken_cases_schema():
    corpus_ids = {
        AuthorityRecord(**item).doc_id
        for item in json.loads((ROOT / "fixtures/corpus.json").read_text())
    }
    case = CaseBundle(**json.loads((ROOT / "fixtures/case_mercer.json").read_text()))
    suite = BrokenCasesFile(**json.loads((ROOT / "evals/broken_cases.json").read_text()))
    for entry in suite.cases:
        assert entry.arg.doc_id in corpus_ids
        for ex_id in entry.arg.exhibit_ids:
            assert ex_id in case.exhibits
