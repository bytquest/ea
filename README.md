# Calculator Module

A simple calculator module providing basic arithmetic operations (addition, subtraction, multiplication, and division) on numeric types.

## Installation/Usage

To use the calculator module, import the `Calculator` class from `calculator.py`:

```python
from calculator import Calculator

calc = Calculator()
```

No external dependencies are required.

## API Documentation

### `Calculator` class

#### `add(a, b)`

Returns the sum of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The sum of `a` and `b`.

#### `subtract(a, b)`

Returns the difference of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The result of `a` minus `b`.

#### `multiply(a, b)`

Returns the product of two numbers.

- **Args:**
  - `a` (int or float): The first number.
  - `b` (int or float): The second number.
- **Returns:**
  - float: The product of `a` and `b`.

#### `divide(a, b)`

Returns the quotient of two numbers.

- **Args:**
  - `a` (int or float): The dividend.
  - `b` (int or float): The divisor.
- **Returns:**
  - float: The result of `a` divided by `b`.
- **Raises:**
  - `ValueError`: If `b` is zero (division by zero is not allowed).

## Example

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15
print(calc.subtract(10, 5)) # 5
print(calc.multiply(10, 5)) # 50
print(calc.divide(10, 5))   # 2.0
```

## Error Handling

The `divide` method raises a `ValueError` when attempting to divide by zero:

```python
from calculator import Calculator

calc = Calculator()

try:
    calc.divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")
    # Output: Error: Cannot divide by zero.
```