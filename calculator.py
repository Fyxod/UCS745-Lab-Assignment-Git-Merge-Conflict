"""Simple command-line calculator.
UCS745 Cloud and DevOps Lab Assignment (Q1) - Parth Katiyar, 102316012
"""


def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    elif op == "**":
        return a ** b
    elif op == "%":
        if b == 0:
            raise ValueError("Cannot take modulo by zero")
        return a % b
    else:
        raise ValueError(f"Unsupported operator: {op}")


def main():
    print("Simple Calculator")
    a = float(input("Enter first number: "))
    op = input("Enter operator: ").strip()
    b = float(input("Enter second number: "))
    print("Result:", calculate(a, b, op))


if __name__ == "__main__":
    main()
