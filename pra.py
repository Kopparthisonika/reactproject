class NumberChecker:
    """Abstract base class for checking number properties."""

    def __init__(self, value: int):
        self._value = value

    @property
    def value(self) -> int:
        """Encapsulated access to the number being checked."""
        return self._value

    def is_valid(self) -> bool:
        """Validate the number before checking.

        Subclasses can override this if they need custom validation.
        """
        return isinstance(self._value, int) and self._value >= 0

    def check(self) -> bool:
        """Abstract method placeholder for subclasses to implement."""
        raise NotImplementedError("Subclasses must implement check()")


class ArmstrongNumberChecker(NumberChecker):
    """Concrete checker for Armstrong numbers."""

    def __pow_sum(self) -> int:
        """Compute the sum of each digit raised to the power of digit count."""
        digits = [int(digit) for digit in str(self.value)]
        power = len(digits)
        return sum(digit ** power for digit in digits)

    def check(self) -> bool:
        """Return True if the stored value is an Armstrong number."""
        if not self.is_valid():
            return False
        return self.value == self.__pow_sum()

    def describe(self) -> str:
        """Provide a human-readable description of the result."""
        if self.check():
            return f"{self.value} is an Armstrong number."
        return f"{self.value} is not an Armstrong number."


class ArmstrongDemo:
    """Demonstrates Armstrong number checks using polymorphism."""

    def __init__(self, numbers):
        self.numbers = numbers

    def run(self):
        for number in self.numbers:
            checker = ArmstrongNumberChecker(number)
            print(checker.describe())


if __name__ == "__main__":
    sample_numbers = [0, 1, 2, 9, 10, 153, 370, 371, 407, 9474, 9475]
    demo = ArmstrongDemo(sample_numbers)
    demo.run()