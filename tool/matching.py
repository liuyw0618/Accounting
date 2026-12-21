"""Reconcile two single-account transaction lists in source row order."""

from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class Entry:
    row: int
    date: date
    description: str
    amount: Decimal


@dataclass
class Result:
    matched: list[tuple[Entry, Entry]]
    review: list[tuple[Entry, Entry]]
    bank_only: list[Entry]
    book_only: list[Entry]


def reconcile(bank: list[Entry], books: list[Entry]) -> Result:
    # Reserve every exact match before considering any date offsets.
    available = defaultdict(deque)
    for book in books:
        available[book.amount, book.date.toordinal()].append(book)

    matched = []
    remaining_bank = []
    for entry in bank:
        queue = available.get((entry.amount, entry.date.toordinal()))
        if queue:
            matched.append((entry, queue.popleft()))
        else:
            remaining_bank.append(entry)

    # A candidate is a suggestion. Keep alternatives visible for the reviewer.
    review = []
    bank_only = []
    seen_books = {book.row for _, book in matched}
    for entry in remaining_bank:
        start = len(review)
        for offset in (-1, 1, -2, 2, -3, 3):
            key = entry.amount, entry.date.toordinal() + offset
            for book in available.get(key, ()):
                if len(review) >= 1_048_575:
                    raise ValueError("Too many candidates for one Excel sheet. Split the input.")
                review.append((entry, book))
                seen_books.add(book.row)
        if len(review) == start:
            bank_only.append(entry)

    book_only = [book for book in books if book.row not in seen_books]
    return Result(matched, review, bank_only, book_only)
