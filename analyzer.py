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
