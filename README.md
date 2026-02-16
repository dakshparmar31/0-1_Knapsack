# 🎒 0/1 Knapsack Problem Solver

A comprehensive GUI-based application demonstrating the comparison between Greedy and Dynamic Programming approaches for solving the 0/1 Knapsack Problem.

**Design and Analysis of Algorithms - 3rd Year CS Project**

## 📋 Features

- **Interactive GUI** using Streamlit
- **Two Algorithm Implementations:**
  - Greedy Method (demonstrates suboptimal solutions)
  - Dynamic Programming (optimal solution)
- **Side-by-side comparison** of results
- **Visual charts** comparing total values
- **Example datasets** to demonstrate when Greedy fails
- **Time complexity analysis**
- **Clean, documented code** suitable for academic presentations

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit pandas plotly
```

### Step 2: Run the Application

```bash
streamlit run knapsack_solver.py
```

The application will open in your default web browser at `http://localhost:8501`

## 💻 Usage

1. **Configure Problem Parameters** (in sidebar):
   - Enter Knapsack Capacity
   - Enter Item Weights (comma-separated)
   - Enter Item Values (comma-separated)

2. **Click "Solve Problem"** to see:
   - Problem summary with items table
   - Greedy method results
   - Dynamic Programming results
   - Comparative bar chart
   - Analysis of which method performed better

3. **Try Example Datasets**:
   - Click "Load Example 1" or "Load Example 2" to see pre-configured problems
   - Example 2 specifically demonstrates when Greedy fails

## 📊 Example Inputs

### Example 1: DP Wins
- **Capacity:** 50
- **Weights:** 10, 20, 30
- **Values:** 60, 100, 120
- **Result:** DP finds optimal solution (220) vs Greedy (180)

### Example 2: Greedy Fails Dramatically
- **Capacity:** 5
- **Weights:** 1, 2, 3
- **Values:** 6, 10, 12
- **Result:** DP finds optimal (22) vs Greedy (18)

## 🧮 Algorithm Overview

### Greedy Method
- **Approach:** Sort items by value/weight ratio, select items with highest ratio first
- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)
- **Limitation:** Does not guarantee optimal solution for 0/1 Knapsack

### Dynamic Programming
- **Approach:** Build a 2D DP table considering all possible combinations
- **Time Complexity:** O(n × W) where W is capacity
- **Space Complexity:** O(n × W)
- **Advantage:** Guarantees optimal solution

## 📁 Project Structure

```
.
├── knapsack_solver.py    # Main application file
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🎓 For Academic Presentation

### Key Discussion Points:

1. **Why Greedy Fails:**
   - Greedy makes locally optimal choices
   - Cannot reconsider previous selections
   - Example: High ratio item might prevent selecting better combination

2. **Why DP Works:**
   - Explores all possible combinations systematically
   - Uses optimal substructure property
   - Bottom-up approach ensures optimal solution

3. **Trade-offs:**
   - Greedy: Faster but not optimal
   - DP: Slower but guaranteed optimal

### Code Highlights:

- Clear function documentation
- Intuitive variable naming
- Comments explaining key logic
- Modular design for easy understanding

## 🔧 Customization

You can modify the code to:
- Add more visualization options
- Implement fractional knapsack for comparison
- Add step-by-step DP table visualization
- Include branch-and-bound algorithm
- Add animation for algorithm execution

## 📝 License

This is an educational project created for academic purposes.

## 👨‍💻 Author

Created for Design and Analysis of Algorithms course project.

---

**Happy Learning! 🎓**
