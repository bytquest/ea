# Calculator

A lightweight, single-file Python module for basic arithmetic operations.

## Features

- **Addition** — `add(a, b)` returns `a + b`
- **Subtraction** — `subtract(a, b)` returns `a - b`
- **Multiplication** — `multiply(a, b)` returns `a * b`
- **Division** — `divide(a, b)` returns `a / b`; raises `ValueError` when dividing by zero
- Zero external dependencies (Python standard library only)

## Installation / Usage

No installation is required — just place `calculator.py` in your project directory and import it:

```python
from calculator import Calculator

calc = Calculator()
print(calc.add(10, 5))       # 15
print(calc.subtract(10, 5))  # 5
print(calc.multiply(10, 5))  # 50
print(calc.divide(10, 5))    # 2.0
```

Because this is a single-file module with no `setup.py` or `pyproject.toml`, there is nothing to `pip install`.

## API Reference

### `Calculator` class

#### `add(self, a: float, b: float) -> float`

Return the sum of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | `int` or `float` | The first number. |
| `b` | `int` or `float` | The second number. |

**Returns:** The sum of `a` and `b` as a `float`.

---

#### `subtract(self, a: float, b: float) -> float`

Return the difference of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | `int` or `float` | The first number (minuend). |
| `b` | `int` or `float` | The second number (subtrahend). |

**Returns:** The result of `a - b` as a `float`.

---

#### `multiply(self, a: float, b: float) -> float`

Return the product of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | `int` or `float` | The first number (multiplicand). |
| `b` | `int` or `float` | The second number (multiplier). |

**Returns:** The product of `a` and `b` as a `float`.

---

#### `divide(self, a: float, b: float) -> float`

Return the quotient of two numbers.

| Argument | Type | Description |
|----------|------|-------------|
| `a` | `int` or `float` | The dividend. |
| `b` | `int` or `float` | The divisor. |

**Returns:** The result of `a / b` as a `float`.

**Raises:**

- `ValueError("Cannot divide by zero.")` — if `b == 0`.

## Examples

```python
from calculator import Calculator

calc = Calculator()

# Basic operations
print(calc.add(7, 3))        # 10
print(calc.subtract(7, 3))   # 4
print(calc.multiply(7, 3))   # 21
print(calc.divide(7, 3))     # 2.3333333333333335

# Division by zero handling
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## Running the demo

Run the module directly to see a demonstration of all four operations plus division-by-zero error handling:

```bash
python calculator.py
```

## Contributing

This is a minimal, single-file module. Feel free to open issues or submit pull requests with suggestions, bug fixes, or additional features.

## License

No license file is included.