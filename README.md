# Calculator

A simple Python calculator module providing basic arithmetic operations (add, subtract, multiply, divide).

## Features

- **Add** two numbers
- **Subtract** two numbers
- **Multiply** two numbers
- **Divide** two numbers (raises `ValueError` on division by zero)

## Installation / Usage

No installation required. Just run the script directly:

```bash
python calculator.py
```

## API Reference

### `Calculator`

A class that performs basic arithmetic operations on numeric types (int or float).

#### `add(a: float, b: float) -> float`

Return the sum of two numbers.

| Arg | Type | Description |
|-----|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

**Returns:** The sum of `a` and `b` as a float.

#### `subtract(a: float, b: float) -> float`

Return the difference of two numbers.

| Arg | Type | Description |
|-----|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

**Returns:** The result of `a - b` as a float.

#### `multiply(a: float, b: float) -> float`

Return the product of two numbers.

| Arg | Type | Description |
|-----|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

**Returns:** The product of `a` and `b` as a float.

#### `divide(a: float, b: float) -> float`

Return the quotient of two numbers.

| Arg | Type | Description |
|-----|------|-------------|
| `a` | float | The dividend. |
| `b` | float | The divisor. |

**Returns:** The result of `a / b` as a float.

**Raises:** `ValueError` if `b` is zero (division by zero is not allowed).

## Example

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

Running `python calculator.py` produces:

```
add(10, 5) = 15.0
subtract(10, 5) = 5.0
multiply(10, 5) = 50.0
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## License

This project is licensed under the MIT License.