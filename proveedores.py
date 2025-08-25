class Proveedores:
    def __init__(self,nitProvedor,nombreProveedor,direccionProveedor,telProveedor,correoProveedor,empresaProveedor):
        self.nitProvedor = nitProvedor
        self.nombrePorveedor = nombreProveedor
        self.direccionProveedor = direccionProveedor
        self.telProveedor = telProveedor
        self.correoProveedor = correoProveedor
        self.empresaProveedor = empresaProveedor

    def mostrarProveedror(self):
        return self.nitProvedor, self.nombrePorveedor, self.direccionProveedor, self.telProveedor, self.correoProveedor,self.empresaProveedor

    def ModificarProveedor(self):

    def eliminarProveedor(self):
