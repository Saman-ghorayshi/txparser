from setuptools import setup, find_packages

setup(
    name="txparser",
    version="0.1.0",
   packages=find_packages(),
    description="parse bank statement CSVs into categorized JSON",
    python_requires=">=3.10",
    entry_points={"console_scripts": ["txparser=txparser.cli:main"]},
)
