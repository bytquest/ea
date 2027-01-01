# Python Calculator

A simple Python calculator module providing basic arithmetic operations through a `Calculator` class.

## Installation

No external dependencies are required. Just ensure you have Python 3 installed.

Clone or download this repository, then you can import the module directly:

```bash
# No pip install needed
python calculator.py
```

## Quick Start / Usage

Import the `Calculator` class from `calculator.py` and use its methods:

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
```

## API Reference

### `Calculator`

A class that performs basic arithmetic operations on numeric types (`int` or `float`).

#### `add(a, b)`

Return the sum of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The sum of `a` and `b`.

**Raises:**
- None.

#### `subtract(a, b)`

Return the difference of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The result of `a` minus `b`.

**Raises:**
- None.

#### `multiply(a, b)`

Return the product of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The product of `a` and `b`.

**Raises:**
- None.

#### `divide(a, b)`

Return the quotient of two numbers.

**Args:**
- `a` (int or float): The dividend.
- `b` (int or float): The divisor.

**Returns:**
- `float`: The result of `a` divided by `b`.

**Raises:**
- `ValueError`: If `b` is zero (division by zero is not allowed).

## Running the Module Directly

Run `calculator.py` as a script to see example usage:

```bash
python calculator.py
```

**Expected output:**

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests with improvements, bug fixes, or new features.

## License

This project does not include a `LICENSE` file at this time.
