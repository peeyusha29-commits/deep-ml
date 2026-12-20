
import numpy as np
from scipy import stats

def descriptive_statistics(data: list | np.ndarray) -> dict:

    arr = np.array(data)

    mean = np.mean(arr)
    median = np.median(arr)
    mode = stats.mode(arr, keepdims=False).mode

    variance = np.var(arr)
    standard_deviation = np.std(arr)

    q1 = np.percentile(arr, 25)
    q2 = np.percentile(arr, 50)
    q3 = np.percentile(arr, 75)

    iqr = q3 - q1

    return {
        "mean": mean,
        "median": median,
        "mode": mode,
        "variance": variance,
        "standard_deviation": standard_deviation,
        "25th_percentile": q1,
        "50th_percentile": q2,
        "75th_percentile": q3,
        "interquartile_range": iqr
    }
