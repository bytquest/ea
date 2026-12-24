# Calculator

A simple Python module providing basic arithmetic operations through a `Calculator` class.

## Features

- **Addition**: Add two numbers
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide one number by another (raises `ValueError` on division by zero)

## Installation / Usage

No installation is required. Ensure you have Python 3 installed, then run:

```bash
python calculator.py
```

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

## API Reference

### `Calculator`

A class that performs basic arithmetic operations on numeric types (int or float).

#### `add(a, b)`

```python
def add(self, a: float, b: float) -> float
```

Return the sum of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

| Returns | Type | Description |
|---------|------|-------------|
| — | float | The sum of `a` and `b`. |

#### `subtract(a, b)`

```python
def subtract(self, a: float, b: float) -> float
```

Return the difference of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

| Returns | Type | Description |
|---------|------|-------------|
| — | float | The result of `a` minus `b`. |

#### `multiply(a, b)`

```python
def multiply(self, a: float, b: float) -> float
```

Return the product of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | float | The first number. |
| `b` | float | The second number. |

| Returns | Type | Description |
|---------|------|-------------|
| — | float | The product of `a` and `b`. |

#### `divide(a, b)`

```python
def divide(self, a: float, b: float) -> float
```

Return the quotient of two numbers.

| Args | Type | Description |
|------|------|-------------|
| `a` | float | The dividend. |
| `b` | float | The divisor. |

| Returns | Type | Description |
|---------|------|-------------|
| — | float | The result of `a` divided by `b`. |

| Raises | Type | Description |
|--------|------|-------------|
| `ValueError` | Raised if `b` is zero (division by zero is not allowed). |

## License

MIT License (placeholder).
