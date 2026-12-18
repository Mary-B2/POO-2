class Controlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        self.vista.btn_registrar.clicked.connect(self.registrar_obra) #antes: opción 1
        self.vista.btn_vender_entradas.clicked.connect(self.vender_entrada) #antes: opción 3
        self.vista.btn_grafico.clicked.connect(self.ver_grafico)
        self.vista.mostrar_obras(self.modelo.obras) #antes: opción 2

    def registrar_obra(self):
        try:
            titulo, precio, butacas = self.vista.pedir_registro()
            obra = self.modelo.registrar_obra(titulo, precio, butacas)
            self.vista.mostrar_obras(self.modelo.obras)
            self.vista.limpiar_registro()
            self.vista.mensaje(f"Registrado con el código {obra.codigo}.")
        except ValueError as e:
            self.vista.error(str(e))

    def vender_entrada(self):
        try:
            codigo, cantidad = self.vista.pedir_operacion()
            obra = self.modelo.buscar_obra(codigo)
            if not self.vista.confirmar(f" '{obra.titulo}'. cantidad: {cantidad}\n¿Confirma la operación 'vender'?"):
                return
            obra = self.modelo.vender_obra(codigo, cantidad)
            self.vista.mostrar_obras(self.modelo.obras)
            self.vista.mensaje(f"Listo. Quedan {obra.butacas} butacas.")
        except ValueError as e:
            self.vista.error(str(e))
    def ver_grafico(self):
        self.vista.mostrar_grafico(self.modelo.obras)