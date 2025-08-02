# Spectral Resonance Optimization aka "number ghosting" - Demo Suite

## Overview

This repository presents a novel spectral resonance optimization methodology for solving combinatorial optimization problems with linear-time solution construction after preprocessing. Since it crosses the continuous/discrete barriers of number theory, I've taken to calling this process "number ghosting" colloquially. The approach transforms discrete optimization problems into continuous representations, applies spectral window functions to guide solution selection, and constructs solutions using lookup tables. This demo suite showcases the methodology's effectiveness across diverse problem domains, demonstrating its ability to bridge signal processing and combinatorial optimization.

### Key Features
- **Continuous-to-Discrete Transformation**: Converts discrete problems into continuous spaces for analysis.
- **Multi-Window Validation**: Employs multiple spectral windows to ensure solution stability and convergence.
- **Linear-Time Construction**: Achieves O(n) solution construction post-preprocessing.
- **Universal Applicability**: Applies consistently across permutation, subset, and sequence optimization problems.

## Repository Contents

### Demo Programs
- `spectral_tsp_demo.py`: Solves the Traveling Salesman Problem (TSP) to find a route with a target total distance.
- `spectral_prime_demo.py`: Optimizes sequences to achieve a target number of prime numbers.
- `spectral_knapsack_demo.py`: Solves the 0-1 Knapsack Problem to select items meeting a target value within a weight limit.
- `run_all_demos.py`: Executes all demos sequentially and summarizes results.

### Data Files
- `tsp_data_6cities.csv`: Distance matrix for the TSP demo.
- `spectral_optimization_quick_start.md`: Implementation guide for extending the methodology.

## Installation

### Prerequisites
The TSP demo requires the `pandas` library. Install it using:
```bash
pip install pandas
```
All demos require `matplotlib` for generating convergence plots:
```bash
pip install matplotlib
```

### Running Individual Demos
Execute each demo independently with:
```bash
python spectral_tsp_demo.py
python spectral_prime_demo.py
python spectral_knapsack_demo.py
```
Ensure `tsp_data_6cities.csv` is in the same directory for the TSP demo.

### Running All Demos
Run the entire suite with:
```bash
python run_all_demos.py
```
This script executes all demos and provides a summary of results, including mean error, error deviation, and solution quality.

## Demo Descriptions

### 1. Traveling Salesman Problem (TSP)
- **Problem Type**: Permutation optimization.
- **Objective**: Find a Hamiltonian cycle with a total distance close to a target value (e.g., 103).
- **Solution Space**: All possible city permutations starting and ending at a fixed city.
- **Key Feature**: Demonstrates route construction using city transition lookups.

### 2. Prime Number Sequences
- **Problem Type**: Sequence optimization.
- **Objective**: Generate a sequence of numbers with a target count of primes (e.g., 5 primes in a sequence of length 8).
- **Solution Space**: Random sequences of integers up to a maximum value (e.g., 30).
- **Key Feature**: Achieves high prime density (e.g., 62.5%) compared to random sequences (~33%).

### 3. Knapsack Problem
- **Problem Type**: Subset optimization.
- **Objective**: Select items to maximize total value (e.g., 400) within a weight capacity (e.g., 10).
- **Solution Space**: Valid item combinations respecting the weight constraint.
- **Key Feature**: Demonstrates optimal resource allocation with spectral guidance.

## Understanding Results

### Success Metrics
- **Convergence**: Low error deviation (<1%) across spectral windows indicates stable solutions.
- **Accuracy**: Solutions closely match the target value with minimal error.
- **Efficiency**: Solutions are constructed in O(n) time after preprocessing.

### Benchmark Results
Each demo includes a benchmark section in its output, comparing the target value to the achieved value with the error percentage. For example, in the TSP demo:

| Target Distance | Achieved Distance | Error (%) |
|-----------------|-------------------|-----------|
| 103             | 103.0             | 0.000     |

Similar tables are printed for Prime Sequences (target primes vs. achieved primes) and Knapsack (target value vs. achieved value).

### Visualization of Results
The demos generate two types of plots in the `plots/` directory to visualize the methodology's performance:

- **Convergence Plots**: These bar charts show the error percentage (%) for each spectral window (triangle, gaussian, sinc, staircase) on the problem. A dashed red line indicates the mean error across windows. Low and consistent bars across windows demonstrate strong convergence, meaning the methodology reliably finds solutions close to the target value regardless of the window used.

  Example for TSP:
  
  ![TSP Convergence](plots/TSP_convergence.png)

  Example for Prime Sequences:

  ![Prime Sequences Convergence](plots/Prime%20Sequences_convergence.png)

  Example for Knapsack:

  ![Knapsack Convergence](plots/Knapsack_convergence.png)

- **Spectral Windows Plots**: These line plots display the weight assigned by each spectral window function (triangle, gaussian, sinc, staircase) as a function of deviation from the target value. They illustrate how the methodology weights candidate solutions—higher weights near zero deviation prioritize solutions close to the target, while damping farther ones.

  Example for TSP:

  ![TSP Windows](plots/TSP_windows.png)

  Example for Prime Sequences:

  ![Prime Sequences Windows](plots/Prime%20Sequences_windows.png)

  Example for Knapsack:

  ![Knapsack Windows](plots/Knapsack_windows.png)

These plots are generated during demo execution and can be regenerated by running the demos. Note that file names with spaces (e.g., "Prime Sequences") may appear URL-encoded in some viewers.

### Failure Indicators
- **Divergence**: High error deviation (>10%) suggests inconsistent window results.
- **Parameter Issues**: Poor convergence may indicate an inappropriate scale parameter.
- **Resolution**: Adjust the scale parameter or increase candidate solutions.

## Mathematical Foundation

The methodology evaluates solutions using a weighted scoring function:
```
S = Σ[solutions P] score(P) · w(score(P) - target_k)
```
Where:
- `P`: A candidate solution in the discrete solution space.
- `score(P)`: A numerical evaluation of the solution (e.g., distance, value, prime count).
- `w()`: A spectral window function weighting solutions by deviation from the target.
- `target_k`: The desired target value guiding optimization.

### Spectral Windows
The following window functions are implemented:
1. **Triangle Window**: `(sin(πx/σ)/(πx/σ))²`
2. **Gaussian Window**: `exp(-x²/(2σ²))`
3. **Sinc Window**: `sin(πx/σ)/(πx/σ)`
4. **Staircase Window**: A multi-scale combination of sinc functions.

## Parameter Tuning

### Scale Parameter (σ)
- **Initial Value**: Set to `target_k * 0.1` to `0.3`.
- **Impact**:
  - Too small: Converges to suboptimal solutions.
  - Too large: Causes divergence across windows.
  - Optimal: Achieves <1% error deviation with consistent solutions.

### Damping Factor
- **Default**: 0.1.
- **Impact**:
  - Higher values prioritize solutions closer to the target.
  - Lower values allow broader exploration of the solution space.

## Extending the Methodology

To apply spectral resonance optimization to new problems:
1. **Define Target**: Specify a numerical target value `k` (e.g., total distance, value, or count).
2. **Generate Candidates**: Produce 100–1000 candidate solutions with their scores.
3. **Set Scale**: Start with `σ = target_k * 0.2`.
4. **Apply Windows**: Use the provided spectral window functions.
5. **Build Lookup**: Create a lookup table for O(n) solution construction.
6. **Validate Convergence**: Ensure low error deviation across windows.

### Suitable Problem Types
- **Permutation Problems**: TSP, scheduling, vehicle routing.
- **Subset Problems**: Knapsack, portfolio optimization, feature selection.
- **Sequence Problems**: Pattern generation, cryptography, bioinformatics.
- **Assignment Problems**: Task allocation, matching.

## Performance Expectations

### Small Problems (n < 10)
- **Preprocessing**: Seconds to minutes, depending on solution space size.
- **Construction**: O(n), typically milliseconds.
- **Accuracy**: Often finds exact optimal solutions.

### Medium Problems (10 ≤ n ≤ 20)
- **Preprocessing**: May require heuristic filtering of candidates.
- **Construction**: Remains O(n).
- **Accuracy**: High-quality approximate solutions.

### Large Problems (n > 20)
- **Approach**: Combine with genetic algorithms or hierarchical decomposition.
- **Tuning**: Use adaptive parameter tuning for scalability.

## Research Applications

This methodology is applicable to:
- **Theoretical Computer Science**: Analyzing complexity of spectral transformations.
- **Operations Research**: Optimizing logistics and resource allocation.
- **Bioinformatics**: Sequence analysis and protein folding.
- **Finance**: Portfolio optimization and risk management.
- **Machine Learning**: Hyperparameter tuning and feature selection.

## Troubleshooting

### Common Issues
- **"ImportError: No module named pandas"**:
  ```bash
  pip install pandas
  ```
- **"FileNotFoundError: tsp_data_6cities.csv"**:
  Ensure the CSV file is in the same directory as `spectral_tsp_demo.py`.
- **High Error Deviation**:
  - Adjust `base_scale` to `target_k * 0.1`.
  - Increase candidate solutions in `generate_candidates`.
  - Verify the target value is feasible.
- **No Convergence**:
  - Test alternative window combinations.
  - Consider hybrid optimization approaches.

## Acknowledgments

This work integrates concepts from signal processing, combinatorial optimization, number theory, and operations research, offering a robust framework for solving complex discrete problems with continuous techniques. Special thanks to Grok and Claude AI models for allowing me to rapidly iterate through ideas and providing many, many, oh so many insights.