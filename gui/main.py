import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox
# Explicitly add the project root to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(project_root)

from algorithms.closest_pair import find_closest_pair, read_points_from_file
from algorithms.integer_multiplication import karatsuba, read_numbers_from_file
import matplotlib.pyplot as plt


# Function to select an input file
def select_file():
    file_path = filedialog.askopenfilename(
        initialdir=os.path.join(os.path.dirname(__file__), '..', 'data'),
        title="Select Input File",
        filetypes=(("Text files", "*.txt"), ("All files", "*.*"))
    )
    return file_path

# Function to show Closest Pair working step-by-step
def show_closest_pair_working(file_path):
    try:
        points = read_points_from_file(file_path)
        # Step 1: Show input points
        messagebox.showinfo("Input Points", f"Points: {points}")
        
        # Show the input points in a scatter plot
        plt.figure(figsize=(6, 6))
        x, y = zip(*points)
        plt.scatter(x, y, color='blue')
        plt.title("Step 1: Input Points")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.show()
        
        # Step 2: Show divide process
        # We can visualize how the points are divided into two halves
        mid = len(points) // 2
        left_points = points[:mid]
        right_points = points[mid:]
        
        plt.figure(figsize=(6, 6))
        x_left, y_left = zip(*left_points)
        x_right, y_right = zip(*right_points)
        plt.scatter(x_left, y_left, color='blue', label="Left Half")
        plt.scatter(x_right, y_right, color='red', label="Right Half")
        plt.title("Step 2: Divide Points")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.legend()
        plt.show()
        
        # Step 3: Show the conquer step where the closest pair is found
        closest_points, distance = find_closest_pair(points)
        
        plt.figure(figsize=(6, 6))
        x, y = zip(*points)
        plt.scatter(x, y, color='blue')
        plt.plot([closest_points[0][0], closest_points[1][0]], [closest_points[0][1], closest_points[1][1]], 'r-', lw=2)
        plt.title(f"Step 3: Closest Pair Found\nDistance: {distance:.2f}")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.show()

        # Final Result
        messagebox.showinfo("Closest Pair Result", f"Closest Pair: {closest_points}\nDistance: {distance:.2f}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# Function to show Integer Multiplication (Karatsuba) working step-by-step
def show_integer_multiplication_working(file_path):
    try:
        number1, number2 = read_numbers_from_file(file_path)
        
        # Step 1: Show input numbers
        messagebox.showinfo("Input Numbers", f"Number 1: {number1}\nNumber 2: {number2}")
        
        # Step 2: Show the split step for Karatsuba
        n = len(number1)
        mid = n // 2
        A, B = number1[:mid], number1[mid:]
        C, D = number2[:mid], number2[mid:]
        
        messagebox.showinfo("Step 2: Split Numbers", f"A: {A}, B: {B}\nC: {C}, D: {D}")
        
        # Optional: Show a text display of the recursive steps
        messagebox.showinfo("Step 3: Multiplication Steps", "Karatsuba will recursively calculate (A * C), (A * D), (B * C), and (B * D).")
        
        # Step 3: Perform Karatsuba multiplication and show result
        product = karatsuba(number1, number2)
        messagebox.showinfo("Multiplication Result", f"Result: {product}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# GUI Setup
def main():
    root = tk.Tk()
    root.title("Algorithm Step-by-Step Viewer")

    def on_closest_pair_click():
        file_path = select_file()
        if file_path:
            show_closest_pair_working(file_path)

    def on_integer_multiplication_click():
        file_path = select_file()
        if file_path:
            show_integer_multiplication_working(file_path)

    closest_pair_button = tk.Button(root, text="Show Closest Pair Working", command=on_closest_pair_click)
    closest_pair_button.pack(pady=10)

    integer_multiplication_button = tk.Button(root, text="Show Integer Multiplication Working", command=on_integer_multiplication_click)
    integer_multiplication_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
