python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade setuptools wheel
python setup.py bdist_wheel sdist
deactivate# relase
First pip package
