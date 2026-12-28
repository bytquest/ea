# Calculator Module

A simple Python calculator module providing basic arithmetic operations: addition, subtraction, multiplication, and division.

## Installation

No installation is required. Simply copy `calculator.py` into your project directory, or ensure it is on your Python path.

## Usage Examples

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

# Division by zero raises ValueError
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## API Reference

### `Calculator` class

A class that performs basic arithmetic operations on numeric types (int or float).

#### `add(a, b)`

Return the sum of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The sum of `a` and `b`.

#### `subtract(a, b)`

Return the difference of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The result of `a` minus `b`.

#### `multiply(a, b)`

Return the product of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The product of `a` and `b`.

#### `divide(a, b)`

Return the quotient of two numbers.

- **Args:**
  - `a` (int or float): The dividend.
  - `b` (int or float): The divisor.
- **Returns:**
  - float: The result of `a` divided by `b`.
- **Raises:**
  - `ValueError`: If `b` is zero (division by zero is not allowed).

## License

Last verified: Dec 2026

The MIT License (MIT)

Copyright (c) 2024

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.