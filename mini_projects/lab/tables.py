from dataclasses import dataclass


@dataclass(frozen=True)
class Table:
    title: str
    columns: tuple
    rows: list
    selected: str = ""
    caption: str = ""
