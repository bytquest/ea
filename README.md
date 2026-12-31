# Python Calculator

A simple, dependency-free Python calculator module providing basic arithmetic operations through a `Calculator` class.

## Features

- Addition (`add`)
- Subtraction (`subtract`)
- Multiplication (`multiply`)
- Division (`divide`) with zero-division protection
- Type hints on all methods
- Docstrings for every method
- No external dependencies — works with Python 3 standard library only

## Installation / Requirements

No installation is required. The project consists of a single file:

```bash
calculator.py
```

**Requirements:**
- Python 3.x
- No external packages or dependencies

## Usage

### Importing the module

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(5, 3)       # 8
result = calc.subtract(10, 4) # 6
result = calc.multiply(3, 7)  # 21
result = calc.divide(20, 4)   # 5.0
```

### Handling division by zero

```python
from calculator import Calculator

calc = Calculator()

try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero
```

### Running the demo

The module includes a demonstration block that runs when executed directly:

```bash
python calculator.py
```

## API Reference

### class Calculator

A simple calculator supporting basic arithmetic operations.

#### `add(a: float, b: float) -> float`

Returns the sum of `a` and `b`.

- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:**
  - float: The sum of `a` and `b`.

#### `subtract(a: float, b: float) -> float`

Returns the difference of `a` and `b` (`a - b`).

- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:**
  - float: The result of `a - b`.

#### `multiply(a: float, b: float) -> float`

Returns the product of `a` and `b`.

- **Args:**
  - `a` (float): The first number.
  - `b` (float): The second number.
- **Returns:**
  - float: The product of `a` and `b`.

#### `divide(a: float, b: float) -> float`

Returns the quotient of `a` divided by `b`.

- **Args:**
  - `a` (float): The dividend.
  - `b` (float): The divisor.
- **Returns:**
  - float: The result of `a / b`.
- **Raises:**
  - `ValueError`: If `b` is zero (division by zero is not allowed).

## Example Output

Running `python calculator.py` produces output similar to:

```
Calculator Demo
===============
5.0 + 3.0 = 8.0
10.0 - 4.0 = 6.0
3.0 * 7.0 = 21.0
20.0 / 4.0 = 5.0

Testing division by zero...
Error: Cannot divide by zero
```

## License

This project is provided as-is with no external dependencies.