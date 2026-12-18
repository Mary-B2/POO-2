import os
import tempfile
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView


class GraficoPlotly(QWebEngineView):
    def mostrar(self, fig):
        ruta = os.path.join(tempfile.gettempdir(), "grafico_teatro.html")
        fig.write_html(ruta, include_plotlyjs=True)
        self.load(QUrl.fromLocalFile(ruta))