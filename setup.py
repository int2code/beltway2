# -*- coding: utf-8 -*-
from setuptools import setup, find_packages
from beltway2 import __version__ as version


long_description = """
Beltway2 is a threaded WAMP client (a loose port of Autobahn) and fork of original beltway.
"""

with open('requirements.txt') as f:
    reqs = f.read().splitlines()

setup(
    name='beltway2',
    version=version,
    author='Marcin Tomiczek',
    url='https://github.com/int2code/beltway2',
    license='MIT',
    description='Threaded WAMP client',
    long_description=long_description,
    packages=find_packages(),
    include_package_data=True,
    install_requires=reqs,
    setup_requires=['nose>=1.0'],
    tests_require=['nose>=1.0.3'],
    test_suite='nose.collector',
    zip_safe=False
)
