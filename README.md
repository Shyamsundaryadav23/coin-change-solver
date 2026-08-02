# 🪙 Coin Change Solver

A Streamlit application that compares **Greedy**, **Dynamic Programming (Bottom-Up)**, and **Recursion (Brute-Force)** algorithms for the classic Coin Change problem.

## 📦 Setup & Run

### 1. Install Python (3.10+)
Make sure you have Python 3.10 or later installed.

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 🚀 Features

| Feature | Details |
|---|---|
| Algorithms | Greedy · DP Bottom-Up · Recursion (memoised) |
| Coin Reconstruction | Greedy & DP show which coins were used |
| Execution Timing | Millisecond precision for each algorithm |
| Comparison Table | Side-by-side summary with optimality flag |
| DP Table Viewer | Optional display of the full DP array |
| Input Validation | No negatives, no empty inputs, deduplication |
| Greedy-fail Detection | Warns when greedy is suboptimal or fails |

---

## 🧮 Algorithm Summary

### Greedy
- Sort coins descending; greedily pick the largest fitting coin.
- **Not always optimal** — e.g. coins `[1,3,4]`, amount `6`: greedy uses 3 coins (4+1+1), DP uses 2 (3+3).
- Time complexity: O(n log n + amount/min_coin)

### Dynamic Programming (Bottom-Up)
- Build `dp[0..amount]`; `dp[i] = min coins` for amount `i`.
- Track `parent[i]` to reconstruct the exact coins used.
- **Always optimal.** Time: O(amount × |coins|), Space: O(amount)

### Recursion (Brute-Force + Memoisation)
- Recursively try every coin; cache results in a memo dict.
- **Always optimal.** Same asymptotic complexity as DP.
- Coin breakdown not reconstructed (count only).

---

## 📁 Project Structure

```
coin_change_solver/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```
