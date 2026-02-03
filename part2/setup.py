from setuptools import setup, find_packages

setup(
    name="Topsis-Alysha-102303731",
    version="1.0.0",
    author="Alysha",
    description="TOPSIS implementation using Python",
    packages=find_packages(),
    install_requires=["pandas", "numpy", "openpyxl"],
    entry_points={
        "console_scripts": [
            "topsis=topsis.topsis:main"
        ]
    },
)
