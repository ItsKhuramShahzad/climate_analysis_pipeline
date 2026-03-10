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
