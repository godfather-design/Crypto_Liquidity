from setuptools import setup, find_packages

setup(
    name="crypto_liquidity",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "streamlit",
        "pandas",
        "scikit-learn",
        "joblib",
        "matplotlib",
        "seaborn",
    ],
    entry_points={
        "console_scripts": [
            "crypto-liquidity=src.app_streamlit:main",
        ],
    },
    author="Your Name",
    description="Machine Learning project to predict crypto liquidity.",
    keywords="machine-learning, streamlit, crypto, liquidity",
)
