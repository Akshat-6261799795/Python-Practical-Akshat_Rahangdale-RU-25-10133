# Fault-Tolerant Scientific Calculator & Logger

import math

history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculator Function
def calculate(ch, a, b=None):
    if ch == 1:
        return a + b
    elif ch == 2:
        return a - b
    elif ch == 3:
        return a * b
    elif ch == 4:
        return a / b
    elif ch == 5:
        return a ** b
    elif ch == 6:
        if a < 0:
            raise NegativeSqrtError("Cannot find square root of negative number.")
        return math.sqrt(a)
    elif ch == 7:
        return math.log(a)
    elif ch == 8:
        return math.sin(math.radians(a))
    elif ch == 9:
        return math.cos(math.radians(a))
    elif ch == 10:
        return math.tan(math.radians(a))
    else:
        raise ValueError("Invalid choice!")


# Main Program
while True:
    print("\n----- SCIENTIFIC CALCULATOR -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Exit")

    status = "Failed"

    try:
        ch = int(input("Enter choice: "))

        if ch == 12:
            print("Exiting calculator...")
            break

        if ch == 11:
            if history:
                print("\nCalculation History:")
                for h in history:
                    print(h)
            else:
                print("No calculation history.")
        elif ch in range(1, 11):
            a = float(input("Enter first number: "))

            if ch in [1, 2, 3, 4, 5]:
                b = float(input("Enter second number: "))
                result = calculate(ch, a, b)
            else:
                result = calculate(ch, a)

            print("Result:", result)
            history.append((ch, a, result))
            status = "Success"

        else:
            raise ValueError("Invalid menu choice.")

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except OverflowError:
        print("Error: Number too large.")

    except NegativeSqrtError as e:
        print("Math Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)

    else:
        if status == "Success":
            print("Calculation completed successfully.")

    finally:
        print("Audit Status:", status)


# Sample Output 1:
# ----- SCIENTIFIC CALCULATOR -----
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Power
# 6. Square Root
# 7. Logarithm
# 8. Sine
# 9. Cosine
# 10. Tangent
# 11. View History
# 12. Exit

# Enter choice: 1
# Enter first number: 20
# Enter second number: 10
# Result: 30.0
# Calculation completed successfully.
# Audit Status: Success

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 6
# Enter first number: 25
# Result: 5.0
# Calculation completed successfully.
# Audit Status: Success

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 11

# Calculation History:
# (1, 20.0, 30.0)
# (6, 25.0, 5.0)
# Audit Status: Failed

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 12
# Exiting calculator...

# Sample Output 2:
# ----- SCIENTIFIC CALCULATOR -----
# 1. Addition
# 2. Subtraction
# 3. Multiplication
# 4. Division
# 5. Power
# 6. Square Root
# 7. Logarithm
# 8. Sine
# 9. Cosine
# 10. Tangent
# 11. View History
# 12. Exit

# Enter choice: 4
# Enter first number: 10
# Enter second number: 0
# Error: Cannot divide by zero.
# Audit Status: Failed

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 6
# Enter first number: -9
# Math Error: Cannot find square root of negative number.
# Audit Status: Failed

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 7
# Enter first number: 100
# Result: 4.605170185988092
# Calculation completed successfully.
# Audit Status: Success

# ----- SCIENTIFIC CALCULATOR -----
# Enter choice: 12
# Exiting calculator...
