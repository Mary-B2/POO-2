import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QHeaderView, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui)
CARPETA = Path(__file__).parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # Ruta completa al .ui: funciona desde cualquier carpeta
        loadUi(str(CARPETA / "ventana_principal.ui"), self)

        self.txt_Direccion.setPlaceholderText("Ingrese su direccion")
        self.cbx_estado_civil.setCurrentIndex(-1)  # combo vacío al inicio
        self.cbx_estado_civil.setPlaceholderText("Seleccione una opcion")
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # Señal → función
        self.btn_Guardar.clicked.connect(self.guardar)
        self.btn_Limpiar.clicked.connect(self.limpiar)

    def guardar(self):
        if self.rd_Masculino.isChecked():
            genero = "Masculino"
        elif self.rb_Femenino.isChecked():
            genero = "Femenino"
        else:
            genero = "No escogio"

        if self.chk_Terminos.isChecked():
            acepto = "Si acepto los terminos"
        else:
            acepto = "No acepto los terminos"

        # El orden debe coincidir con los encabezados de la tabla
        datos = [
            self.txt_Nombre.text(),
            self.txt_Apellido.text(),
            self.txt_Cedula.text(),
            self.txt_Celular.text(),
            self.txt_Direccion.toPlainText(),
            self.cbx_estado_civil.currentText(),
            genero,
            acepto,
        ]
        fila = self.tabla.rowCount()
        self.tabla.insertRow(fila)
        for col, valor in enumerate(datos):
            self.tabla.setItem(fila, col, QTableWidgetItem(valor))

        QMessageBox.information(self, "Informacion", "Datos guardados correctamente")
        self.limpiar(avisar=False)

    def limpiar(self, avisar=True):
        self.txt_Nombre.clear()
        self.txt_Apellido.clear()
        self.txt_Cedula.clear()
        self.txt_Celular.clear()
        self.txt_Direccion.clear()
        self.cbx_estado_civil.setCurrentIndex(-1)
        # Para desmarcar radios exclusivos hay que quitar la exclusividad un momento
        for rb in (self.rd_Masculino, self.rb_Femenino):
            rb.setAutoExclusive(False)
            rb.setChecked(False)
            rb.setAutoExclusive(True)
        self.chk_Terminos.setChecked(False)
        if avisar:
            QMessageBox.warning(self, "Informacion", "Se limpiaron los campos")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana_principal = VentanaPrincipal()
    ventana_principal.show()
    sys.exit(app.exec())