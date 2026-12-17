# Windy Archery Challenge

**Windy Archery Challenge** is a terminal-based Python archery game built for **UNIV199 – Introduction to Programming with Python (Homework #5: Functions)**. The player competes against the computer on a coordinate target board where every shot is perturbed by randomized two-axis wind deviation.

---

## Rules & Mechanics

- **Rounds & Shots:** `1` round (`NUM_ROUNDS = 1`) with `2` shots per side (`SHOTS_PER_ROUND = 2`).
- **Target Board:** Valid X and Y coordinates span `[-10, 10]` (`MAX_COORD = 10`).
- **Input Validation:** Entering a coordinate outside `[-10, 10]` triggers a warning and grants one retry. If the second attempt is still out of bounds, the coordinate is clamped to `-10` or `10`.
- **Wind Deviation:** Each shot applies independent random X and Y wind offsets in `[-3, +3]` (`wind_deviation = 3`). The computer aims randomly and is subject to the same round's wind shift.
- **Scoring (Manhattan Distance):** For hits inside the board, distance from center `(0, 0)` is computed as `|x| + |y|`:

| Zone | Condition | Points |
| :--- | :--- | :---: |
| **Bullseye** | Distance `= 0` | **25** |
| **Inner Ring** | Distance `≤ 5` | **10** |
| **Outer Ring** | Distance `≤ 10` | **5** |
| **Miss / Off Board** | Distance `> 10` or `|x| > 10` / `|y| > 10` | **0** |

---

## Repository Structure

| File | Description |
| :--- | :--- |
| `Windy Archery Challenge.py` | Python 3 source code implementing input validation, scoring, and the main match loop. |
| `Hw05 Functions - Windy Archery Challenge.pdf` | Assignment specification, function signatures, and sample terminal output. |
| `README.md` | Project documentation. |

---

## Code Architecture

`Windy Archery Challenge.py` is structured around three core functions:

1. **`get_aim_input(max_coord)`**
   - Prompts the user for integer `aim_x` and `aim_y` coordinates.
   - Allows one retry on out-of-range values before clamping to `[-max_coord, max_coord]`.
2. **`calculate_score(x, y)`**
   - Verifies that `(x, y)` lies within the `[-10, 10]` board bounds.
   - Computes Manhattan distance `abs(x) + abs(y)`, prints the hit zone, and returns the score.
3. **`main()`**
   - Initializes player (`score_p`) and computer (`score_c`) scores.
   - Runs `SHOTS_PER_ROUND` alternating turns, applies wind offsets, reports running totals, and declares the final winner (`You win!`, `You Lost!`, or `It's a tie!`).

---

## Requirements & Running

No third-party packages are required — standard **Python 3** is sufficient.

```bash
python "Windy Archery Challenge.py"
```
*(Use `python3 "Windy Archery Challenge.py"` on Linux/macOS.)*

### Sample Flow
1. Enter `Aim X (-10 to 10)` and `Aim Y (-10 to 10)` for Shot 1.
2. View the wind-shifted landing coordinates, Manhattan distance, and awarded points.
3. The computer takes its random shot under wind deviation.
4. After 2 shots each, final scores and match result are printed.

---

## Code Review Notes

A few small edge cases identified in the current `Windy Archery Challenge.py` version:

- **Duplicate off-board print (`main`, lines 77 & 86):** `main()` unconditionally prints `"Hit at ... is not on the board"` even after `calculate_score(...)` already logged the result (and prints the player's `hit_x, hit_y` on the computer's turn).
- **Y-axis prompt typo (`get_aim_input`, lines 31, 33, 36):** Out-of-bounds retry messages for `Aim Y` currently display `"Aim X"`.
- **Unused import:** `import math` is unused.
- **Non-integer input handling:** Non-numeric input to `int(input(...))` raises an unhandled `ValueError`.
