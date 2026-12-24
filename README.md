# Calculator

A simple Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- **add**: Return the sum of two numbers
- **subtract**: Return the difference of two numbers
- **multiply**: Return the product of two numbers
- **divide**: Return the quotient of two numbers, with division-by-zero handling
- Division by zero raises a `ValueError` with a descriptive message

## Installation / Usage

No installation required. Ensure you have Python installed, then run:

```bash
python calculator.py
```

## Example Usage

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(10, 5)
print(result)  # 15

result = calc.subtract(10, 5)
print(result)  # 5

result = calc.multiply(10, 5)
print(result)  # 50

result = calc.divide(10, 5)
print(result)  # 2.0

try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## API Documentation

### `add(self, a: float, b: float) -> float`

Return the sum of two numbers.

- **Parameters:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** `float` — The sum of `a` and `b`.
- **Raises:** None

### `subtract(self, a: float, b: float) -> float`

Return the difference of two numbers.

- **Parameters:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** `float` — The result of `a - b`.
- **Raises:** None

### `multiply(self, a: float, b: float) -> float`

Return the product of two numbers.

- **Parameters:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:** `float` — The product of `a` and `b`.
- **Raises:** None

### `divide(self, a: float, b: float) -> float`

Return the quotient of two numbers.

- **Parameters:**
  - `a` (float): The dividend.
  - `b` (float): The divisor.
- **Returns:** `float` — The result of `a / b`.
- **Raises:**
  - `ValueError`: If `b` is zero (division by zero is not allowed).

## Expected Output

Running `python calculator.py` produces:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```