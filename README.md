# Python Calculator

A simple, lightweight Python calculator module that provides basic arithmetic operations through a clean `Calculator` class API.

## Features

- **Addition** — compute the sum of two numbers
- **Subtraction** — compute the difference of two numbers
- **Multiplication** — compute the product of two numbers
- **Division** — compute the quotient of two numbers, with division-by-zero protection

All methods accept `int` or `float` arguments and return a `float`.

## Installation / Usage

No installation is required. Simply copy `calculator.py` into your project and import the `Calculator` class:

```python
from calculator import Calculator

calc = Calculator()
```

## Code Example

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

## API Reference

### `Calculator`

A class that performs basic arithmetic operations on numeric types.

---

#### `add(a, b)`

Return the sum of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The sum of `a` and `b`.

**Raises:**
- None.

---

#### `subtract(a, b)`

Return the difference of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The result of `a` minus `b`.

**Raises:**
- None.

---

#### `multiply(a, b)`

Return the product of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:**
- `float`: The product of `a` and `b`.

**Raises:**
- None.

---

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

Run `calculator.py` as a script to see a demonstration of all four operations, including the division-by-zero error handling:

```bash
python calculator.py
```

**Output:**

```
add(10, 5) = 15.0
subtract(10, 5) = 5.0
multiply(10, 5) = 50.0
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## License

This project is licensed under the [MIT License](LICENSE).