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
