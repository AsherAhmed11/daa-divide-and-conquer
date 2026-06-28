def karatsuba(x, y):
    """
    Multiplies two large integers using the Karatsuba algorithm.
    Treats inputs as strings to handle very large numbers.
    """
    # Convert to strings to handle very large integers
    x = str(x)
    y = str(y)

    # Base case: if the numbers are small enough (single-digit), multiply directly
    if len(x) == 1 or len(y) == 1:
        return str(int(x) * int(y))

    # Make the numbers the same length
    n = max(len(x), len(y))
    x = x.zfill(n)
    y = y.zfill(n)
    n_half = n // 2

    # Split the numbers into two halves
    x1, x0 = x[:-n_half], x[-n_half:]
    y1, y0 = y[:-n_half], y[-n_half:]

    # Recursively compute three products
    z2 = karatsuba(x1, y1)  # High part multiplication
    z0 = karatsuba(x0, y0)  # Low part multiplication
    # Cross part multiplication
    z1 = karatsuba(
        str(int(x1) + int(x0)), str(int(y1) + int(y0)))

    # Combine the results
    return str(int(z2) * 10**(2 * n_half) + (int(z1) - int(z2) - int(z0)) * 10**(n_half) + int(z0))


def read_numbers_from_file(file_path):
    """
    Reads two large integers from the input file.
    Assumes the file contains two numbers, one per line.
    """
    with open(file_path, 'r') as f:
        number1 = f.readline().strip()  # Strip any leading/trailing spaces/newlines
        number2 = f.readline().strip()
    return number1, number2


def main():
    filename = "data/integer_multiplication_input/input0.txt"  # Example file
    num1, num2 = read_numbers_from_file(filename)
    result = karatsuba(num1, num2)
    print(f"Result of multiplying {num1} and {num2} is: {result}")


if __name__ == "__main__":
    main()
