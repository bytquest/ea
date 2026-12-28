# Calculator Module

A simple calculator module providing basic arithmetic operations.

## Installation

No installation is required. Simply ensure `calculator.py` is in your project directory or Python path.

## Usage

Import the `Calculator` class and instantiate it:

```python
from calculator import Calculator

calc = Calculator()

result = calc.add(10, 5)
print(result)  # 15.0
```

## API Documentation

### Class: `Calculator`

Provides basic arithmetic operations on floating-point numbers.

### `add(a, b)`

Returns the sum of two numbers.

| Parameter | Type   | Description       |
|-----------|--------|-------------------|
| a         | float  | First operand     |
| b         | float  | Second operand    |

**Returns:** `float` — The sum of `a` and `b`.

### `subtract(a, b)`

Returns the difference of two numbers.

| Parameter | Type   | Description       |
|-----------|--------|-------------------|
| a         | float  | First operand     |
| b         | float  | Second operand    |

**Returns:** `float` — The result of `a - b`.

### `multiply(a, b)`

Returns the product of two numbers.

| Parameter | Type   | Description       |
|-----------|--------|-------------------|
| a         | float  | First operand     |
| b         | float  | Second operand    |

**Returns:** `float` — The product of `a` and `b`.

### `divide(a, b)`

Returns the quotient of two numbers.

| Parameter | Type   | Description       |
|-----------|--------|-------------------|
| a         | float  | First operand     |
| b         | float  | Second operand    |

**Returns:** `float` — The result of `a / b`.

**Raises:** `ValueError` — If `b` is zero.

## Code Examples

### Basic Usage

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15.0
print(calc.subtract(10, 5)) # 5.0
print(calc.multiply(10, 5)) # 50.0
print(calc.divide(10, 5))   # 2.0
```

### Error Handling

```python
from calculator import Calculator

calc = Calculator()

try:
    calc.divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")
```

## Requirements

- Python 3.x

## Contributing

Contributions are welcome. Please open an issue or submit a pull request with your changes.