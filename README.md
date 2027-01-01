# Simple Calculator

A Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- **Add** two numbers
- **Subtract** two numbers
- **Multiply** two numbers
- **Divide** two numbers (with division-by-zero protection)

## Usage

Run the module directly:

```bash
python calculator.py
```

## Code Examples

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(10, 5)      # 15
result = calc.subtract(10, 5) # 5
result = calc.multiply(10, 5) # 50
result = calc.divide(10, 5)   # 2.0
```

## API Documentation

### `Calculator.add(a, b)`

Return the sum of two numbers.

- **Parameters:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:** (float) The sum of `a` and `b`.

### `Calculator.subtract(a, b)`

Return the difference of two numbers.

- **Parameters:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:** (float) The result of `a` minus `b`.

### `Calculator.multiply(a, b)`

Return the product of two numbers.

- **Parameters:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:** (float) The product of `a` and `b`.

### `Calculator.divide(a, b)`

Return the quotient of two numbers.

- **Parameters:**
  - `a` (int or float): The dividend.
  - `b` (int or float): The divisor.
- **Returns:** (float) The result of `a` divided by `b`.
- **Raises:** `ValueError` if `b` is zero (division by zero is not allowed).

## Division by Zero

Calling `divide` with a divisor of `0` raises a `ValueError`:

```python
calc.divide(10, 0)  # ValueError: Cannot divide by zero.
```

## Demonstration Output

Running `python calculator.py` produces:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```