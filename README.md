# 🎯 Windy Archery Challenge (Python)

This project is a simple **text-based archery game** where the player competes against the computer.  
Each shot is affected by random wind deviation, making the game unpredictable.  
The goal is to achieve the highest score after all shots.  

---

## 🔧 Features
- User input for aiming coordinates (with validation).  
- Random wind deviation (-3 to +3) applied to each shot.  
- Score calculation based on Manhattan distance from the bullseye:  
  - 🎯 Bullseye (0 distance) → **25 points**  
  - 🎯 Inner Ring (≤5 distance) → **10 points**  
  - 🎯 Outer Ring (≤10 distance) → **5 points**  
  - 🎯 Miss → **0 points**  
- Computer takes random shots with the same wind effect.  
- Displays running totals and declares the winner.  

---
