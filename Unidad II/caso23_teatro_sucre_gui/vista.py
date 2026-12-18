import os
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QDialog, QVBoxLayout
CARPETA = os.path.dirname(os.path.abspath(__file__))

class VistaObra(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(CARPETA, "ventana.ui"), self) # crea los widgets del .ui
    
    # ----- pedir datos (antes eran input) -----
    def pedir_registro(self):
        return self.txt_titulo.text(), self.spn_precio.value(), self.spn_butacas.value()

    def pedir_operacion(self):
        return self.spn_codigo.value(), self.spn_cantidad.value()

    # ----- mostrar (antes eran print) -----
    def mostrar_obras(self, obras):
        self.tabla.setRowCount(len(obras))
        for fila, o in enumerate(obras):
            valores = [o.codigo, o.titulo, f"{o.precio:.2f}", o.butacas]
            for col, valor in enumerate(valores):
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

    def limpiar_registro(self):
        self.txt_titulo.clear()
        self.spn_precio.setValue(0)
        self.spn_butacas.setValue(0)

    def mensaje(self, mensaje):
        QMessageBox.information(self, "Teatro Sucre", mensaje)

    def error(self, mensaje):
        QMessageBox.warning(self, "Error", f"Error: {mensaje}")

    def confirmar(self, mensaje):
        r = QMessageBox.question(self, "Confirmar", mensaje)
        return r == QMessageBox.StandardButton.Yes

    def mostrar_grafico(self, lista):
        try:
            import plotly.graph_objects as go
            from grafico_plotly import GraficoPlotly
        except ImportError:
            self.error("instale plotly y PyQt6-WebEngine: pip install plotly PyQt6-WebEngine")
            return
        dialogo = QDialog(self)
        dialogo.setWindowTitle("Butacas por obra")
        dialogo.resize(640, 420)
        grafico = GraficoPlotly(dialogo)
        QVBoxLayout(dialogo).addWidget(grafico)
        fig = go.Figure(go.Bar(x=[o.titulo for o in lista], y=[o.butacas for o in lista],
                               text=[o.butacas for o in lista], marker_color="#3B4CB0"))
        fig.update_layout(title="Butacas disponibles", template="plotly_white")
        grafico.mostrar(fig)
        dialogo.exec()
