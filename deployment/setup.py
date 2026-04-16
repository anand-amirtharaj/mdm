from setuptools import setup, find_packages

setup(
    name="ubix-mdm-platform",
    version="1.0.0",
    packages=find_packages(include=["mdm_framework", "mdm_framework.*"]),
    install_requires=[
        "pyspark",
        "numpy",
        "pandas",
        "scikit-learn"
    ]
)