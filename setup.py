from setuptools import setup, find_packages

setup(
    name="PhysicsEngine",
    version="0.1-pre",
    description="A hyper-realistic 3D physics engine with molecular simulation capabilities",
    author="Physics Chidc",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.24.0",
        "scipy>=1.10.0",
        "pygame>=2.5.0",
        "pyopengl>=3.1.0",
        "matplotlib>=3.7.0",
        "numba>=0.57.0",
        "pytest>=7.0.0",
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
    ],
)