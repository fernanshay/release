from setuptools import setup, find_packages

setup(
    name="release",                           # Nombre del paquete
    version="0.1.0",                                # Versión inicial
    packages=find_packages(),                       # Paquetes a incluir
    description="Un paquete pip simple de saludo",  # Breve descripción
    author="Shay Guzman",                         # Tu nombre
    author_email="shayfernandog@gmail.com",                 # Tu correo electrónico
    url="https://github.com/fernanshay/relase",     # URL del proyecto
)