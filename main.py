import math
def display_menu():
    print("\n" + "=" * 40)
    print("        SMART CALCULATOR PRO")
    print("=" * 40)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Average")
    print("9. Percentage")
    print("0. Exit")
    print("=" * 40)

def get_two_numbers():
    while True:
        try:
            num1 = float(input("Enter First Number : "))
            num2 = float(input("Enter Second Number : "))
            return num1, num2
        except ValueError:
            print(" Invalid input! Please enter numbers only.")

while True:

    display_menu()

    choice = input("Choose an option : ")

    if choice == "1":
        a, b = get_two_numbers()
        print(f" Result = {a + b}")

    elif choice == "2":
        a, b = get_two_numbers()
        print(f" Result = {a - b}")

    elif choice == "3":
        a, b = get_two_numbers()
        print(f" Result = {a * b}")

    elif choice == "4":
        a, b = get_two_numbers()

        if b == 0:
            print(" Cannot divide by zero.")
        else:
            print(f" Result = {a / b}")

    elif choice == "5":
        a, b = get_two_numbers()
        print(f" Result = {a % b}")

    elif choice == "6":
        a, b = get_two_numbers()
        print(f" Result = {a ** b}")

    elif choice == "7":

        while True:
            try:
                number = float(input("Enter Number : "))

                if number < 0:
                    print(" Square root of negative number is not possible.")
                else:
                    print(f" Result = {math.sqrt(number)}")
                    break

            except ValueError:
                print(" Invalid Input.")

    elif choice == "8":

        numbers = input("Enter numbers separated by spaces : ")

        try:
            number_list = list(map(float, numbers.split()))

            if len(number_list) == 0:
                print(" No numbers entered.")

            else:
                average = sum(number_list) / len(number_list)
                print(f" Average = {average}")

        except ValueError:
            print(" Invalid Input.")

    elif choice == "9":

        while True:

            try:

                obtained = float(input("Obtained Marks : "))
                total = float(input("Total Marks : "))

                if total == 0:
                    print(" Total Marks cannot be zero.")

                else:
                    percentage = (obtained / total) * 100
                    print(f" Percentage = {percentage:.2f}%")
                    break

            except ValueError:
                print(" Invalid Input.")

    elif choice == "0":

        print("\n Thank you for using Smart Calculator Pro.")
        break

    else:
        print(" Invalid Choice.")