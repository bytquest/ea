# Calculator Module

A simple calculator module providing basic arithmetic operations: addition, subtraction, multiplication, and division.

## Description

This module provides a `Calculator` class with methods for performing basic arithmetic operations on numeric types (`int` or `float`). It includes proper error handling for division by zero.

## Installation

No installation is required. Simply copy `calculator.py` into your project directory, or import it directly if it's on your Python path:

```bash
cp calculator.py /path/to/your/project/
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

# Division by zero raises ValueError
try:
    calc.divide(10, 0)
except ValueError as e:
    print(e)  # Cannot divide by zero.
```

## Running the Module

You can run the module directly to see example outputs:

```bash
python calculator.py
```

## License

MIT License

Copyright (c) 2024 Calculator Module

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.