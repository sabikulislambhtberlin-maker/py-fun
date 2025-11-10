from setuptools import setup, find_packages

setup(
    name='calculator',
    version='0.1.0-SNAPSHOT',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[],
    author='Md. Sabikul Islam',
    author_email='sabikul.islam.bht.berlin@gmail.com',
    description='A simple calculator and collection utility project.',
    url='https://github.com/sabikulislambhtberlin-maker/calculator',
)
