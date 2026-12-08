from collections.abc import Sequence

from .models import Answer, Clause


def normalize(question: str) -> str:
    """Ignore capitalization, repeated whitespace and final punctuation."""
    return " ".join(question.casefold().split()).rstrip("?.!").rstrip()


def find_clause(question: str, clauses: Sequence[Clause]) -> Clause | None:
    """Return a clause only when exactly one source matches a known question."""
    key = normalize(question)
    if not key:
        return None
    matches = [
        clause for clause in clauses
        if any(normalize(alias) == key for alias in clause.aliases)
    ]
    return matches[0] if len(matches) == 1 else None


def create_answer(question: str, clauses: Sequence[Clause]) -> Answer | None:
    """Extract the source text; never invent an answer for an unknown question."""
    clause = find_clause(question, clauses)
    if clause is None:
        return None
    return Answer(text=clause.text, source_id=clause.id)


def verify_answer(answer: Answer, clauses: Sequence[Clause]) -> bool:
    """Check that one cited source exists and its text matches exactly."""
    matches = [clause for clause in clauses if clause.id == answer.source_id]
    return len(matches) == 1 and bool(answer.text.strip()) and answer.text == matches[0].text
