# 📊 Divide and Conquer Algorithms & Visualizer

A interactive Python-based Desktop Application that implements and visualizes classic **Divide and Conquer** algorithms. Designed for the Design and Analysis of Algorithms (DAA) course, this project provides both command-line executions and a step-by-step graphical user interface (GUI) to help visualize the processes behind complex algorithms.

---

## 🚀 Key Features

*   **Closest Pair of Points**:
    *   Finds the two closest points in a 2D plane.
    *   Implements both a **Brute-Force ($O(n^2)$)** approach and the efficient **Divide and Conquer ($O(n \log n)$)** approach.
    *   **Visual walkthrough** mapping the step-by-step subdivision (Left vs. Right halves) and highlighting the final closest pair with their Euclidean distance using `matplotlib`.
*   **Karatsuba Integer Multiplication**:
    *   Multiplies two large integers using the **Karatsuba Algorithm**.
    *   Reduces the time complexity from standard $O(n^2)$ to approximately $O(n^{\log_2 3}) \approx O(n^{1.58})$ using mathematical splitting.
    *   Includes a step-by-step dialog breakdown of splits ($A, B, C, D$) and recursive products.
*   **Tkinter Desktop GUI**:
    *   A clean, easy-to-use desktop visualizer.
    *   Prompts users to select input files and launches interactive matplotlib visualizations and detailed step-by-step progress alerts.
*   **Automatic Data Generator**:
    *   A utility script to instantly create test data files of varying sizes (from 100 to 190 items/digits) for both algorithms.

---

## 📂 Project Structure

```directory
source_code/
├── algorithms/
│   ├── __init__.py
│   ├── closest_pair.py              # Closest Pair logic (Brute-Force & Divide & Conquer)
│   └── integer_multiplication.py    # Karatsuba multiplication logic
├── gui/
│   ├── main.py                      # Tkinter GUI client & step-by-step visualizers
│   └── helpers.py                   # Helper functions (Reserved)
├── data/
│   ├── generate_data.py             # Script to generate randomized test data files
│   ├── closest_pair_input/          # Generated text files containing 2D points
│   └── integer_multiplication_input/# Generated text files containing large integers
├── .gitignore
└── README.md                        # Project documentation (this file)
```

---

## 🧠 Algorithm Summaries

### 1. Closest Pair of Points
*   **Divide Step**: Sort points by X-coordinate and divide them into two equal halves (left and right) along a vertical midpoint line.
*   **Conquer Step**: Recursively find the closest pair in both the left and right subsets to find the minimum distance $\delta = \min(\text{dist}_{\text{left}}, \text{dist}_{\text{right}})$.
*   **Combine Step**: Create a vertical strip of width $2\delta$ centered around the midpoint line. Sort the points in this strip by their Y-coordinates and find any potential pairs across the boundary that are closer than $\delta$. By geometry, we only need to compare each point in the strip to at most 7 of its neighbors.
*   **Overall Complexity**: $\mathcal{O}(n \log n)$ (compared to Brute-Force $\mathcal{O}(n^2)$).

### 2. Karatsuba Integer Multiplication
*   Splits two $n$-digit numbers $x$ and $y$ into halves:
    $$x = x_1 \cdot 10^{n/2} + x_0$$
    $$y = y_1 \cdot 10^{n/2} + y_0$$
*   Normally, multiplication requires 4 products ($x_1 y_1$, $x_1 y_0$, $x_0 y_1$, $x_0 y_0$).
*   Karatsuba reduces this to **3 recursive multiplications**:
    1.  $z_2 = x_1 \cdot y_1$
    2.  $z_0 = x_0 \cdot y_0$
    3.  $z_1 = (x_1 + x_0) \cdot (y_1 + y_0)$
*   The final product is computed as:
    $$\text{Result} = z_2 \cdot 10^{2 \cdot (n/2)} + (z_1 - z_2 - z_0) \cdot 10^{n/2} + z_0$$
*   **Overall Complexity**: $\mathcal{O}(n^{\log_2 3}) \approx \mathcal{O}(n^{1.58})$ (compared to traditional $\mathcal{O}(n^2)$).

---

## 🛠️ Setup & Installation

### Prerequisites
Make sure you have **Python 3.x** installed. The GUI uses `tkinter` (pre-bundled with standard Python installations) and `matplotlib` for graphing.

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/AsherAhmed11/daa-divide-and-conquer.git
    cd daa-divide-and-conquer/source_code
    ```

2.  **Install Dependencies**:
    Install `matplotlib` via pip:
    ```bash
    pip install matplotlib
    ```

---

## 🎮 How to Run

### Step 1: Generate Test Data
To create fresh random input files under the `data/` directory, run the data generator script:
```bash
python data/generate_data.py
```
This generates 10 files containing random points in `data/closest_pair_input/` and 10 files containing large integers in `data/integer_multiplication_input/`.

### Step 2: Launch the GUI Visualizer
Start the Tkinter GUI by running:
```bash
python gui/main.py
```

### GUI Operations:
1.  Click **Show Closest Pair Working** or **Show Integer Multiplication Working**.
2.  A file dialog will open at the `data/` directory. Select one of the generated input `.txt` files (e.g., `data/closest_pair_input/input0.txt`).
3.  **For Closest Pair**:
    *   A dialog shows the loaded points.
    *   Plot 1 shows the initial set of points scatter-plotted.
    *   Plot 2 visualizes the **divide** boundary (splitting the points into Left Half in blue and Right Half in red).
    *   Plot 3 displays the final closest pair connected by a red line along with the exact calculated distance.
4.  **For Karatsuba**:
    *   Dialogs show the input values, how they split into components ($A, B, C, D$), and finally display the correct computed multiplication result.
