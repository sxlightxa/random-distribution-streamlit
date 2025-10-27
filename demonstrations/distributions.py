
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

def demonstrate_normal_distribution(mu=0, sigma=1, size=10000):
    """
    Generates data and plot for the Normal distribution.
    """
    data = np.random.normal(mu, sigma, size)
    mean, var, skew, kurt = stats.norm.stats(loc=mu, scale=sigma, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    stats_data = {
        "Theoretical Mean": mean, "Sample Mean": sample_mean,
        "Theoretical Variance": var, "Sample Variance": sample_var,
        "Theoretical Skewness": skew, "Sample Skewness": sample_skew,
        "Theoretical Kurtosis": kurt, "Sample Kurtosis": sample_kurt,
    }

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(data, bins=50, density=True, alpha=0.6, color='g', label='Sample Data')
    xmin, xmax = ax.get_xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.norm.pdf(x, mu, sigma)
    ax.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    ax.set_title('Normal Distribution')
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()

    return stats_data, fig

def demonstrate_uniform_distribution(low=0, high=1, size=10000):
    """
    Generates data and plot for the Uniform distribution.
    """
    data = np.random.uniform(low, high, size)
    mean, var, skew, kurt = stats.uniform.stats(loc=low, scale=high-low, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    stats_data = {
        "Theoretical Mean": mean, "Sample Mean": sample_mean,
        "Theoretical Variance": var, "Sample Variance": sample_var,
        "Theoretical Skewness": skew, "Sample Skewness": sample_skew,
        "Theoretical Kurtosis": kurt, "Sample Kurtosis": sample_kurt,
    }

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(data, bins=50, density=True, alpha=0.6, color='b', label='Sample Data')
    x = np.linspace(low - 0.1, high + 0.1, 100)
    p = stats.uniform.pdf(x, loc=low, scale=high-low)
    ax.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    ax.set_title('Uniform Distribution')
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()

    return stats_data, fig

def demonstrate_exponential_distribution(scale=1, size=10000):
    """
    Generates data and plot for the Exponential distribution.
    """
    data = np.random.exponential(scale, size)
    mean, var, skew, kurt = stats.expon.stats(scale=scale, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    stats_data = {
        "Theoretical Mean": mean, "Sample Mean": sample_mean,
        "Theoretical Variance": var, "Sample Variance": sample_var,
        "Theoretical Skewness": skew, "Sample Skewness": sample_skew,
        "Theoretical Kurtosis": kurt, "Sample Kurtosis": sample_kurt,
    }

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(data, bins=50, density=True, alpha=0.6, color='r', label='Sample Data')
    xmin, xmax = ax.get_xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.expon.pdf(x, scale=scale)
    ax.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    ax.set_title('Exponential Distribution')
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()

    return stats_data, fig

def demonstrate_gamma_distribution(a=2, scale=1, size=10000):
    """
    Generates data and plot for the Gamma distribution.
    """
    data = np.random.gamma(a, scale, size)
    mean, var, skew, kurt = stats.gamma.stats(a=a, scale=scale, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    stats_data = {
        "Theoretical Mean": mean, "Sample Mean": sample_mean,
        "Theoretical Variance": var, "Sample Variance": sample_var,
        "Theoretical Skewness": skew, "Sample Skewness": sample_skew,
        "Theoretical Kurtosis": kurt, "Sample Kurtosis": sample_kurt,
    }

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(data, bins=50, density=True, alpha=0.6, color='purple', label='Sample Data')
    xmin, xmax = ax.get_xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.gamma.pdf(x, a=a, scale=scale)
    ax.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    ax.set_title('Gamma Distribution')
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()

    return stats_data, fig

def demonstrate_chi_square_distribution(df=5, size=10000):
    """
    Generates data and plot for the Chi-square distribution.
    """
    data = np.random.chisquare(df, size)
    mean, var, skew, kurt = stats.chi2.stats(df=df, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    stats_data = {
        "Theoretical Mean": mean, "Sample Mean": sample_mean,
        "Theoretical Variance": var, "Sample Variance": sample_var,
        "Theoretical Skewness": skew, "Sample Skewness": sample_skew,
        "Theoretical Kurtosis": kurt, "Sample Kurtosis": sample_kurt,
    }

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.hist(data, bins=50, density=True, alpha=0.6, color='orange', label='Sample Data')
    xmin, xmax = ax.get_xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.chi2.pdf(x, df=df)
    ax.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    ax.set_title('Chi-square Distribution')
    ax.set_xlabel('Value')
    ax.set_ylabel('Density')
    ax.legend()

    return stats_data, fig
