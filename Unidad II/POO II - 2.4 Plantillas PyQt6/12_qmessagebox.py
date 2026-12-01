# Ejemplo 12 · QMessageBox: validar   (diapositiva 16)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLineEdit,
                             QPushButton, QVBoxLayout, QMessageBox)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QMessageBox")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_cedula (QLineEdit con placeholder "Cédula") y btn ("Validar")
# 2. Función validar(): si la cédula está vacía -> QMessageBox.warning(...) y return
# 3. Si no está vacía -> QMessageBox.information(...)
# 4. Conecte el botón y agregue los 2 a la columna

txt_cedula = QLineEdit()
txt_cedula.setPlaceholderText("Cédula")
btn = QPushButton("Validar")    
def validar():
    cedula = txt_cedula.text()
    if not cedula:
        QMessageBox.warning(ventana, "Advertencia", "La cédula no puede estar vacía")
        return
    QMessageBox.information(ventana, "Información", f"Cédula ingresada: {cedula}")

btn.clicked.connect(validar)
columna.addWidget(txt_cedula)
columna.addWidget(btn)  



# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
