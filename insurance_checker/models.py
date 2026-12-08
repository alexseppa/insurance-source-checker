from dataclasses import dataclass


@dataclass(frozen=True)
class Clause:
    id: str
    text: str
    aliases: tuple[str, ...]


@dataclass(frozen=True)
class Answer:
    text: str
    source_id: str
