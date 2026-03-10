# -*- coding: utf-8 -*-
"""
parallel.py  --  SKELETON
==========================
MPI-based parallelisation of the Fourier analysis step.

Each MPI rank receives a chunk of the time series, runs FFT locally,
and results are gathered and averaged on rank 0.

Run with:
    mpiexec -n 4 python pipeline.py --parallel

Falls back to serial if mpi4py is not available.

Status: IN PROGRESS
"""

import numpy as np

try:
    from mpi4py import MPI
    _MPI_AVAILABLE = True
except ImportError:
    _MPI_AVAILABLE = False


def get_comm():
    """
    Return (comm, rank, size).
    Works even without mpi4py -- returns (None, 0, 1) for serial fallback.
    """
    # TODO: return MPI communicator if available, else fake single-process tuple
    pass


def scatter_data(years: np.ndarray, anomalies: np.ndarray, comm, rank: int, size: int):
    """
    Scatter the dataset evenly across MPI ranks.
    Rank 0 holds the full arrays; each rank receives its local chunk.

    Returns: (local_years, local_anomalies) for this rank.
    """
    # TODO: broadcast total length, compute chunk boundaries,
    #       use comm.Scatterv to distribute data to each rank
    pass


def parallel_fourier(years: np.ndarray, anomalies: np.ndarray) -> dict:
    """
    Distribute Fourier analysis across MPI ranks.
    Each rank runs FFT on its local chunk.
    Rank 0 gathers and averages all spectra.

    Returns: dict with keys 'freqs' and 'power' on rank 0, else None.
    """
    # TODO: scatter data, run local FFT, gather results on rank 0,
    #       interpolate to common frequency grid and average
    pass
