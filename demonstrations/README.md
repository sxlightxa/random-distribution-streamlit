# Statistical Distribution Demonstrations

This script demonstrates the statistical properties of several common probability distributions:
- Normal
- Uniform
- Exponential
- Gamma
- Chi-square

## Description

For each distribution, the script performs the following actions:

1.  **Generates Random Data:** It creates a sample dataset of 10,000 random numbers that follow the specified distribution.
2.  **Calculates Statistical Properties:** It computes and prints the theoretical and sample values for the mean, variance, skewness, and kurtosis. This allows for a comparison between the theoretical properties of the distribution and the properties of the generated sample.
3.  **Visualizes the Distribution:** It plots a histogram of the sample data and overlays the theoretical probability density function (PDF). The resulting plot is saved as a PNG image.

## Requirements

The script requires the following Python libraries:
- `numpy`
- `scipy`
- `matplotlib`

You can install these dependencies using pip:
```bash
pip install numpy scipy matplotlib
```

## How to Run

To run the script, navigate to the root directory of the repository and execute the following command:

```bash
python3 demonstrations/distributions.py
```

## Output

The script will produce two types of output:

1.  **Console Output:** The statistical properties for each distribution will be printed to the console.
2.  **Image Files:** Five PNG images, one for each distribution, will be saved in the `demonstrations` directory:
    - `normal_distribution.png`
    - `uniform_distribution.png`
    - `exponential_distribution.png`
    - `gamma_distribution.png`
    - `chi_square_distribution.png`
