from setuptools import setup, find_packages

setup(
    name="auto_refactor_engine",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "libcst",
        "black",
        "isort",
        "flake8",
        "pylint",
        "typer",
    ],
    entry_points={"console_scripts": ["aref=cli:app"]},
)
