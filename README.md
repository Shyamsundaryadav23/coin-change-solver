# 🪙 Coin Change Solver

A Streamlit app that compares three approaches for the classic Coin Change problem:
- **Greedy**
- **Dynamic Programming (Bottom-Up)**
- **Recursion (Brute-Force + Memoisation)**

It shows coin counts, execution time, and whether the greedy choice is optimal.

## 📸 Screenshot

![Coin Change Solver screenshot](assests/image.png)

## 📦 Setup & Run

### 1. Install Python
Ensure Python 3.10 or later is installed.

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

Then open the browser at `http://localhost:8501` if it does not open automatically.

## 🚀 Features

- **Algorithm comparison:** Greedy, DP Bottom-Up, and Recursive memoised solver.
- **Optimality alert:** Detects when Greedy is suboptimal.
- **Coin breakdown:** Shows coins used by Greedy and DP.
- **Performance timing:** Displays runtime for each algorithm.
- **Input validation:** Handles invalid values, empty input, and duplicate coins.
- **DP table viewer:** Optional display of the full DP table state.

## 🧮 How to Use

1. Enter coin values separated by commas, for example: `1,5,10,25`
2. Enter the target amount.
3. Click **Solve**.
4. Review each algorithm's result and comparison summary.

## 🧠 Algorithm Summary

### Greedy
- Picks the largest available coin at each step.
- Fast, but not always optimal for every coin system.
- Example failure case: coins `[1,3,4]`, amount `6`.

### Dynamic Programming (Bottom-Up)
- Builds a table of minimum coins for each amount.
- Reconstructs the optimal coin combination.
- Always returns an optimal solution.

### Recursion (Brute-Force + Memoisation)
- Searches combinations recursively and caches results.
- Also finds the optimal solution, but can be slower for large amounts.

## 📁 Project Structure

```
Coin Change/
├── .gitignore         # Files to ignore in git
├── COMMITS.md         # Optional commit history notes
├── README.md          # Project documentation
├── app.py             # Main Streamlit application
├── assests/           # Screenshot image folder
│   └── image.png
├── requirements.txt   # Python dependencies
└── venv/              # Local Python virtual environment (ignored)
```

## ✅ Notes

- The `venv/` folder should not be committed to Git.
- Use `git add README.md .gitignore app.py requirements.txt assests/image.png` for clean commits.
- If the screenshot does not render, verify the path `assests/image.png`.
