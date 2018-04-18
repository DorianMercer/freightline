from setuptools import setup, find_packages

setup(
    name="freightline",
    version="1.3.0",
    description="Freight & last-mile delivery management",
    packages=find_packages(),
    install_requires=["Flask>=0.12"],
)
