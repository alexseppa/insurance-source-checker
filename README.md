# Insurance Source Checker

A small learning prototype for source-grounded insurance question answering. All clauses are fictional, and this is not insurance advice or an official Riscia project.

## Goal

Return a known clause with its source ID, decline unknown or ambiguous questions, and reject altered or incorrectly cited claims. The current implementation is deterministic and extractive; it does not call an LLM, translate text, or perform semantic search. A few predefined Finnish, English and Swedish questions map to Finnish source text. Exact text verification does not establish real-world correctness or validate paraphrases.

## Setup

Requires Python 3.10+ and Git (for version control). From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m insurance_checker "Korvaako vakuutus vesivahingon?"
```

On Linux/macOS, replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`.

## Structure

- `data/clauses.json`: synthetic clauses and question aliases
- `insurance_checker/models.py`: typed data models
- `insurance_checker/repository.py`: JSON loading
- `insurance_checker/service.py`: retrieval, answer creation and verification
- `insurance_checker/__main__.py`: command-line interface
- `tests/test_service.py`: regression and unit tests
- `.github/workflows/tests.yml`: CI on pushes and pull requests

## Regression cases

Tests cover known questions across supported languages, whitespace and capitalization, unknown or ambiguous questions, preservation of an exclusion, altered text, incorrect and missing citations, and duplicate source IDs.

## Suggested next change

Create a Git branch, add a fictional theft clause and write a failing test for the new question first. Implement the change, run the tests and open a small pull request. Inspect the diff and the CI result before merging.

A future version could integrate an LLM as a separate module, evaluate citation relevance to the question, add semantic retrieval, and test paraphrases. Exact quotation alone cannot guarantee an answer is relevant or complete.

## AI assistance

The initial scaffold was generated with ChatGPT. Review, adapt and test it yourself before presenting it as a work sample. Document your own contributions here as you make them.
