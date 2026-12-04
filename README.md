# Algorithmic Reasoning Lab

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_AlgoScope-BBF77A?style=for-the-badge)](https://vivekiitb2708.github.io/algorithmic-reasoning-lab/web/)

[![Python Tests](https://github.com/vivekiitb2708/algorithmic-reasoning-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/vivekiitb2708/algorithmic-reasoning-lab/actions/workflows/tests.yml)

A dependency-free Python learning project for algorithm correctness, edge-case testing, and reproducible performance measurement. Created with AI assistance as a portfolio starter; review and extend it before presenting it as your own engineering work.

## AlgoScope — interactive algorithm visualization studio

**8 algorithms · 400 seeded Python brute-force comparisons · custom execution traces**

AlgoScope is a responsive, animated, dependency-free static website with a step-by-step algorithm explorer. Choose a problem, edit JSON inputs, build a trace, play or pause the execution, jump to any step, inspect intermediate states and export the complete trace. It supports all eight original algorithms, including grid BFS, Dijkstra, dynamic programming and matrix multiplication.

### Launch locally

From the repository root:

```sh
python -m http.server 8001 --bind 127.0.0.1
```

Open [http://127.0.0.1:8001/web/](http://127.0.0.1:8001/web/). For public hosting, enable GitHub Pages from main / (root) in Settings → Pages. The Live Demo badge points to the site once deployed.

### Performance dashboard

| Input size | Linear (ms) | Quadratic (ms) | Recorded speedup |
|---:|---:|---:|---:|
| 100 | 0.0064 | 0.2211 | 34.5× |
| 500 | 0.0343 | 5.2502 | 153.1× |
| 1000 | 0.0728 | 20.9112 | 287.2× |

The chart reads the existing benchmark CSV and uses a logarithmic display scale. These are five-run median timings from one local run, not universal hardware performance.

### Architecture

```mermaid
flowchart LR
 A[Custom JSON] --> B[Browser trace engine]
 B --> C[Step playback]
 B --> D[Result and state inspector]
 B --> E[Trace export]
 F[Original Python algorithms] --> G[Cross-language regression tests]
 B --> G
 H[Recorded benchmark CSV] --> I[Performance dashboard]
```

The browser uses separate JavaScript implementations of the Python algorithms and intentionally restricts inputs to small bounded integers and string graph nodes. The browser's Dijkstra implementation uses a sorted queue rather than the Python heap. The displayed complexity belongs to the original Python implementations, not the trace engine, which stores intermediate states. No arbitrary Python or user-supplied code is executed.

### Website verification

Run `node web/test.js` from the repository root with Python and Node.js 22 installed. It compares 328 deterministic inputs (including expected errors) against the original Python functions. The existing Python suite separately runs 400 brute-force randomized comparisons. CI runs both on Windows and Ubuntu, with an additional Chromium smoke test on Ubuntu that exercises navigation, custom input, grid rendering, error handling and performance data loading, and uploads desktop/mobile screenshots. The website itself needs no external libraries; Playwright is a CI-only testing dependency.

The animated interface supports reduced-motion preferences. The new website and tests were AI-assisted; preserve the original attribution and document your own modifications.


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
