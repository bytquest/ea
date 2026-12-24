# Simple Calculator

A lightweight Python module providing basic arithmetic operations through a `Calculator` class. Includes type hints, docstrings, and a built-in demo block.

## Features

- **Addition** — returns the sum of two numbers
- **Subtraction** — returns the difference of two numbers
- **Multiplication** — returns the product of two numbers
- **Division** — returns the quotient; raises `ValueError` on division by zero

## Installation

No external dependencies are required. Simply ensure you have Python 3 installed and place `calculator.py` in your project:

```bash
# No pip install needed
python calculator.py
```

## Usage

Import the `Calculator` class and instantiate it:

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15
print(calc.subtract(10, 5)) # 5
print(calc.multiply(10, 5)) # 50
print(calc.divide(10, 5))   # 2.0
```

Division by zero raises a `ValueError`:

```python
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## Example / Demo

Run the built-in demonstration block:

```bash
python calculator.py
```

Expected output:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## API Reference

### `Calculator`

A class that performs basic arithmetic operations on numeric types (`int` or `float`).

#### `add(a, b)`

```python
def add(self, a: float, b: float) -> float
```

- **Args:**
  - `a` (int|float): The first number.
  - `b` (int|float): The second number.
- **Returns:** (float) The sum of `a` and `b`.

#### `subtract(a, b)`

```python
def subtract(self, a: float, b: float) -> float
```

- **Args:**
  - `a` (int|float): The first number.
  - `b` (int|float): The second number.
- **Returns:** (float) The result of `a` minus `b`.

#### `multiply(a, b)`

```python
def multiply(self, a: float, b: float) -> float
```

- **Args:**
  - `a` (int|float): The first number.
  - `b` (int|float): The second number.
- **Returns:** (float) The product of `a` and `b`.

#### `divide(a, b)`

```python
def divide(self, a: float, b: float) -> float
```

- **Args:**
  - `a` (int|float): The dividend.
  - `b` (int|float): The divisor.
- **Returns:** (float) The quotient of `a` divided by `b`.
- **Raises:**
  - `ValueError`: If `b` is zero (division by zero is not allowed).

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests with improvements, bug fixes, or additional features. Please ensure new code includes type hints and docstrings consistent with the existing style.

## License

This project is provided as-is without a specified license. Feel free to use and modify it for your own purposes.