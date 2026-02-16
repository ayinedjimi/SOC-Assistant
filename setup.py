"""Setup for SOC-Assistant
Author: Ayi NEDJIMI
"""
from setuptools import setup, find_packages

setup(
    name="soc-assistant",
    version="1.0.0",
    author="Ayi NEDJIMI",
    author_email="contact@ayinedjimi-consultants.fr",
    description="RAG-Powered SOC Assistant",
    url="https://github.com/ayinedjimi/SOC-Assistant",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.11",
    install_requires=["langchain>=0.1.0", "chromadb>=0.4.0", "openai>=1.3.0"],
)
