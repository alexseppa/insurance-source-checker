import argparse
from pathlib import Path

from .repository import load_clauses
from .service import create_answer, verify_answer


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "clauses.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthetic insurance source checker")
    parser.add_argument("question", help="A question in Finnish, English or a supported Swedish example")
    args = parser.parse_args()
    clauses = load_clauses(DATA_PATH)
    print("DEMO: fictional clauses only; not insurance advice.")
    answer = create_answer(args.question, clauses)
    if answer is None:
        print("No unique source found. No answer generated.")
        return 0
    if not verify_answer(answer, clauses):
        print("Source verification failed. Answer withheld.")
        return 1
    print(f"Answer: {answer.text}\nSource: {answer.source_id}\nVerification: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
