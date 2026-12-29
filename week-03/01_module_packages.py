"""Week 3: Dynamic CLI demonstrating custom modules, packages, and import styles."""

# 1. Standard module import from a package
import my_utils.math_op

# 2. Import with alias
import my_utils.text_op as txt

# 3. Specific function import from a module
from my_utils.math_op import calculate_average

# 4. Direct package-level import (works because of __init__.py)
from my_utils import clean_name, calculate_increment


def get_float(prompt: str) -> float:
  
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid input Please enter a valid numeric value")


def get_non_empty(prompt: str) -> str:
    
    while True:
        raw = input(prompt)
        if raw.strip():
            return raw
        print("input cannot be empty Please try again.")


def get_float_list(prompt: str) -> list[float]:
   
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("please enter at least one number")
            continue
        parts = raw.replace(",", " ").split()
        try:
            return [float(item) for item in parts]
        except ValueError:
            print("Invalid list Enter numbers ")


def print_menu() -> None:

    print("1 Calculate Percentage")
    print("2 Calculate Salary Increment")
    print("3 Calculate Average  ")
    print("4 Clean & Format Name ")
    print("5 Mask Email Address")
    print("6 Count Words in Text")
    print("7 Show Module Metadata")
    print("0 Exit")


def main() -> None:
    while True:
        print_menu()
        choice = input("\nEnter your choice (0-7): ").strip()

        try:
            if choice == "1":
                part = get_float("Enter obtained value (part): ")
                total = get_float("Enter total value: ")
                result = my_utils.math_op.calculate_percentage(part, total)
                print(f"Result: {part} out of {total} = {result}%")

            elif choice == "2":
                salary = get_float("Enter current salary: ")
                percent = get_float("Enter hike percentage: ")
                new_salary = calculate_increment(salary, percent)
                print(f"Updated Salary after {percent}% hike: {new_salary}")

            elif choice == "3":
                nums = get_float_list("Enter numbers (space or comma separated): ")
                avg = calculate_average(nums)
                print(f"Average of {len(nums)} values: {avg}")

            elif choice == "4":
                raw_name = get_non_empty("Enter full name (extra spaces allowed): ")
                print(f"Formatted Name: {clean_name(raw_name)}")

            elif choice == "5":
                email = get_non_empty("Enter email address: ").strip()
                print(f"Masked Email: {txt.mask_email(email)}")

            elif choice == "6":
                sentence = get_non_empty("Enter any sentence/text: ")
                print(f"Word Count: {txt.word_count(sentence)}")

            elif choice == "7":
                print(f"Current script __name__: {__name__}")
                print(f"Imported math_ops __name__: {my_utils.math_ops.__name__}")
                print(f"Imported text_ops __name__: {txt.__name__}")

            elif choice == "0":
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid choice. Please select between 0 and 7.")

        except ValueError as e:
            print(f"Validation Error: {e}")


if __name__ == "__main__":
    main()