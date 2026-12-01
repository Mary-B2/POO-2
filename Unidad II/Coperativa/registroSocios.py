import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Sistema de registro de socios")
ventana.resize(900, 600)
contenedor = QWidget()
columna = QVBoxLayout()

lbl_titulo=QLabel("REGISTRO DE SOCIOS")
columna.addWidget(lbl_titulo)
formulario = QFormLayout()
l_horizontal=QHBoxLayout()
l_generos=QHBoxLayout()

txt_cedula = QLineEdit()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_celular = QLineEdit()
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese la dirección")
txt_direccion.setMaximumHeight(60)
cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Ahorros", "Plazo fijo", "Corriente"])
btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
btn_eliminar = QPushButton("Eliminar")
lbl_total = QLabel("Total de socios: 0")
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chbx_terminos = QCheckBox("Acepta términos y condiciones")
tabla = QTableWidget(0, 8)
tabla.setHorizontalHeaderLabels(["Cédula","Nombres", "Apellidos", "Celular","Dirección", "Tipo de Cuenta", "Género", "Acepta términos"])

def guardar():  
    cedula = txt_cedula.text()
    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    celular = txt_celular.text()
    direccion = txt_direccion.toPlainText()
    tipo_cuenta = cbx_tipo_cuenta.currentText()
    if len(cedula) != 10 or not cedula.isdigit():
        QMessageBox.warning(ventana, "Advertencia", "Ingrese una cédula válida de 10 dígitos")
        return
    filatabla = tabla.rowCount()
    tabla.insertRow(filatabla)
    tabla.setItem(filatabla, 0, QTableWidgetItem(cedula))
    tabla.setItem(filatabla, 1, QTableWidgetItem(nombre))
    tabla.setItem(filatabla, 2, QTableWidgetItem(apellido))
    tabla.setItem(filatabla, 3, QTableWidgetItem(celular))
    tabla.setItem(filatabla, 4, QTableWidgetItem(direccion))
    tabla.setItem(filatabla, 5, QTableWidgetItem(tipo_cuenta))

    genero=""
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No escogió"
    acepto=""
    if chbx_terminos.isChecked():
        acepto="Sí acepto los términos"
    else: 
        acepto="No acepto los términos"
    tabla.setItem(filatabla, 6, QTableWidgetItem(genero))
    tabla.setItem(filatabla, 7, QTableWidgetItem(acepto))
    QMessageBox.information(ventana, "Información", "Datos guardados correctamente")  
    actualizar_total()  
    limpiar()

def actualizar_total():
    lbl_total.setText(f"Total de socios: {tabla.rowCount()}")

def limpiar():
    txt_cedula.clear()
    txt_nombre.clear()
    txt_apellido.clear() 
    txt_celular.clear()
    txt_direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setAutoExclusive(False)
    rb_femenino.setAutoExclusive(False)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    rb_masculino.setAutoExclusive(True)
    rb_femenino.setAutoExclusive(True)
    chbx_terminos.setChecked(False)

def eliminar():
    fila = tabla.currentRow()
    if fila == -1:
        QMessageBox.warning(ventana, "Advertencia", "Seleccione un socio de la tabla")
        return
    tabla.removeRow(fila)
    actualizar_total()

btn_guardar.clicked.connect(guardar)    
btn_limpiar.clicked.connect(limpiar)
btn_eliminar.clicked.connect(eliminar)
l_horizontal.addWidget(btn_guardar)
l_horizontal.addWidget(btn_limpiar)
l_horizontal.addWidget(btn_eliminar)

formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Apellido:"), txt_apellido)
formulario.addRow(QLabel("Celular:"), txt_celular)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Tipo de Cuenta:"), cbx_tipo_cuenta)
formulario.addRow(QLabel("Género:"), l_generos)
l_generos.addWidget(rb_femenino)
l_generos.addWidget(rb_masculino)

columna.addLayout(formulario)
columna.addWidget(chbx_terminos)
columna.addLayout(l_horizontal)
columna.addWidget(tabla)
columna.addWidget(lbl_total)

#-----------------------------------
contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())