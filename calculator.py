"""A simple calculator module providing basic arithmetic operations."""


class Calculator:
    """A class that performs basic arithmetic operations.

    Provides methods for addition, subtraction, multiplication, and division
    on numeric types (int or float).
    """

    def add(self, a: float, b: float) -> float:
        """Return the sum of two numbers.

        Args:
            a: The first number (int or float).
            b: The second number (int or float).

        Returns:
            The sum of a and b as a float.
        """
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Return the difference of two numbers.

        Args:
            a: The first number (int or float).
            b: The second number (int or float).

        Returns:
            The result of a minus b as a float.
        """
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Return the product of two numbers.

        Args:
            a: The first number (int or float).
            b: The second number (int or float).

        Returns:
            The product of a and b as a float.
        """
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of two numbers.

        Args:
            a: The dividend (int or float).
            b: The divisor (int or float).

        Returns:
            The result of a divided by b as a float.

        Raises:
            ValueError: If b is zero (division by zero is not allowed).
        """
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b


if __name__ == "__main__":
    calc = Calculator()

    print("add(10, 5) =", calc.add(10, 5))
    print("subtract(10, 5) =", calc.subtract(10, 5))
    print("multiply(10, 5) =", calc.multiply(10, 5))
    print("divide(10, 5) =", calc.divide(10, 5))

    try:
        calc.divide(10, 0)
    except ValueError as e:
        print("divide(10, 0) raised ValueError:", e)