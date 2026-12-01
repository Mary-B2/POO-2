# Ejemplo 13 · QTableWidget: tabla   (diapositiva 17)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLineEdit,
                             QPushButton, QVBoxLayout, QTableWidget,
                             QTableWidgetItem)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QTableWidget")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_nombre (QLineEdit) y btn_agregar ("Agregar a la tabla")
# 2. Cree tabla = QTableWidget(0, 2) con encabezados ["N.º", "Nombre"]
# 3. Función agregar(): fila = rowCount() -> insertRow(fila) -> setItem(fila, columna, QTableWidgetItem(texto))
# 4. Conecte el botón y agregue los 3 a la columna
txt_nombre = QLineEdit()
txt_nombre.setPlaceholderText("Ingrese el nombre")
btn_agregar = QPushButton("Agregar a la tabla")
tabla = QTableWidget(0, 2)
tabla.setHorizontalHeaderLabels(["N.º", "Nombre"])  
def agregar():
    nombre = txt_nombre.text()
    if nombre:
        fila = tabla.rowCount()
        tabla.insertRow(fila)
        tabla.setItem(fila, 0, QTableWidgetItem(str(fila + 1)))
        tabla.setItem(fila, 1, QTableWidgetItem(nombre))
        txt_nombre.clear()
btn_agregar.clicked.connect(agregar)
columna.addWidget(txt_nombre)
columna.addWidget(btn_agregar)
columna.addWidget(tabla)



# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.resize(400, 350)
ventana.show()
sys.exit(app.exec())
