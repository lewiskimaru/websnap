from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = fh.read().splitlines()

setup(
    name="websnap",
    version="1.0.0",
    author="Lewis Kimaru",
    author_email="lewiskimaru01@gmail.com", 
    description="A Python tool that downloads and archives entire websites",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lewiskimaru/websnap",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "websnap=app:main",
        ],
    },
    include_package_data=True,
) 