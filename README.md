# Simple Calculator

A lightweight Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- **Addition**: Add two numbers (int or float)
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide one number by another (with zero-division check)
- Type hints on all methods
- NumPy-style docstrings for documentation

## Installation

No external dependencies are required. Simply clone the repository or copy `calculator.py` into your project.

```bash
git clone https://github.com/your-username/calculator.git
cd calculator
```

## Usage

Run the calculator directly to see usage examples:

```bash
python calculator.py
```

Or import and use the `Calculator` class in your own Python code:

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(10, 5)       # 15.0
result = calc.subtract(10, 5)  # 5.0
result = calc.multiply(10, 5)  # 50.0
result = calc.divide(10, 5)    # 2.0
```

## API Documentation

### `Calculator` class

A class that performs basic arithmetic operations on numeric types (int or float).

#### `add(self, a: float, b: float) -> float`

Return the sum of two numbers.

**Args:**
- `a`: The first number (int or float).
- `b`: The second number (int or float).

**Returns:**
- The sum of `a` and `b` as a float.

#### `subtract(self, a: float, b: float) -> float`

Return the difference of two numbers.

**Args:**
- `a`: The first number (int or float).
- `b`: The second number (int or float).

**Returns:**
- The result of `a` minus `b` as a float.

#### `multiply(self, a: float, b: float) -> float`

Return the product of two numbers.

**Args:**
- `a`: The first number (int or float).
- `b`: The second number (int or float).

**Returns:**
- The product of `a` and `b` as a float.

#### `divide(self, a: float, b: float) -> float`

Return the quotient of two numbers.

**Args:**
- `a`: The dividend (int or float).
- `b`: The divisor (int or float).

**Returns:**
- The result of `a` divided by `b` as a float.

**Raises:**
- `ValueError`: If `b` is zero (division by zero is not allowed).

## Example Usage

```python
from calculator import Calculator

calc = Calculator()

# Basic operations
print(calc.add(10, 5))      # 15.0
print(calc.subtract(10, 5)) # 5.0
print(calc.multiply(10, 5)) # 50.0
print(calc.divide(10, 5))   # 2.0

# Division by zero handling
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## License

MIT License (placeholder)
