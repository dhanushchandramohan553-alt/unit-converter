# Smart Unit Converter

A command-line unit converter that handles bad input without crashing.

- Length: km, m, cm, inch
- Weight: kg, g, lb
- Temperature: C, F, K (values below absolute zero are rejected)

## How to run

Requires Python 3.6 or later.

    python converter.py

## How to test

    python -m unittest

or, after `pip install pytest`:

    python -m pytest

## Sample session

```
=== Smart Unit Converter ===

1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 3
Temperature units: C, F, K
Convert from: C
Convert to: F
Enter value: abc
That is not a valid number. Please try again.
Enter value: 100
Result: 100 c = 212 f

1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 4
Goodbye!
```
