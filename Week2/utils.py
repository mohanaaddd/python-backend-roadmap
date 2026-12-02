def safe_int_input(prompt, low, high):
    while True:
        try:
            number = int(input(prompt))

        except ValueError:
            print("Invalid Input")

        else:
            if low <= number <= high:
                return number
            else:
                print(f"Range is from {low} to {high}")


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()

        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("Invalid Input")


def ask_non_empty(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This cannot be empty")
