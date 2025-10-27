
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

def demonstrate_normal_distribution(mu=0, sigma=1, size=10000):
    """
    Demonstrates properties of the Normal distribution.
    """
    # Generate random data
    data = np.random.normal(mu, sigma, size)

    # Calculate statistical properties
    mean, var, skew, kurt = stats.norm.stats(loc=mu, scale=sigma, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    # Print properties
    print("--- Normal Distribution ---")
    print(f"Theoretical Mean: {mean:.4f}, Sample Mean: {sample_mean:.4f}")
    print(f"Theoretical Variance: {var:.4f}, Sample Variance: {sample_var:.4f}")
    print(f"Theoretical Skewness: {skew:.4f}, Sample Skewness: {sample_skew:.4f}")
    print(f"Theoretical Kurtosis: {kurt:.4f}, Sample Kurtosis: {sample_kurt:.4f}")

    # Plot histogram and PDF
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=50, density=True, alpha=0.6, color='g', label='Sample Data')
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.norm.pdf(x, mu, sigma)
    plt.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    plt.title('Normal Distribution')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('demonstrations/normal_distribution.png')
    plt.close()
    print("Plot saved to demonstrations/normal_distribution.png\n")

def demonstrate_uniform_distribution(low=0, high=1, size=10000):
    """
    Demonstrates properties of the Uniform distribution.
    """
    # Generate random data
    data = np.random.uniform(low, high, size)

    # Calculate statistical properties
    mean, var, skew, kurt = stats.uniform.stats(loc=low, scale=high-low, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    # Print properties
    print("--- Uniform Distribution ---")
    print(f"Theoretical Mean: {mean:.4f}, Sample Mean: {sample_mean:.4f}")
    print(f"Theoretical Variance: {var:.4f}, Sample Variance: {sample_var:.4f}")
    print(f"Theoretical Skewness: {skew:.4f}, Sample Skewness: {sample_skew:.4f}")
    print(f"Theoretical Kurtosis: {kurt:.4f}, Sample Kurtosis: {sample_kurt:.4f}")

    # Plot histogram and PDF
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=50, density=True, alpha=0.6, color='b', label='Sample Data')
    x = np.linspace(low - 0.1, high + 0.1, 100)
    p = stats.uniform.pdf(x, loc=low, scale=high-low)
    plt.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    plt.title('Uniform Distribution')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('demonstrations/uniform_distribution.png')
    plt.close()
    print("Plot saved to demonstrations/uniform_distribution.png\n")

def demonstrate_exponential_distribution(scale=1, size=10000):
    """
    Demonstrates properties of the Exponential distribution.
    """
    # Generate random data
    data = np.random.exponential(scale, size)

    # Calculate statistical properties
    mean, var, skew, kurt = stats.expon.stats(scale=scale, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    # Print properties
    print("--- Exponential Distribution ---")
    print(f"Theoretical Mean: {mean:.4f}, Sample Mean: {sample_mean:.4f}")
    print(f"Theoretical Variance: {var:.4f}, Sample Variance: {sample_var:.4f}")
    print(f"Theoretical Skewness: {skew:.4f}, Sample Skewness: {sample_skew:.4f}")
    print(f"Theoretical Kurtosis: {kurt:.4f}, Sample Kurtosis: {sample_kurt:.4f}")

    # Plot histogram and PDF
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=50, density=True, alpha=0.6, color='r', label='Sample Data')
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.expon.pdf(x, scale=scale)
    plt.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    plt.title('Exponential Distribution')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('demonstrations/exponential_distribution.png')
    plt.close()
    print("Plot saved to demonstrations/exponential_distribution.png\n")

def demonstrate_gamma_distribution(a=2, scale=1, size=10000):
    """
    Demonstrates properties of the Gamma distribution.
    """
    # Generate random data
    data = np.random.gamma(a, scale, size)

    # Calculate statistical properties
    mean, var, skew, kurt = stats.gamma.stats(a=a, scale=scale, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    # Print properties
    print("--- Gamma Distribution ---")
    print(f"Theoretical Mean: {mean:.4f}, Sample Mean: {sample_mean:.4f}")
    print(f"Theoretical Variance: {var:.4f}, Sample Variance: {sample_var:.4f}")
    print(f"Theoretical Skewness: {skew:.4f}, Sample Skewness: {sample_skew:.4f}")
    print(f"Theoretical Kurtosis: {kurt:.4f}, Sample Kurtosis: {sample_kurt:.4f}")

    # Plot histogram and PDF
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=50, density=True, alpha=0.6, color='purple', label='Sample Data')
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.gamma.pdf(x, a=a, scale=scale)
    plt.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    plt.title('Gamma Distribution')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('demonstrations/gamma_distribution.png')
    plt.close()
    print("Plot saved to demonstrations/gamma_distribution.png\n")

def demonstrate_chi_square_distribution(df=5, size=10000):
    """
    Demonstrates properties of the Chi-square distribution.
    """
    # Generate random data
    data = np.random.chisquare(df, size)

    # Calculate statistical properties
    mean, var, skew, kurt = stats.chi2.stats(df=df, moments='mvsk')
    sample_mean = np.mean(data)
    sample_var = np.var(data)
    sample_skew = stats.skew(data)
    sample_kurt = stats.kurtosis(data)

    # Print properties
    print("--- Chi-square Distribution ---")
    print(f"Theoretical Mean: {mean:.4f}, Sample Mean: {sample_mean:.4f}")
    print(f"Theoretical Variance: {var:.4f}, Sample Variance: {sample_var:.4f}")
    print(f"Theoretical Skewness: {skew:.4f}, Sample Skewness: {sample_skew:.4f}")
    print(f"Theoretical Kurtosis: {kurt:.4f}, Sample Kurtosis: {sample_kurt:.4f}")

    # Plot histogram and PDF
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=50, density=True, alpha=0.6, color='orange', label='Sample Data')
    xmin, xmax = plt.xlim()
    x = np.linspace(xmin, xmax, 100)
    p = stats.chi2.pdf(x, df=df)
    plt.plot(x, p, 'k', linewidth=2, label='Theoretical PDF')
    plt.title('Chi-square Distribution')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.savefig('demonstrations/chi_square_distribution.png')
    plt.close()
    print("Plot saved to demonstrations/chi_square_distribution.png\n")

if __name__ == "__main__":
    demonstrate_normal_distribution()
    demonstrate_uniform_distribution()
    demonstrate_exponential_distribution()
    demonstrate_gamma_distribution()
    demonstrate_chi_square_distribution()
