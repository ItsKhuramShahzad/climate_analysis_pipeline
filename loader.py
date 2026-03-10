# -*- coding: utf-8 -*-
"""
loader.py  --  SKELETON
=======================
Handles downloading, caching, and parsing of NASA GISS climate data.

Status: IN PROGRESS
"""

import os
import numpy as np


class DataLoader:
    """
    Loads and preprocesses NASA GISS global temperature anomaly data.

    Attributes
    ----------
    filepath  : str         -- path to local CSV cache
    years     : np.ndarray  -- array of years
    anomalies : np.ndarray  -- annual temperature anomalies (deg C)
    """

    NASA_URL = "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"

    def __init__(self, filepath: str = "data/nasa_gistemp.csv"):
        # TODO: initialise filepath, years, anomalies
        pass

    def load(self) -> "DataLoader":
        """
        Download data if not cached, then parse it.
        Returns self for method chaining.
        """
        # TODO: check if file exists, download if not, then parse
        pass

    def summary(self) -> dict:
        """Return basic statistics: n_years, year_start, year_end, mean, max, min."""
        # TODO: return dict of summary statistics
        pass

    def iter_chunks(self, chunk_size: int = 10):
        """
        Generator: yield (years_chunk, anomalies_chunk) in blocks of chunk_size.
        Demonstrates generator usage from the course.
        """
        # TODO: yield successive chunks of the dataset
        pass

    def _download(self):
        """Download CSV from NASA GISS to local cache."""
        # TODO: use urllib.request to fetch the file
        pass

    def _parse(self, filepath: str):
        """Parse NASA GISS CSV and return (years, anomalies) as numpy arrays."""
        # TODO: read file line by line, extract year and annual mean (column J-D)
        pass
