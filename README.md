# Coin Change Solver

A Streamlit application that compares three strategies for the classic Coin Change problem:
- **Greedy**
- **Dynamic Programming (Bottom-Up)**
- **Recursion (Brute-Force + memoisation)**

The app shows per-algorithm coin counts, time measurements, and highlights when Greedy is suboptimal.

## Screenshot

![Coin Change Solver screenshot](assests/image.png)

## Setup & Run

### 1. Install Python
Make sure you have Python 3.10 or later installed.

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

Then open the browser at `http://localhost:8501` if it does not open automatically.

## Key Features

- **Algorithm comparison:** Greedy, DP Bottom-Up, and Recursion with memoisation
- **Optimality analysis:** Detects when Greedy is not optimal
- **Coin reconstruction:** Shows exact coins used by Greedy and DP
- **Performance timing:** Compare algorithm runtime for each input
- **User-friendly validation:** Handles empty input, duplicate coins, and invalid values
- **DP table viewer:** Optionally display the full DP state table

## How to Use

1. Enter coin values separated by commas (for example: `1,5,10,25`).
2. Enter the target amount.
3. Click **Solve**.
4. Review the results for each algorithm and the summary comparison.

## Algorithm Summary

### Greedy
- Chooses the largest coin first and continues until the amount is met.
- Fast, but not guaranteed optimal for every coin set.
- Example failure case: coins `[1,3,4]`, amount `6`.

### Dynamic Programming (Bottom-Up)
- Computes the minimum coins for every intermediate amount.
- Reconstructs the optimal coin combination.
- Always finds the optimal solution.

### Recursion (Brute-Force + Memoisation)
- Explores combinations recursively and caches results.
- Also finds the optimal solution.
- Useful for comparison, but less efficient than DP for large amounts.

## Project Structure

```
Coin Change/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
├── README.md         # Project documentation
├── .gitignore        # Files and folders to ignore in git
├── COMMITS.md        # Commit history notes
├── assests/          # Screenshot image folder
│   └── image.png
└── venv/             # Local Python virtual environment (ignored)
```

## Notes

- Keep the `venv/` directory out of version control.
- If the screenshot does not appear, verify the file path is `assests/image.png`.
