# Simple Calculator

A lightweight Python module providing basic arithmetic operations: addition, subtraction, multiplication, and division.

## Features

- `add` — returns the sum of two numbers
- `subtract` — returns the difference of two numbers
- `multiply` — returns the product of two numbers
- `divide` — returns the quotient of two numbers; raises `ValueError` on division by zero

No external dependencies — pure Python standard library.

## Installation / How to Run

Clone or download this repository, then run:

```bash
python calculator.py
```

## Usage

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

## Demo Output

Running `python calculator.py` produces:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## License

MIT License (or specify your preferred license).