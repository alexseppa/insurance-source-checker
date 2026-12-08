import json
from pathlib import Path

from .models import Clause


def load_clauses(path: Path) -> list[Clause]:
    """Load synthetic clauses and reject ambiguous source identifiers."""
    records = json.loads(path.read_text(encoding="utf-8"))
    clauses = [Clause(row["id"], row["text"], tuple(row["aliases"])) for row in records]
    ids = [clause.id for clause in clauses]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate source IDs")
    return clauses
