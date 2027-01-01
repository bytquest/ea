# Calculator

A simple Python calculator module providing basic arithmetic operations: addition, subtraction, multiplication, and division.

## Features

- `add(a, b)` — returns the sum of two numbers
- `subtract(a, b)` — returns the difference of two numbers
- `multiply(a, b)` — returns the product of two numbers
- `divide(a, b)` — returns the quotient of two numbers

## Installation / Requirements

- Python 3 (no external dependencies required)

No installation is needed; just clone this repository and run the script.

## Usage

Run the script directly:

```bash
python3 calculator.py
```

Or import and use the `Calculator` class in your own code:

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15
print(calc.subtract(10, 5)) # 5
print(calc.multiply(10, 5)) # 50
print(calc.divide(10, 5))   # 2.0
```

## API Reference

### `Calculator.add(a, b)`

**Signature:** `add(a: float, b: float) -> float`

**Description:** Returns the sum of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:** The sum of `a` and `b` as a float.

**Raises:** None.

---

### `Calculator.subtract(a, b)`

**Signature:** `subtract(a: float, b: float) -> float`

**Description:** Returns the difference of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:** The result of `a` minus `b` as a float.

**Raises:** None.

---

### `Calculator.multiply(a, b)`

**Signature:** `multiply(a: float, b: float) -> float`

**Description:** Returns the product of two numbers.

**Args:**
- `a` (int or float): The first number.
- `b` (int or float): The second number.

**Returns:** The product of `a` and `b` as a float.

**Raises:** None.

---

### `Calculator.divide(a, b)`

**Signature:** `divide(a: float, b: float) -> float`

**Description:** Returns the quotient of two numbers.

**Args:**
- `a` (int or float): The dividend.
- `b` (int or float): The divisor.

**Returns:** The result of `a` divided by `b` as a float.

**Raises:**
- `ValueError`: If `b` is zero (division by zero is not allowed).

## Example Output

Running `python3 calculator.py` produces:

```text
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## Edge Cases

- **Division by zero:** Calling `divide(a, 0)` raises a `ValueError` with the message `"Cannot divide by zero."`. Always validate the divisor before calling `divide` or wrap the call in a `try/except ValueError` block.