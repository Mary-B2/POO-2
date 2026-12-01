# Ejemplo 11 · QCheckBox y QRadioButton   (diapositiva 15)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QCheckBox,
                             QRadioButton, QPushButton, QLabel,
                             QVBoxLayout, QHBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QCheckBox y QRadioButton")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree rb_masculino y rb_femenino (QRadioButton) y póngalos en fila_genero (QHBoxLayout)
# 2. Cree chk_terminos (QCheckBox), btn ("Revisar") y lbl
# 3. Función revisar(): use isChecked() en los radios y en la casilla
# 4. Conecte el botón; columna.addLayout(fila_genero) y agregue chk_terminos, btn y lbl

rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
fila_genero = QHBoxLayout()
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)      
chk_terminos = QCheckBox("Acepto los términos y condiciones")
btn = QPushButton("Revisar")
lbl = QLabel("")    
def revisar():
    genero = "Masculino" if rb_masculino.isChecked() else "Femenino" if rb_femenino.isChecked() else "No seleccionado"
    terminos = "Aceptados" if chk_terminos.isChecked() else "No aceptados"
    lbl.setText(f"Género: {genero}\nTérminos: {terminos}")

btn.clicked.connect(revisar) 
columna.addLayout(fila_genero)
columna.addWidget(chk_terminos)
columna.addWidget(btn)
columna.addWidget(lbl)   



# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
