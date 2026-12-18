class Obra:
    def __init__ (self, codigo, titulo, precio, butacas):
        self.codigo=codigo
        self.titulo=titulo
        self.precio=precio
        self.butacas=butacas

    def vender_entradas(self, cantidad): # Antes: print + return False. Ahora lanza ValueError y la vista lo muestra
        if cantidad <=0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        if cantidad > self.butacas:
            raise ValueError(f"solo hay {self.butacas} butacas.")   
        self.butacas -= cantidad

class GestorObra: # Guarda la lista de obras y tiene un método por cada opción del menú
    def __init__(self):
        self.obras=[Obra(1, "Hamlet", 10.00, 120),Obra(2, "La casa de Bernarda", 8.00, 90)]
        
    def registrar_obra(self,titulo,precio,butacas):
        if titulo.strip() == "":
            raise ValueError("escriba el campo 'Titulo'.")
        nuevo=Obra(len(self.obras)+1, titulo, precio, butacas)
        self.obras.append(nuevo)
        return nuevo
    
    def buscar_obra(self, codigo):
        for obra in self.obras:
            if obra.codigo == codigo:
                return obra
        raise ValueError("No existe ese código.")

    def vender_obra(self,codigo, cantidad):
        obra = self.buscar_obra(codigo)
        obra.vender_entradas(cantidad)
        return obra