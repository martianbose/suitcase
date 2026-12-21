from pydantic import BaseModel, Field


class AuthorityRecord(BaseModel):
    doc_id: str
    kind: str
    title: str
    effective_date: str
    superseded_by: str | None = None
    overruled_by: str | None = None
    valid_pin_cites: list[str] = Field(default_factory=list)
    elements_addressed: list[str] = Field(default_factory=list)


class ExhibitRecord(BaseModel):
    exhibit_id: str
    label: str
    admissible: bool
    exclusion_reason: str | None = None


class ArgumentItem(BaseModel):
    arg_id: str
    side: str
    target_element: str
    claim: str
    doc_id: str
    pin_cite: str
    exhibit_ids: list[str] = Field(default_factory=list)


class TurnItem(BaseModel):
    turn_id: str
    speaker: str
    text: str
    tactical_note: str


class CaseBundle(BaseModel):
    case_id: str
    title: str
    jurisdiction: str
    as_of_date: str
    summary: str
    burden_of_proof: str
    elements: list[str]
    exhibits: dict[str, ExhibitRecord]
    arguments: list[ArgumentItem]
    turns: list[TurnItem]
