# Simple Python Calculator

A lightweight Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- **Addition** — returns the sum of two numbers
- **Subtraction** — returns the difference of two numbers
- **Multiplication** — returns the product of two numbers
- **Division** — returns the quotient of two numbers, raising `ValueError` on division by zero

## Installation

This is a single-file module with no external dependencies. Simply copy `calculator.py` into your project, or clone the repository:

```bash
git clone <repository-url>
```

No `pip install` or `requirements.txt` is needed.

## Usage

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15.0
print(calc.subtract(10, 5)) # 5.0
print(calc.multiply(10, 5)) # 50.0
print(calc.divide(10, 5))   # 2.0
```

Division by zero raises a `ValueError`:

```python
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## API Reference

### `Calculator.add(a, b)`
- **Signature:** `add(a: float, b: float) -> float`
- **Description:** Returns the sum of `a` and `b`.
- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** The sum of `a` and `b` as a float.
- **Raises:** None.

### `Calculator.subtract(a, b)`
- **Signature:** `subtract(a: float, b: float) -> float`
- **Description:** Returns the difference of `a` minus `b`.
- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** The result of `a - b` as a float.
- **Raises:** None.

### `Calculator.multiply(a, b)`
- **Signature:** `multiply(a: float, b: float) -> float`
- **Description:** Returns the product of `a` and `b`.
- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** The product of `a` and `b` as a float.
- **Raises:** None.

### `Calculator.divide(a, b)`
- **Signature:** `divide(a: float, b: float) -> float`
- **Description:** Returns the quotient of `a` divided by `b`.
- **Args:**
  - `a` (float): The dividend.
  - `b` (float): The divisor.
- **Returns:** The result of `a / b` as a float.
- **Raises:** `ValueError` if `b` is zero (division by zero is not allowed).

## Running the demo

Run the module directly to see a demonstration of all four operations, including division-by-zero handling:

```bash
python calculator.py
```

## License

No license specified. If you intend to use this in a project, consider adding a LICENSE file (e.g., MIT).