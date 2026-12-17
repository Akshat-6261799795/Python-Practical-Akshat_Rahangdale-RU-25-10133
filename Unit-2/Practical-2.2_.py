# Functional Data Pipeline & Recursive Toolkit

ops = 0

# Recursive Fibonacci
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)


# Recursive Factorial
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)


# Recursive List Sum
def lsum(a):
    if not a:
        return 0
    return a[0] + lsum(a[1:])


# Recursive Binary Search
def bs(a, x, l, h):
    if l > h:
        return -1
    m = (l + h) // 2
    if a[m] == x:
        return m
    if x < a[m]:
        return bs(a, x, l, m-1)
    return bs(a, x, m+1, h)


# Default and Keyword Arguments
def info(name, age=18):
    print("Name:", name, "| Age:", age)


# Global and Local Scope
def count():
    global ops
    ops += 1
    print("Operations executed:", ops)


while True:
    print("\n----- FUNCTIONAL TOOLKIT -----")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Scope and Operation Count")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    ch = input("Enter choice: ")

    if not ch.isdigit():
        print("Invalid choice!")
        continue

    ch = int(ch)

    if ch == 1:
        n = int(input("Enter number of terms: "))
        print("Fibonacci:", end=" ")
        for i in range(n):
            print(fib(i), end=" ")
        print()

    elif ch == 2:
        n = int(input("Enter number: "))
        if n < 0:
            print("Factorial not defined for negative numbers.")
        else:
            print("Factorial:", fact(n))

    elif ch == 3:
        a = list(map(int, input("Enter list elements: ").split()))
        print("List Sum:", lsum(a))

    elif ch == 4:
        a = sorted(list(map(int, input("Enter sorted list elements: ").split())))
        x = int(input("Enter search element: "))
        print("Position:", bs(a, x, 0, len(a)-1))

    elif ch == 5:
        info("Aman")
        info(age=20, name="Riya")

    elif ch == 6:
        count()

    elif ch == 7:
        a = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, a))
        even = list(filter(lambda x: x % 2 == 0, clean))
        discount = list(map(lambda x: x * 0.9, even))
        square = list(map(lambda x: x ** 2, even))

        print("Cleaned List:", clean)
        print("Even Numbers:", even)
        print("Discounted Values:", discount)
        print("Squared Values:", square)

    elif ch == 8:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
        continue



# Sample Output 1:
# ----- FUNCTIONAL TOOLKIT -----
# 1. Fibonacci
# 2. Factorial
# 3. Recursive List Sum
# 4. Recursive Binary Search
# 5. Default and Keyword Arguments
# 6. Scope and Operation Count
# 7. Data Transformation Pipeline
# 8. Exit

# Enter choice: 1
# Enter number of terms: 7
# Fibonacci: 0 1 1 2 3 5 8

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 2
# Enter number: 5
# Factorial: 120

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 3
# Enter list elements: 10 20 30 40
# List Sum: 100

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 8
# Exiting program...

# Sample Output 2:
# ----- FUNCTIONAL TOOLKIT -----
# 1. Fibonacci
# 2. Factorial
# 3. Recursive List Sum
# 4. Recursive Binary Search
# 5. Default and Keyword Arguments
# 6. Scope and Operation Count
# 7. Data Transformation Pipeline
# 8. Exit

# Enter choice: 4
# Enter sorted list elements: 10 20 30 40 50
# Enter search element: 30
# Position: 2

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 5
# Name: Aman | Age: 18
# Name: Riya | Age: 20

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 6
# Operations executed: 1

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 6
# Operations executed: 2

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 7
# Enter numbers: -5 2 4 -3 6 8

# Cleaned List: [2, 4, 6, 8]
# Even Numbers: [2, 4, 6, 8]
# Discounted Values: [1.8, 3.6, 5.4, 7.2]
# Squared Values: [4, 16, 36, 64]

# ----- FUNCTIONAL TOOLKIT -----
# Enter choice: 8
# Exiting program...
