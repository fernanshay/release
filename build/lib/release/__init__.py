def saludar(nombre):
    return "Hola " + nombre + ", este es mi primer paquete pip!"python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade setuptools wheel
python setup.py bdist_wheel sdist
deactivate