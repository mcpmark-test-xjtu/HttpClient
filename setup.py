from setuptools import setup, find_packages

setup(
    name="httpclient",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.7",
    author="HttpClient Contributors",
    description="A simple HTTP request library",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    license="MIT",
)

