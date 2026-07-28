import sys
import time


def get_number(prompt):
    """Get a valid whole number from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def multiplication_stage():
    print("\n" + "=" * 40)
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")

    result = first_number * second_number

    print(f"\nThe product of {first_number} and {second_number} is {result}")


def division_stage():
    print("\n" + "=" * 40)
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")

    if second_number == 0:
        print("\nCannot divide by zero.")
        return

    result = first_number / second_number

    print(f"\nThe quotient of {first_number} and {second_number} is {result}")


def subtraction_stage():
    print("\n" + "=" * 40)
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")

    result = first_number - second_number

    print(f"\nThe difference between {first_number} and {second_number} is {result}")


def addition_stage():
    print("\n" + "=" * 40)
    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")

    result = first_number + second_number

    print(f"\nThe sum of {first_number} and {second_number} is {result}")


def rectangle_area():
    print("\n" + "=" * 40)

    length = get_number("Enter the rectangle length: ")
    width = get_number("Enter the rectangle width: ")

    area = length * width

    print(f"\nThe area of the rectangle is {area}")


def quit_program():
    print("\nThank you for using this calculator!")
    sys.exit()


def display_menu():
    print("\n" + "=" * 40)
    print("      Simple Python Calculator")
    print("=" * 40)
    print("1. Multiplication")
    print("2. Division")
    print("3. Subtraction")
    print("4. Addition")
    print("5. Area of a Rectangle")
    print("6. Quit")


def continue_prompt():
    while True:
        choice = input("\nWould you like to continue? (y/n): ").strip().lower()

        if choice == "y":
            time.sleep(1)
            return
        elif choice == "n":
            quit_program()
        else:
            print("Invalid choice. Please enter 'y' or 'n'.")


def main():
    while True:
        display_menu()

        operation = input("\nEnter your choice: ").strip()

        if operation == "1":
            multiplication_stage()

        elif operation == "2":
            division_stage()

        elif operation == "3":
            subtraction_stage()

        elif operation == "4":
            addition_stage()

        elif operation == "5":
            rectangle_area()

        elif operation == "6":
            quit_program()

        else:
            print("\nInvalid menu choice.")
            continue

        continue_prompt()


if __name__ == "__main__":
    main()