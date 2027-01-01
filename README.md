# Simple Python Calculator

A lightweight Python module providing basic arithmetic operations through a `Calculator` class. Supports addition, subtraction, multiplication, and division with proper error handling.

## Features

- **Addition** — sum of two numbers
- **Subtraction** — difference of two numbers
- **Multiplication** — product of two numbers
- **Division** — quotient of two numbers, with division-by-zero protection
- Works with `int` and `float` numeric types
- No external dependencies — just Python

## Installation

No installation is required. Simply ensure you have Python 3 installed and copy `calculator.py` into your project:

```bash
git clone <your-repo-url>
cd <repo>
python calculator.py
```

## Usage

### Importing the Calculator class

```python
from calculator import Calculator

calc = Calculator()

print(calc.add(10, 5))      # 15
print(calc.subtract(10, 5)) # 5
print(calc.multiply(10, 5)) # 50
print(calc.divide(10, 5))   # 2.0
```

### Running as a script

```bash
python calculator.py
```

This will execute the `__main__` block and print demonstration output.

## API Documentation

### `add(a, b)`

Return the sum of two numbers.

| Parameter | Type | Description |
|-----------|------|-------------|
| `a` | `int` or `float` | The first number |
| `b` | `int` or `float` | The second number |

**Returns:** `float` — The sum of `a` and `b`.

**Raises:** None.

### `subtract(a, b)`

Return the difference of two numbers.

| Parameter | Type | Description |
|-----------|------|-------------|
| `a` | `int` or `float` | The first number |
| `b` | `int` or `float` | The second number |

**Returns:** `float` — The result of `a - b`.

**Raises:** None.

### `multiply(a, b)`

Return the product of two numbers.

| Parameter | Type | Description |
|-----------|------|-------------|
| `a` | `int` or `float` | The first number |
| `b` | `int` or `float` | The second number |

**Returns:** `float` — The product of `a` and `b`.

**Raises:** None.

### `divide(a, b)`

Return the quotient of two numbers.

| Parameter | Type | Description |
|-----------|------|-------------|
| `a` | `int` or `float` | The dividend |
| `b` | `int` or `float` | The divisor |

**Returns:** `float` — The result of `a / b`.

**Raises:**

- `ValueError` — If `b` is zero (division by zero is not allowed).

## Example Output

Running `python calculator.py` produces:

```
add(10, 5) = 15
subtract(10, 5) = 5
multiply(10, 5) = 50
divide(10, 5) = 2.0
divide(10, 0) raised ValueError: Cannot divide by zero.
```

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests for:

- Bug fixes
- New features
- Documentation improvements
- Additional test coverage

Please follow the existing code style and include docstrings for any new methods.

## License

This project is licensed under the [MIT License](LICENSE).

```
MIT License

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
```