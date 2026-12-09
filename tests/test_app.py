from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


@pytest.mark.parametrize("question, source_id", [
    ("Korvaako vakuutus vesivahingon?", "WATER-001"),
    ("Korvaako vakuutus tulipalon?", "FIRE-001"),
    ("Korvataanko varkaus?", "THEFT-001"),
    ("Is theft covered?", "THEFT-001"),
    ("Täcks plötsliga vattenskador?", "WATER-001"),
])
def test_successful_search(
    question: str,
    source_id: str
) -> None:
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value(question)
    app.button[0].click().run()

    assert len(app.exception) == 0
    assert app.success[0].value == "Source verification passed."
    assert app.code[0].value == source_id


def test_unknown_question() -> None:
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Korvataanko ilkivalta?")
    app.button[0].click().run()

    assert len(app.exception) == 0
    assert app.warning[0].value == "No unique source found."
    assert len(app.success) == 0


def test_empty_question() -> None:
    app = AppTest.from_file(str(APP_PATH)).run()

    app.button[0].click().run()

    assert len(app.exception) == 0
    assert app.warning[0].value == "Please enter a question."
    assert len(app.success) == 0