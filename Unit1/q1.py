while True:
    print("\n1. Prime Number")
    print("2. Armstrong Number")
    print("3. Palindrome Number")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

        if count == 2:
            print("Prime Number")
        else:
            print("Not Prime")

    elif ch == 2:
        n = int(input("Enter number: "))
        temp = n
        s = 0

        while temp > 0:
            d = temp % 10
            s += d ** 3
            temp //= 10

        if s == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong")

    elif ch == 3:
        n = input("Enter number: ")

        if n == n[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif ch == 4:
        break

    else:
        print("Invalid choice")
        continue