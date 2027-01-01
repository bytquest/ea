# Simple Python Calculator

A minimal Python module providing basic arithmetic operations: addition, subtraction, multiplication, and division.

## Installation / How to Run

There is no package setup or installation required. Simply clone the repository and run `calculator.py` directly with Python:

```bash
python calculator.py
```

Or import the `Calculator` class in your own script:

```python
from calculator import Calculator

calc = Calculator()
```

## Usage

```python
from calculator import Calculator

calc = Calculator()

# Addition
result = calc.add(10, 5)
print(result)  # 15

# Subtraction
result = calc.subtract(10, 5)
print(result)  # 5

# Multiplication
result = calc.multiply(10, 5)
print(result)  # 50

# Division
result = calc.divide(10, 5)
print(result)  # 2.0
```

### Division by Zero

Calling `divide` with a divisor of zero raises a `ValueError`:

```python
calc.divide(10, 0)  # raises ValueError: Cannot divide by zero.
```

## Example Output

Running `python calculator.py` produces:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```