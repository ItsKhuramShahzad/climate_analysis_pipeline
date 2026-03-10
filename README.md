# climate-analysis-pipeline

Final project for the Python course (An Introduction to Python: from Fundamentals to Data and HPC).

## What it does

Downloads real NASA GISS global temperature data and analyses it using:
- Fourier analysis to find dominant climate cycles
- ODE-based trend modelling (logistic growth)
- Anomaly detection
- MPI parallelisation for the FFT step

## Files

- `pipeline.py` - main script, run this
- `loader.py` - downloads and parses NASA data
- `analyzer.py` - all the analysis (FFT, ODE, anomalies)
- `parallel.py` - MPI parallel version of FFT
- `utils.py` - helper decorators and generators

## How to run

```
python pipeline.py
```

parallel version:
```
mpiexec -n 4 python pipeline.py --parallel
```

## Status

Work in progress - still implementing the functions marked with TODO
