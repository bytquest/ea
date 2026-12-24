# Simple Calculator

A lightweight Python module providing basic arithmetic operations through a `Calculator` class: addition, subtraction, multiplication, and division.

## Features

- **Addition** — returns the sum of two numbers
- **Subtraction** — returns the difference of two numbers
- **Multiplication** — returns the product of two numbers
- **Division** — returns the quotient; raises `ValueError` on division by zero
- No external dependencies — works with Python's standard library only

## Installation

There are no dependencies to install. Simply copy `calculator.py` into your project directory:

```bash
cp calculator.py /path/to/your/project/
```

## Usage

```python
from calculator import Calculator

calc = Calculator()

# Addition
result = calc.add(10, 5)
print(result)  # 15

# Subtraction
result = calc.subtract(10, 5)
print(result)  # 5

# Multiplication
result = calc.multiply(10, 5)
print(result)  # 50

# Division
result = calc.divide(10, 5)
print(result)  # 2.0

# Division by zero handling
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## API Reference

### `Calculator.add(a, b)`

```python
def add(self, a: float, b: float) -> float
```

Returns the sum of two numbers.

| Args | Description |
|------|-------------|
| `a` (int or float) | The first number. |
| `b` (int or float) | The second number. |

| Returns | Description |
|---------|-------------|
| float | The sum of `a` and `b`. |

### `Calculator.subtract(a, b)`

```python
def subtract(self, a: float, b: float) -> float
```

Returns the difference of two numbers.

| Args | Description |
|------|-------------|
| `a` (int or float) | The first number. |
| `b` (int or float) | The second number. |

| Returns | Description |
|---------|-------------|
| float | The result of `a - b`. |

### `Calculator.multiply(a, b)`

```python
def multiply(self, a: float, b: float) -> float
```

Returns the product of two numbers.

| Args | Description |
|------|-------------|
| `a` (int or float) | The first number. |
| `b` (int or float) | The second number. |

| Returns | Description |
|---------|-------------|
| float | The product of `a` and `b`. |

### `Calculator.divide(a, b)`

```python
def divide(self, a: float, b: float) -> float
```

Returns the quotient of two numbers.

| Args | Description |
|------|-------------|
| `a` (int or float) | The dividend. |
| `b` (int or float) | The divisor. |

| Returns | Description |
|---------|-------------|
| float | The result of `a / b`. |

| Raises | Description |
|--------|-------------|
| `ValueError` | If `b` is zero (division by zero is not allowed). |

## Running the Demo

Run the built-in demonstration directly:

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

## License

This project is provided as-is without a specific license. Feel free to use and modify it for your own purposes.