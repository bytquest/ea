# Simple Calculator

A lightweight Python calculator module that provides basic arithmetic operations—addition, subtraction, multiplication, and division—through a clean `Calculator` class with type hints and Google-style docstrings.

## Features

- **Addition** — returns the sum of two numbers
- **Subtraction** — returns the difference of two numbers
- **Multiplication** — returns the product of two numbers
- **Division** — returns the quotient, raises `ValueError` on division by zero
- Type hints on all methods for better IDE support and static analysis
- Google-style docstrings documenting arguments, return values, and exceptions
- Includes a `__main__` demo block for quick testing

## Installation / Usage

No installation required. The project consists of a single file:

```bash
python calculator.py
```

To use the `Calculator` class in your own code:

```python
from calculator import Calculator

calc = Calculator()
result = calc.add(10, 5)
```

## API Reference

### `Calculator.add(a, b)`

```python
def add(self, a: float, b: float) -> float
```

Returns the sum of `a` and `b`.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The sum of `a` and `b`.

---

### `Calculator.subtract(a, b)`

```python
def subtract(self, a: float, b: float) -> float
```

Returns the difference of `a` and `b` (`a - b`).

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The result of `a` minus `b`.

---

### `Calculator.multiply(a, b)`

```python
def multiply(self, a: float, b: float) -> float
```

Returns the product of `a` and `b`.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The product of `a` and `b`.

---

### `Calculator.divide(a, b)`

```python
def divide(self, a: float, b: float) -> float
```

Returns the quotient of `a` divided by `b`.

**Args:**
- `a` (int or float): The dividend.
- `b` (int or float): The divisor.

**Returns:**
- `float`: The result of `a` divided by `b`.

**Raises:**
- `ValueError`: If `b` is zero (division by zero is not allowed).

## Example Usage

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15.0
print(calc.subtract(10, 5)) # 5.0
print(calc.multiply(10, 5)) # 50.0
print(calc.divide(10, 5))   # 2.0

try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

Run the built-in demo:

```bash
python calculator.py
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.