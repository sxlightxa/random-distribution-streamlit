
import streamlit as st
import pandas as pd
from demonstrations.distributions import (
    demonstrate_normal_distribution,
    demonstrate_uniform_distribution,
    demonstrate_exponential_distribution,
    demonstrate_gamma_distribution,
    demonstrate_chi_square_distribution,
)

st.set_page_config(layout="wide")

st.title("Statistical Distribution Explorer")

st.sidebar.header("Distribution Parameters")
distribution = st.sidebar.selectbox(
    "Choose a distribution",
    ["Normal", "Uniform", "Exponential", "Gamma", "Chi-square"]
)

size = st.sidebar.slider("Sample Size", 100, 20000, 10000)

if distribution == "Normal":
    mu = st.sidebar.slider("Mean (μ)", -10.0, 10.0, 0.0)
    sigma = st.sidebar.slider("Standard Deviation (σ)", 0.1, 10.0, 1.0)
    stats_data, fig = demonstrate_normal_distribution(mu, sigma, size)

elif distribution == "Uniform":
    low = st.sidebar.slider("Lower Bound", -10.0, 10.0, 0.0)
    high = st.sidebar.slider("Upper Bound", -10.0, 10.0, 1.0)
    if low >= high:
        st.sidebar.error("Lower bound must be less than upper bound.")
        st.stop()
    stats_data, fig = demonstrate_uniform_distribution(low, high, size)

elif distribution == "Exponential":
    scale = st.sidebar.slider("Scale (λ)", 0.1, 10.0, 1.0)
    stats_data, fig = demonstrate_exponential_distribution(scale, size)

elif distribution == "Gamma":
    a = st.sidebar.slider("Shape (α)", 0.1, 10.0, 2.0)
    scale = st.sidebar.slider("Scale (θ)", 0.1, 10.0, 1.0)
    stats_data, fig = demonstrate_gamma_distribution(a, scale, size)

elif distribution == "Chi-square":
    df = st.sidebar.slider("Degrees of Freedom (k)", 1, 50, 5)
    stats_data, fig = demonstrate_chi_square_distribution(df, size)

# Display the plot
st.pyplot(fig)

# Display the statistics
st.subheader("Statistical Properties")
df_stats = pd.DataFrame([
    {
        "Property": "Mean",
        "Theoretical": f"{stats_data['Theoretical Mean']:.4f}",
        "Sample": f"{stats_data['Sample Mean']:.4f}"
    },
    {
        "Property": "Variance",
        "Theoretical": f"{stats_data['Theoretical Variance']:.4f}",
        "Sample": f"{stats_data['Sample Variance']:.4f}"
    },
    {
        "Property": "Skewness",
        "Theoretical": f"{stats_data['Theoretical Skewness']:.4f}",
        "Sample": f"{stats_data['Sample Skewness']:.4f}"
    },
    {
        "Property": "Kurtosis",
        "Theoretical": f"{stats_data['Theoretical Kurtosis']:.4f}",
        "Sample": f"{stats_data['Sample Kurtosis']:.4f}"
    }
])
st.table(df_stats.set_index('Property'))
