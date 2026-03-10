# -*- coding: utf-8 -*-
"""
pipeline.py  --  SKELETON
==========================
Main entry point for the Climate Analysis Pipeline.

Usage (serial):
    python pipeline.py

Usage (parallel, requires mpi4py):
    mpiexec -n 4 python pipeline.py --parallel

The pipeline:
  1. Download / load NASA GISS temperature anomaly data
  2. Run Fourier analysis, ODE trend fitting, and anomaly detection
  3. Optionally parallelise the Fourier step with MPI
  4. Save publication-quality figures to ./output/

Status: IN PROGRESS
"""

import argparse
import sys

# TODO: import DataLoader, Analyzer, Visualizer


def print_banner():
    """Print a startup banner to the terminal."""
    # TODO: print project title and separator lines
    pass


def print_results(analyzer):
    """Print a summary of analysis results to the terminal."""
    # TODO: print warming rate, dominant periods, anomalous years count
    pass


def run_serial():
    """
    Full serial pipeline:
      1. Load data
      2. Run all analyses
      3. Print results
      4. Generate and save figures
    """
    # TODO: instantiate DataLoader, load data
    # TODO: instantiate Analyzer, call run_all()
    # TODO: print results
    # TODO: instantiate Visualizer, call plot_all()
    pass


def run_parallel():
    """
    Parallel pipeline -- Fourier step distributed via MPI.
    All other steps run serially on rank 0.
    """
    # TODO: initialise MPI communicator
    # TODO: rank 0 loads data, broadcasts to all ranks
    # TODO: call parallel_fourier()
    # TODO: rank 0 completes remaining analysis and visualisation
    pass


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="NASA GISS Climate Analysis Pipeline")
    parser.add_argument("--parallel", action="store_true",
                        help="Enable MPI parallelisation (requires mpi4py)")
    args = parser.parse_args()

    print_banner()

    try:
        if args.parallel:
            run_parallel()
        else:
            run_serial()
        print("[OK] Pipeline completed successfully.")
    except Exception as exc:
        print(f"[ERROR] Pipeline failed: {exc}", file=sys.stderr)
        raise
