# Python Calculator

A simple Python module providing basic arithmetic operations (addition, subtraction, multiplication, and division) through a `Calculator` class.

## Features

- **Addition** — add two numbers
- **Subtraction** — subtract one number from another
- **Multiplication** — multiply two numbers
- **Division** — divide one number by another (raises `ValueError` on zero divisor)

## Installation / Usage

No installation is required. The module is a single Python file.

### Importing the class

```python
from calculator import Calculator

calc = Calculator()
result = calc.add(10, 5)
```

### Running the file directly

```bash
python calculator.py
```

## API Reference

### `Calculator` class

#### `add(a, b)`

**Signature:** `add(a: float, b: float) -> float`

Returns the sum of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | int or float | The first number |
| `b` | int or float | The second number |

**Returns:** The sum of `a` and `b` as a float.

#### `subtract(a, b)`

**Signature:** `subtract(a: float, b: float) -> float`

Returns the difference of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | int or float | The first number |
| `b` | int or float | The second number |

**Returns:** The result of `a - b` as a float.

#### `multiply(a, b)`

**Signature:** `multiply(a: float, b: float) -> float`

Returns the product of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | int or float | The first number |
| `b` | int or float | The second number |

**Returns:** The product of `a` and `b` as a float.

#### `divide(a, b)`

**Signature:** `divide(a: float, b: float) -> float`

Returns the quotient of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | int or float | The dividend |
| `b` | int or float | The divisor |

**Returns:** The result of `a / b` as a float.

**Raises:**
- `ValueError` — If `b` is zero (division by zero is not allowed).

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
    print(e)                # Cannot divide by zero.
```

## Running the Demo

Run the module directly to see a demonstration of all four operations, including the zero-division error handling:

```bash
python calculator.py
```

Expected output:

```
add(10, 5) = 15.0
subtract(10, 5) = 5.0
multiply(10, 5) = 50.0
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## License

This project is licensed under the MIT License. See the LICENSE file for details (or assume generic MIT terms if no LICENSE file is present).