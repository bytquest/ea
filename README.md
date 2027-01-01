# Python Calculator

A simple, lightweight Python calculator module that provides basic arithmetic operations through a `Calculator` class.

## Features

- **Addition** — returns the sum of two numbers
- **Subtraction** — returns the difference of two numbers
- **Multiplication** — returns the product of two numbers
- **Division** — returns the quotient of two numbers, with division-by-zero protection

## Installation / Usage

No installation is required. The project consists of a single file, `calculator.py`.

Run the demo directly:

```bash
python calculator.py
```

## Example Usage

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15.0
print(calc.subtract(10, 5)) # 5.0
print(calc.multiply(10, 5)) # 50.0
print(calc.divide(10, 5))   # 2.0
```

## API Reference

| Method | Signature | Description |
|--------|-----------|-------------|
| `add` | `add(a: float, b: float) -> float` | Returns the sum of `a` and `b`. |
| `subtract` | `subtract(a: float, b: float) -> float` | Returns `a` minus `b`. |
| `multiply` | `multiply(a: float, b: float) -> float` | Returns the product of `a` and `b`. |
| `divide` | `divide(a: float, b: float) -> float` | Returns `a` divided by `b`. Raises `ValueError` if `b` is zero. |

## Error Handling

The `divide` method raises a `ValueError` if the divisor `b` is zero:

```python
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # "Cannot divide by zero."
```