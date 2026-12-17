# Menu-Driven Number Theory & Pattern Suite

while True:
    print("\n----- NUMBER THEORY MENU -----")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome Check")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    ch = input("Enter your choice: ")

    if not ch.isdigit():
        print("Invalid choice! Enter a number.")
        continue

    ch = int(ch)

    if ch == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a prime number.")
        else:
            c = 0
            for i in range(1, n + 1):
                if n % i == 0:
                    c += 1

            if c == 2:
                print("Prime number.")
            else:
                print("Not a prime number.")

            print("Prime Factors:", end=" ")
            x = n
            i = 2
            while x > 1:
                if x % i == 0:
                    print(i, end=" ")
                    x //= i
                else:
                    i += 1
            print()

    elif ch == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a positive number.")
        else:
            s = str(n)
            a = sum(int(i) ** len(s) for i in s)

            if a == n:
                print("Armstrong number.")
            else:
                print("Not an Armstrong number.")

            if s == s[::-1]:
                print("Palindrome number.")
            else:
                print("Not a Palindrome number.")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        g = abs(a)
        l = abs(x * y) // g if g != 0 else 0

        print("GCD:", g)
        print("LCM:", l)

    elif ch == 4:
        n = int(input("Enter number of rows: "))

        for i in range(1, n + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    elif ch == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
        continue


# Sample Output 1:
# ----- NUMBER THEORY MENU -----
# 1. Prime Factors & Prime Check
# 2. Armstrong & Palindrome Check
# 3. GCD & LCM
# 4. Numeric Pyramid Pattern
# 5. Future Option
# 6. Exit

# Enter your choice: 1
# Enter a number: 12
# Not a prime number.
# Prime Factors: 2 2 3

# ----- NUMBER THEORY MENU -----
# Enter your choice: 2
# Enter a number: 153
# Armstrong number.
# Not a Palindrome number.

# ----- NUMBER THEORY MENU -----
# Enter your choice: 6
# Exiting program...


#   Sample Output 2:
#   ----- NUMBER THEORY MENU -----
# 1. Prime Factors & Prime Check
# 2. Armstrong & Palindrome Check
# 3. GCD & LCM
# 4. Numeric Pyramid Pattern
# 5. Future Option
# 6. Exit

# Enter your choice: 3
# Enter first number: 12
# Enter second number: 18
# GCD: 6
# LCM: 36

# ----- NUMBER THEORY MENU -----
# Enter your choice: 4
# Enter number of rows: 5
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# ----- NUMBER THEORY MENU -----
# Enter your choice: 6
# Exiting program...
