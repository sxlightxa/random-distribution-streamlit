# Statistical Distribution Explorer

This project provides an interactive Streamlit dashboard to explore the statistical properties of several common probability distributions:
- Normal
- Uniform
- Exponential
- Gamma
- Chi-square

## Description

The application allows you to:

1.  **Select a Distribution:** Choose from a list of five different statistical distributions.
2.  **Adjust Parameters:** Use interactive sliders to change the key parameters of the selected distribution (e.g., mean, standard deviation, sample size).
3.  **View Real-Time Updates:** The plot and statistical table update instantly as you adjust the parameters.
4.  **Compare Theoretical vs. Sample Data:** The dashboard displays a histogram of the generated sample data overlaid with the theoretical Probability Density Function (PDF). It also shows a table comparing the theoretical and sample statistics for the mean, variance, skewness, and kurtosis.

## Requirements

The script requires the following Python libraries, which are listed in the `requirements.txt` file:
- `numpy`
- `scipy`
- `matplotlib`
- `streamlit`

You can install these dependencies using pip:
```bash
pip install -r demonstrations/requirements.txt
```

## How to Run the Streamlit App Locally

To run the interactive dashboard on your local machine, navigate to the root directory of the repository and execute the following command:

```bash
streamlit run demonstrations/app.py
```

This will start a local web server and open the app in your default web browser.

## How to Deploy to Streamlit Community Cloud

You can deploy this application for free on Streamlit Community Cloud. Here are the steps:

1.  **Create a Public GitHub Repository:**
    *   If you haven't already, create a new public repository on your GitHub account.
    *   Push the contents of this project (including the `demonstrations` directory with `app.py`, `distributions.py`, and `requirements.txt`) to your new repository.

2.  **Sign Up for Streamlit Community Cloud:**
    *   Go to the [Streamlit Community Cloud website](https://share.streamlit.io/).
    *   Sign up for a free account using your GitHub account.

3.  **Deploy the App:**
    *   From your Streamlit dashboard, click the "**New app**" button.
    *   Under "**Deploy an app**", select your new GitHub repository from the dropdown menu.
    *   Choose the correct branch (usually `main` or `master`).
    *   Set the "**Main file path**" to `demonstrations/app.py`.
    *   Click the "**Deploy!**" button.

Streamlit will then build your application and deploy it. Once the deployment is complete, you will be redirected to your live web app.
