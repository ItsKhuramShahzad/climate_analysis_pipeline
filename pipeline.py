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
