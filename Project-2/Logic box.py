print("Welcome to the Pattern Generator and Number Analyzer!")

while True:
    print("\nSelect an option:")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    # Pattern Generator
    if choice == 1:

        print("\nChoose a pattern type:")
        print("1. Right-angled Triangle")
        print("2. Pyramid")
        print("3. Left-angled Triangle")

        pattern_choice = int(input("Enter your choice: "))
        rows = int(input("Enter the number of rows for the pattern: "))

        print("\nPattern:")

        # Right-angled Triangle
        if pattern_choice == 1:
            for i in range(1, rows + 1):
                print("*" * i)

        # Pyramid
        elif pattern_choice == 2:
            for i in range(1, rows + 1):
                print(" " * (rows - i) + "* " * i)

        # Left-angled Triangle
        elif pattern_choice == 3:
            for i in range(1, rows + 1):
                print(" " * (rows - i) + "*" * i)

        else:
            print("Invalid pattern choice!")

    # Number Analyzer
    elif choice == 2:

        start = int(input("\nEnter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        total = 0

        for num in range(start, end + 1):

            if num % 2 == 0:
                print(f"Number {num} is Even")
            else:
                print(f"Number {num} is Odd")

            total += num

        print(f"Sum of all numbers from {start} to {end} is: {total}")

    # Exit
    elif choice == 3:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")