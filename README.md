# kenbunshoku
This repository contains a project for managing, monitoring and observing tickets

# Instalación de paquetes iniciales:
# (Fedora):
sudo dnf install python3 python3-pip
# (Arch):
sudo pacman -S python python-pip

# Clonación del proyecto:
git clone [kenbunshoku](https://github.com/Crokwar/kenbunshoku.git)
cd kenbunshoku

# Creación del entorno aislado:
# (Fedora):
python3 -m venv venv

# (Arch):
python -m venv venv

# Activación del entorno:
source venv/bin/activate

# Instalación de las dependencias de datos:
pip install pandas openpyxl