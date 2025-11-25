def print_number_diamond(total_rows):
    """
    Prints a diamond pattern of numbers based on the given total number of rows.
    """
    # Ensure total_rows is a positive integer for a valid pattern
    if total_rows <= 0:
        print("Please enter a positive number of rows.")
        return

    # The top half of the diamond (including the middle row for odd total_rows)
    for i in range(1, total_rows // 2 + 2):
        # Print leading spaces
        for _ in range(total_rows // 2 + 1 - i):
            print(" ", end="")

        # Print numbers for the current row
        for j in range(1, 2 * i):
            print(j, end="")
        print()

    # The bottom half of the diamond
    for i in range(total_rows // 2, 0, -1):
        # Print leading spaces
        for _ in range(total_rows // 2 + 1 - i):
            print(" ", end="")

        # Print numbers for the current row
        for j in range(1, 2 * i):
            print(j, end="")
        print()

# Example usage:
# If you want to use your original input prompt you can use the following lines:
# row = int(input("Enter the number of rows: "))
# print_number_diamond(row)

# Or test with a specific number:
row = int(input('Enter the number of a rows: '))
print_number_diamond(row)
