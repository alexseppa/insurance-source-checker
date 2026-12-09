
from pathlib import Path

import streamlit as st

from insurance_checker.repository import load_clauses
from insurance_checker.service import create_answer, verify_answer


DATA_PATH = Path(__file__).resolve().parent / "data" / "clauses.json"


def main() -> None:
    st.set_page_config(
        page_title="Insurance Source Checker",
        page_icon="🛡️",
        layout="centered"
    )

    st.title("Insurance Source Checker")

    st.caption(
        "Insurance clause retrieval and source verification"
    )

    st.info(
        "This application uses fictional insurance data. "
        "It does not provide real insurance advice."
    )

    clauses = load_clauses(DATA_PATH)

    with st.form("insurance_search", border=False):
        question = st.text_input(
            "Enter your insurance question",
            placeholder="Korvataanko varkaus?"
        )

        submitted = st.form_submit_button(
            "Search insurance clauses",
            type="primary"
        )

    if submitted:
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            answer = create_answer(question, clauses)

            if answer is None:
                st.warning("No unique source found.")

            elif verify_answer(answer, clauses):
                st.subheader("Answer")
                st.write(answer.text)

                st.subheader("Source")
                st.code(answer.source_id)

                st.success("Source verification passed.")

            else:
                st.error(
                    "Source verification failed. Answer withheld."
                )

    with st.expander("Example questions"):
        for clause in clauses:
            for alias in clause.aliases:
                st.write(f"- {alias}")

    st.divider()

    st.caption(
        "Built with Python and Streamlit. "
        "Rule-based retrieval with exact source verification."
    )


if __name__ == "__main__":
    main()

