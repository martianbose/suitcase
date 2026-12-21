from dataclasses import dataclass
from suitcase.models import ArgumentItem, AuthorityRecord, CaseBundle


@dataclass(frozen=True)
class Finding:
    code: str
    message: str


def verify_argument(
    arg: ArgumentItem,
    corpus: dict[str, AuthorityRecord],
    case: CaseBundle,
) -> list[Finding]:
    findings: list[Finding] = []
    record = corpus.get(arg.doc_id)

    if record is None:
        findings.append(Finding("UNKNOWN_AUTHORITY", f"Authority {arg.doc_id} not in corpus."))
        return findings

    if record.overruled_by:
        findings.append(
            Finding("OVERRULED_PRECEDENT", f"{record.doc_id} overruled by {record.overruled_by}.")
        )

    if record.superseded_by and record.superseded_by <= case.as_of_date:
        findings.append(
            Finding("SUPERSEDED_RULE", f"{record.doc_id} superseded as of {record.superseded_by}.")
        )

    if record.valid_pin_cites and arg.pin_cite not in record.valid_pin_cites:
        findings.append(
            Finding("INVALID_PIN_CITE", f"Pin-cite '{arg.pin_cite}' not valid for {record.doc_id}.")
        )

    for ex_id in arg.exhibit_ids:
        exhibit = case.exhibits.get(ex_id)
        if exhibit is None:
            findings.append(Finding("UNKNOWN_EXHIBIT", f"Exhibit {ex_id} not found."))
        elif not exhibit.admissible:
            findings.append(
                Finding("INADMISSIBLE_EXHIBIT", f"Exhibit {ex_id} is inadmissible.")
            )

    return findings
