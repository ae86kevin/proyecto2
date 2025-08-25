class Clientes:
    def __init__(self,nit,nombre,direccion,telefono,correo):
        self.nit = nit
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo

    def mostrar(self):
        return self.nit, self.nombre, self.direccion, self.telefono, self.correo
    