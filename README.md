# Guessing Game — Strategy Modeling & Comparison

A number guessing game built in Python as part of a programming course. Beyond the base exercise, this project models and compares two automated guessing strategies using probabilistic simulation over 1,000,000 runs.

## How the game works

The program picks a secret number between 1 and 100. The player has **5 attempts** to guess it, receiving "higher" or "lower" feedback after each guess.

## Strategies compared

### Strategy 1 — Binary Search (midpoint)
Always guesses the midpoint of the remaining range. This is the optimal deterministic strategy: it guarantees the range halves on every attempt.

### Strategy 2 — Random pick within range
Picks a random number within the remaining range. On average it also halves the range, but with high variance — a guess near the edge barely shrinks the range, which can leave a large search space by the final attempt.

## Results (1,000,000 simulated runs)

| Strategy | Win rate |
|---|---|
| Binary search | ~31% |
| Random pick | ~17% |

## Probabilistic explanation

**Why binary search wins ~31% of the time:**
The secret number is drawn from 100 possible values (1–100 inclusive). Guaranteeing a find with binary search requires ⌈log₂(100)⌉ = 7 steps, but only 5 are allowed. With 5 attempts, binary search can cover at most 2⁵ − 1 = **31 values** (the nodes of a complete binary tree of depth 5). The theoretical win rate is therefore 31/100 = **31%**.

**Why random pick wins only ~17% of the time:**
Although random selection halves the range *on average*, the variance is the problem. A poorly placed guess early on can leave a near-full range for later attempts. Binary search eliminates that risk by always splitting optimally. Over many runs, those unlucky cases drag the random strategy's win rate well below binary search.

## How to run

```bash
python guessing_game.py
```

No external dependencies — standard library only.

## Project structure

```
guessing-game/
├── README.md
└── guessing_game.py
```

## About

Base game developed as a course exercise. Strategy modeling, simulation, and probabilistic analysis are my own contribution.
