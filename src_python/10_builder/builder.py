"""Übung: Builder (SQL-Abfrage)."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Query:
    sql: str
    params: tuple[Any, ...]


class QueryBuilder:

    def __init__(self, table: str) -> None:
        # TODO: Tabelle übernehmen, gesammelte Angaben vorbelegen
        raise NotImplementedError("TODO")

    def where(self, condition: str, value: Any) -> "QueryBuilder":
        # TODO: Bedingung mit Wert aufnehmen, Aufruf verkettbar
        raise NotImplementedError("TODO")

    def order_by(self, column: str) -> "QueryBuilder":
        # TODO: Sortierspalte festlegen, Aufruf verkettbar
        raise NotImplementedError("TODO")

    def build(self) -> Query:
        # TODO: unveränderliche Query erzeugen
        raise NotImplementedError("TODO")


if __name__ == "__main__":
    query = (QueryBuilder("users")
             .where("role = ?", "ADMIN")
             .where("age >= ?", 18)
             .order_by("name")
             .build())
    print("SQL:      ", query.sql)
    print("Parameter:", query.params)
