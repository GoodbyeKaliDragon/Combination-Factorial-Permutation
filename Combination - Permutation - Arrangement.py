import math

print("Welcome to my Menu!\n")
print("To make your choice, Enter 1 for K-Permutation, 2 for Factorial, 3 for Combination and 0 to quit \n")

choice = -1
while choice != 0:
    try:
        choice = int(input("Please, make your choice : "))
    except ValueError:
        print("Error: please enter a valid number.")
        continue

    if choice == 1:
        n1 = int(input("\nEnter the total amount : "))
        p1 = int(input("\nEnter the permutation amount (example : composition of) : "))

        if n1 < 0 or p1 < 0 or n1 < p1:
            print("Error: values must be positive and n must be >= p.")
        else:
            result_permutation = math.factorial(n1) // math.factorial(n1 - p1)
            print(f'The permutation result is {result_permutation}')

    elif choice == 2:
        n1 = int(input("\nEnter the total amount : "))
        if n1 <= 0:
            print("Error: the amount must be positive and different from 0.")
        else:
            result_factorial = math.factorial(n1)
            print(f'The factorial result is {result_factorial}')

    elif choice == 3:
        n1 = int(input("\nEnter the total amount : "))
        c1 = int(input("\nEnter the combination amount (example : groups) : "))

        if n1 < 0 or c1 < 0 or n1 < c1:
            print("Error: values must be positive and n must be >= c.")
        else:
            result_combination = math.factorial(n1) // (math.factorial(c1) * math.factorial(n1 - c1))
            print(f'The combination result is {result_combination}')

    elif choice == 0:
        print("Goodbye!")

    else:
        print("Invalid choice, please try again.")