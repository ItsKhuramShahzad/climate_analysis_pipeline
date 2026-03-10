# climate-analysis-pipeline

Final project for the Python course (An Introduction to Python: from Fundamentals to Data and HPC).

## What it does

Downloads real NASA GISS global temperature data and analyses it using:
- Fourier analysis to find dominant climate cycles
- ODE-based trend modelling (logistic growth)
- Anomaly detection
- MPI parallelisation for the FFT step

## Files

- `pipeline.py` - main script, 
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

# Files
## analyzer.py
```python
import numpy as np


class Analyzer:

    def __init__(self, years, anomalies):
        if len(years) != len(anomalies):
            raise ValueError("years and anomalies must be same length")
        self.years = years
        self.anomalies = anomalies
        self.freqs = None
        self.power = None
        self.dominant_periods = []
        self.ode_trend = None
        self.rolling_mean = None
        self.anomaly_flags = None

    def run_all(self):
        self.fourier_analysis()
        self.fit_ode_trend()
        self.compute_rolling_mean()
        self.detect_anomalies()
        return self

    def fourier_analysis(self, n_top=5):
        # use scipy FFT to find dominant climate cycles
        # need to detrend first to avoid spectral leakage
        pass

    def fit_ode_trend(self):
        # fit a logistic growth ODE to model warming trend
        # dT/dt = k * T * (1 - T/L)
        # fall back to linear if it doesnt converge
        pass

    def compute_rolling_mean(self, window=11):
        # centred rolling average, window should be odd
        pass

    def detect_anomalies(self, sigma=2.0):
        # flag years that are more than sigma std devs from mean
        pass

    def results_summary(self):
        # return dict with main results
        pass

    def _warming_rate(self):
        # linear fit to get slope, convert to per decade
        pass
```

## loader.py
```python
import os
import numpy as np


# this class will handle downloading and reading the NASA data
class DataLoader:

    def __init__(self, filepath="data/nasa_gistemp.csv"):
        self.filepath = filepath
        self.years = None
        self.anomalies = None

    def load(self):
        # download if not already saved locally
        if not os.path.exists(self.filepath):
            self._download()
        self.years, self.anomalies = self._parse(self.filepath)
        return self

    def summary(self):
        # return some basic stats about the dataset
        pass

    def iter_chunks(self, chunk_size=10):
        # generator to loop over data in chunks
        # useful for large datasets
        pass

    def _download(self):
        # fetch CSV from NASA website
        pass

   def _parse(self, filepath):
    years = []
    anomalies = []
    with open(filepath, 'r') as f:
        for line in f:
            # --
            pass
    return np.array(years), np.array(anomalies)
```

## parallel.py
```python
import numpy as np

try:
    from mpi4py import MPI
    MPI_AVAILABLE = True
except ImportError:
    MPI_AVAILABLE = False


def get_comm():
    if MPI_AVAILABLE:
        comm = MPI.COMM_WORLD
        return comm, comm.Get_rank(), comm.Get_size()
    # fallback if mpi4py not installed
    return None, 0, 1


def scatter_data(years, anomalies, comm, rank, size):
    # split data across ranks evenly
    # rank 0 sends chunks to all other ranks
    pass


def parallel_fourier(years, anomalies):
    # each rank runs FFT on its chunk
    # rank 0 collects and combines results
    pass
```

## pipeline.py
```python
import argparse
import sys

from loader import DataLoader
from analyzer import Analyzer
# from visualizer import Visualizer  # not done yet


def run_serial():
    # load data
    dl = DataLoader()
    dl.load()

    # run analysis
    az = Analyzer(dl.years, dl.anomalies)
    az.run_all()

    # print results
    summary = az.results_summary()
    print(summary)

    # plot - todo
    pass


def run_parallel():
    from parallel import get_comm, parallel_fourier

    comm, rank, size = get_comm()

    if rank == 0:
        dl = DataLoader()
        dl.load()
        years, anomalies = dl.years, dl.anomalies
    else:
        years = anomalies = None

    # run distributed FFT
    result = parallel_fourier(years, anomalies)

    if rank == 0:
        print(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--parallel", action="store_true")
    args = parser.parse_args()

    if args.parallel:
        run_parallel()
    else:
        run_serial()
```

## utils.py
```python
import time
import functools


# decorator to time how long a function takes
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO
        pass
    return wrapper


# decorator to print when a function is called and when it returns
def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO
        pass
    return wrapper


# decorator factory - retry a function if it fails
def retry(max_attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # TODO
            pass
        return wrapper
    return decorator


# generator to split a list into chunks
def chunk_generator(iterable, chunk_size=10):
    # TODO
    pass


# flatten a nested list into a flat list
def flatten(nested):
    # TODO
    pass
```

## visualizer.py
```python
#
```
