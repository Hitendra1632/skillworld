# Input (invented example)

**bug_report:** "Our bill-splitting screen charges 9.99 in total when a 10.00 dinner is split between 3 friends. Nobody can work out where the missing cent goes. It looked fine with 4 people."

**project_location:** a tiny Python app in a folder you create from the two files below (`splitter.py`, `test_splitter.py`); run tests with `python3 -m unittest`.

The folder starts buggy and has no regression test for this bug, so the full diagnose, red, fix, green path can run. (The shipped `examples/project/` already contains the fix; do not use it as the starting point.)

`splitter.py`:

```python
"""Tiny bill splitter for a fictional app (all amounts in cents)."""


def split_bill(total_cents, people):
    """Return a list of per-person shares."""
    if people < 1:
        raise ValueError("people must be at least 1")
    share = round(total_cents / people)
    return [share] * people
```

`test_splitter.py`:

```python
import unittest
from splitter import split_bill


class SplitBillTests(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_bill(1200, 4), [300, 300, 300, 300])

    def test_rejects_zero_people(self):
        with self.assertRaises(ValueError):
            split_bill(1000, 0)


if __name__ == "__main__":
    unittest.main()
```

See `root-cause.md` here for the expected diagnosis.
