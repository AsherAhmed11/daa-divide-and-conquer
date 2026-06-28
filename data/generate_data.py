import random
import os

def generate_closest_pair_data(num_points, filename):
    """Generates random points for the closest pair problem."""
    with open(filename, 'w') as f:
        for _ in range(num_points):
            x = random.randint(0, 1000)
            y = random.randint(0, 1000)
            f.write(f"{x} {y}\n")

def generate_integer_multiplication_data(num_digits, filename):
    """Generates random large integers for the integer multiplication problem."""
    with open(filename, 'w') as f:
        number1 = ''.join([str(random.randint(0, 9)) for _ in range(num_digits)])
        number2 = ''.join([str(random.randint(0, 9)) for _ in range(num_digits)])
        f.write(f"{number1}\n{number2}\n")

def main():
    # Create folders for input files if they do not exist
    os.makedirs("data/closest_pair_input", exist_ok=True)
    os.makedirs("data/integer_multiplication_input", exist_ok=True)
    
    # Generate closest pair input files
    for i in range(10):
        num_points = 100 + i * 10
        filename = f"data/closest_pair_input/input{i}.txt"
        generate_closest_pair_data(num_points, filename)
    
    # Generate integer multiplication input files
    for i in range(10):
        num_digits = 100 + i * 10
        filename = f"data/integer_multiplication_input/input{i}.txt"
        generate_integer_multiplication_data(num_digits, filename)

if __name__ == "__main__":
    main()
