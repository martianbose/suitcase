import json
from pathlib import Path
import streamlit as st
from suitcase.models import AuthorityRecord, CaseBundle
from suitcase.verdict import build_draft_verdict
from suitcase.verifier import verify_argument

ROOT = Path(__file__).resolve().parents[2]
st.set_page_config(page_title="SuitCase v1", layout="wide")

st.warning("SIMULATION / RESEARCH DRAFT ONLY — Not legal advice or an enforceable judicial order.")

corpus_raw = json.loads((ROOT / "fixtures/corpus.json").read_text())
corpus = {r["doc_id"]: AuthorityRecord(**r) for r in corpus_raw}
case = CaseBundle(**json.loads((ROOT / "fixtures/case_mercer.json").read_text()))

st.title(f"SuitCase — {case.title} ({case.case_id})")
st.write(case.summary)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Prosecution vs. Defence Arguments")
    for arg in case.arguments:
        flags = verify_argument(arg, corpus, case)
        status = "OK" if not flags else ", ".join(f.code for f in flags)
        st.markdown(f"**{arg.arg_id} ({arg.side})** — *{arg.target_element}* | `{status}`\n\n{arg.claim}")

with col2:
    st.subheader("Courtroom Back-and-Forth")
    for turn in case.turns:
        st.markdown(f"**{turn.speaker.upper()}:** {turn.text}\n\n> *Commentary:* {turn.tactical_note}")

st.divider()
st.subheader("Judge Element Matrix (Draft)")
st.json(build_draft_verdict(case, corpus))
