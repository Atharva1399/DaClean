from setuptools import setup, find_packages

setup(
    name='DaClean',
    version='0.1.0',
    description='The Next-Gen Smart Data Cleaner for Python',
    author='Your Name',
    packages=find_packages(),
    install_requires=[
        'pandas',
    ],
    entry_points={
        'console_scripts': [
            'dacleans=cli.main:main',
        ],
    },
) 