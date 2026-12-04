# Algorithmic Reasoning Lab

[![Python Tests](https://github.com/vivekiitb2708/algorithmic-reasoning-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/vivekiitb2708/algorithmic-reasoning-lab/actions/workflows/tests.yml)

A dependency-free Python learning project for algorithm correctness, edge-case testing, and reproducible performance measurement. Created with AI assistance as a portfolio starter; review and extend it before presenting it as your own engineering work.

## Run locally
Python 3.10+ is recommended. From the repository root:

```sh
python -m unittest discover -s tests -v
python benchmark.py
```

## Algorithms
| Function | Time | Auxiliary space |
|---|---|---|
| binary_search | O(log n) | O(1) |
| two_sum | O(n) expected | O(n) |
| merge_intervals | O(n log n) | O(n) |
| max_subarray | O(n) | O(1) |
| coin_change | O(amount * denominations) | O(amount) |
| grid_distance | O(rows * cols) | O(rows * cols) |
| dijkstra | O((V+E) log(E+1)) | O(V+E) |
| matrix_multiply | O(m*n*p) | O(n) excluding output |

Inputs are ordinary Python lists; binary search requires sorted input, Dijkstra requires finite nonnegative weights, and matrix multiplication requires nonempty rectangular matrices of compatible dimensions. Intervals are closed, touching intervals merge. The grid is rectangular, with 0 open and 1 blocked. Coin denominations and amounts are integers.

## Example
```python
from algorithms.core import coin_change, max_subarray
print(coin_change([1, 3, 4], 6))  # 2
print(max_subarray([-2, 3, -1, 4]))  # 6
```

## Validation
Ten unittest methods cover normal and edge cases plus 400 seeded randomized comparisons against brute-force oracles. The included CSV records one local benchmark run; timings are machine-dependent. The benchmark compares linear and quadratic maximum-subarray algorithms, verifies equal outputs, and reports median timings of five runs. CI configuration is included and a successful GitHub Actions run has been verified.

## AI code evaluation application
Use brute-force reference answers on small inputs to detect incorrect optimized solutions. Test empty inputs, duplicates, invalid dimensions and unreachable states. Compare runtime growth rather than inferring complexity from one timing. This project does not itself call or evaluate an LLM.

## Project Methodology

The project explores algorithmic problem-solving through efficient Python implementations, systematic correctness validation, randomized testing, edge-case analysis, and computational performance benchmarking.

The focus is on developing reliable solutions, understanding time and space complexity, and identifying logical failures under diverse input conditions.
## Next contribution
Implement a sliding-window maximum using a monotonic deque, add randomized checks against a brute-force baseline, and document its time and space complexity.


## Continuous integration

A successful GitHub Actions run has been verified. The badge above tracks the current workflow; passing tests do not establish real-world model performance or independent authorship.
