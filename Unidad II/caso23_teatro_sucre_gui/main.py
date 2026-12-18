import sys
from PyQt6 import QtWebEngineWidgets 
from PyQt6.QtWidgets import QApplication
from modelo import GestorObra
from vista import VistaObra
from controlador import Controlador

# Crea modelo, vista y controlador, y abre la ventana
if __name__ == "__main__":
    app = QApplication(sys.argv)
    modelo = GestorObra()
    vista = VistaObra()
    controlador = Controlador(modelo, vista)
    vista.show()
    sys.exit(app.exec())
