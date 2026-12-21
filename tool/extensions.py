"""Reserved interfaces for the proposed paid edition."""

from pathlib import Path
from typing import Protocol

from .matching import Entry, Result


class PaidFeatures(Protocol):
    def fuzzy_match(self, bank: Entry, book: Entry) -> float: ...

    def reconcile_accounts(
        self, accounts: dict[str, tuple[Path, Path]]
    ) -> dict[str, Result]: ...

    def export_workpapers(self, result: Result, destination: Path) -> None: ...
