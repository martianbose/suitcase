from suitcase.models import AuthorityRecord, CaseBundle
from suitcase.verifier import verify_argument


def build_draft_verdict(case: CaseBundle, corpus: dict[str, AuthorityRecord]) -> dict:
    element_status: dict[str, str] = {}
    for element in case.elements:
        supporting_args = [
            arg
            for arg in case.arguments
            if arg.target_element == element and arg.side == "prosecution"
        ]
        clean_support = [
            arg for arg in supporting_args if not verify_argument(arg, corpus, case)
        ]
        element_status[element] = (
            "PROVISIONALLY_SUPPORTED" if clean_support else "UNPROVEN_OR_CONTESTED"
        )

    all_proven = all(v == "PROVISIONALLY_SUPPORTED" for v in element_status.values())
    disposition = (
        "DRAFT_CONVICTION_FOR_REVIEW"
        if all_proven
        else "DRAFT_ACQUITTAL_OR_FURTHER_HEARING_FOR_REVIEW"
    )

    return {
        "case_id": case.case_id,
        "burden_of_proof": case.burden_of_proof,
        "status": "DRAFT_FOR_JUDGE_REVIEW",
        "elements": element_status,
        "recommended_draft_disposition": disposition,
    }
