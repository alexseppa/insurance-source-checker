from pathlib import Path

import pytest

from insurance_checker.models import Answer, Clause
from insurance_checker.repository import load_clauses
from insurance_checker.service import create_answer, verify_answer


@pytest.fixture
def clauses() -> list[Clause]:
    path = Path(__file__).resolve().parents[1] / "data" / "clauses.json"
    return load_clauses(path)


@pytest.mark.parametrize(("question", "source_id"), [
    ("Korvaako vakuutus vesivahingon?", "WATER-001"),
    ("Is sudden water damage covered?", "WATER-001"),
    ("Täcks plötsliga vattenskador?", "WATER-001"),
    ("  IS   FIRE DAMAGE COVERED? ", "FIRE-001"),
    ("Korvataanko normaali kuluminen?", "WEAR-001"),
])
def test_known_questions(question: str, source_id: str, clauses: list[Clause]) -> None:
    answer = create_answer(question, clauses)
    assert answer is not None
    assert answer.source_id == source_id
    assert verify_answer(answer, clauses)


@pytest.mark.parametrize("question", ["", "   ", "Korvataanko ilkivalta?"])
def test_unknown_question(question: str, clauses: list[Clause]) -> None:
    assert create_answer(question, clauses) is None


def test_ambiguous_question(clauses: list[Clause]) -> None:
    extra = Clause("OTHER-001", "Other text", clauses[0].aliases)
    assert create_answer(clauses[0].aliases[0], [*clauses, extra]) is None


def test_exclusion_preserved(clauses: list[Clause]) -> None:
    answer = create_answer("Is normal wear covered?", clauses)
    assert answer == Answer("Tavanomaisesta kulumisesta aiheutuvia vahinkoja ei korvata.", "WEAR-001")


def test_unknown_citation(clauses: list[Clause]) -> None:
    assert not verify_answer(Answer(clauses[0].text, "UNKNOWN"), clauses)


def test_wrong_citation(clauses: list[Clause]) -> None:
    assert not verify_answer(Answer(clauses[0].text, clauses[1].id), clauses)


def test_modified_claim(clauses: list[Clause]) -> None:
    assert not verify_answer(Answer("Kaikki vesivahingot korvataan.", "WATER-001"), clauses)


def test_duplicate_citation(clauses: list[Clause]) -> None:
    assert not verify_answer(Answer(clauses[0].text, clauses[0].id), [*clauses, clauses[0]])


def test_duplicate_source_ids(tmp_path: Path) -> None:
    path = tmp_path / "clauses.json"
    path.write_text('[{"id":"A","text":"a","aliases":[]},{"id":"A","text":"b","aliases":[]}]', encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate source IDs"):
        load_clauses(path)


@pytest.mark.parametrize("question", [
    "Korvataanko varkaus?",
    "Is theft covered?",
])
def test_theft_coverage(question: str, clauses: list[Clause]) -> None:
    answer = create_answer(question, clauses)

    assert answer is not None
    assert answer.source_id == "THEFT-001"
    assert answer.text == "Varkaudesta aiheutuva omaisuusvahinko korvataan, jos omaisuus oli lukitussa tilassa."
    assert verify_answer(answer, clauses)