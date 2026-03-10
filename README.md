# Climate Analysis Pipeline — Project Skeleton

**Course:** An Introduction to Python: from Fundamentals to Data and HPC
**Student:** Khuram Shahzad
**Status:** In Progress

---

## Project Overview

A climate analysis pipeline that downloads and analyses real NASA GISS
global surface temperature data (1880-present), applying scientific
computing techniques covered in the course.

---

## Planned Structure

```
climate-analysis-pipeline/
│
├── pipeline.py      # Main entry point (serial + MPI parallel modes)
├── loader.py        # DataLoader class -- download and parse NASA GISS data
├── analyzer.py      # Analyzer class  -- Fourier, ODE, anomaly detection
├── parallel.py      # MPI parallelisation of Fourier step
├── utils.py         # Decorators (@timer, @logged, @retry) and generators
└── visualizer.py    # Matplotlib figures (to be added)
```

---

## Course Topics Covered

| Topic                  | Where used                              |
|------------------------|-----------------------------------------|
| Classes & OOP          | DataLoader, Analyzer                    |
| Decorators             | @timer, @logged, @retry in utils.py     |
| Generators             | chunk_generator, flatten in utils.py    |
| NumPy                  | Array operations throughout             |
| SciPy (FFT)            | Fourier analysis in analyzer.py         |
| SciPy (ODE / curve_fit)| Trend modelling in analyzer.py          |
| Error handling         | try/except in loader.py, pipeline.py    |
| MPI / HPC              | parallel.py with mpi4py                 |
| Visualisation          | visualizer.py (Matplotlib)              |

---

## How to Run (once complete)

```bash
# Serial
python pipeline.py

# Parallel (4 MPI ranks)
mpiexec -n 4 python pipeline.py --parallel
```

---

## Data Source

NASA GISS Surface Temperature Analysis (GISTEMP v4)
https://data.giss.nasa.gov/gistemp/
