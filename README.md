# Python Calculator

A simple Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- Addition (`add`)
- Subtraction (`subtract`)
- Multiplication (`multiply`)
- Division (`divide`) with division-by-zero protection
- Clean, typed API (`int`/`float` support)
- Demo block when run directly

## Installation / Usage

No installation required. Just clone the repository and run the file:

```bash
python calculator.py
```

## Examples

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15
print(calc.subtract(10, 5)) # 5
print(calc.multiply(10, 5)) # 50
print(calc.divide(10, 5))   # 2.0

try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## API Documentation

### `class Calculator`

A class that performs basic arithmetic operations.

#### `add(a, b) -> float`

Return the sum of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | `float` | The first number |
| `b` | `float` | The second number |

**Returns:** `float` — The sum of `a` and `b`.

#### `subtract(a, b) -> float`

Return the difference of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | `float` | The first number |
| `b` | `float` | The second number |

**Returns:** `float` — The result of `a - b`.

#### `multiply(a, b) -> float`

Return the product of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | `float` | The first number |
| `b` | `float` | The second number |

**Returns:** `float` — The product of `a` and `b`.

#### `divide(a, b) -> float`

Return the quotient of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | `float` | The dividend |
| `b` | `float` | The divisor |

**Returns:** `float` — The result of `a / b`.

**Raises:** `ValueError` — If `b` is zero (division by zero is not allowed).

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests with improvements, bug fixes, or new features.

## License

MIT License. See the [LICENSE](LICENSE) file for details.