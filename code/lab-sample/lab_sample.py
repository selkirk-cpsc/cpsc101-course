class LabSample:
    """
    Represents a lab sample that stores repeated numeric measurements (e.g., pH readings,
    voltages, masses) and provides basic summary statistics.

    Attributes
    ----------
    sample_id : Any
        A unique identifier for the sample (commonly a string or integer).
    units : str
        A short label for the measurement units (e.g., "pH", "V", "g").
    measurements : list[float]
        The recorded measurement values for this sample. Values are stored as floats.

    Methods
    -------
    __init__(sample_id, units)
        Create a new LabSample with an ID and units, starting with no measurements.
    add_measurement(value)
        Add a single measurement value to the sample (stored as a float).
    mean()
        Return the mean (average) of the measurements, or None if there are no measurements.
    stdev()
        Return the population standard deviation of the measurements, or None if fewer than
        2 measurements exist.
    within_tolerance(target, tol)
        Return True if the mean is within target ± tol. Returns None if the mean cannot
        be computed (i.e., there are no measurements).
    __str__()
        Return a human-readable summary of the sample (ID, sample size, and mean if available).
    """

    def __init__(self, sample_id, units):
        self.sample_id = sample_id
        self.units = units
        self.measurements = []  # list of floats

    def add_measurement(self, value):
        """Add a single measurement."""
        self.measurements.append(float(value))

    def mean(self):
        """Return the mean of the measurements, or None if there are no measurements."""
        if len(self.measurements) == 0:
            return None
        return sum(self.measurements) / len(self.measurements)

    def stdev(self):
        """Return the (population) standard deviation, or None if there are fewer than 2 measurements."""
        if len(self.measurements) < 2:
            return None
        m = self.mean()
        variance = 0.0
        for x in self.measurements:
            variance += (x - m) ** 2
        variance = variance / len(self.measurements)
        return variance ** 0.5

    def within_tolerance(self, target, tol):
        """Return True if mean is within target ± tol; returns None if mean cannot be computed."""
        m = self.mean()
        if m is None:
            return None
        return abs(m - target) <= tol

    def __str__(self):
        n = len(self.measurements)
        if n == 0:
            return f"Sample {self.sample_id}: no measurements"
        return f"Sample {self.sample_id}: sample size={n}, mean={self.mean():.3f} {self.units}"
    