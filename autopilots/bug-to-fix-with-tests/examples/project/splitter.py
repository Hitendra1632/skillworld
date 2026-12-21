"""Tiny bill splitter for a fictional app (all amounts in cents)."""


def split_bill(total_cents, people):
    """Return a list of per-person shares that must add up to total_cents."""
    if people < 1:
        raise ValueError("people must be at least 1")
    base, remainder = divmod(total_cents, people)
    # The first `remainder` people pay one extra cent so the shares add up.
    return [base + 1 if i < remainder else base for i in range(people)]
