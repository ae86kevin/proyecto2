class Categoria:
    def __init__(self, id_categoria, nombre):
        self.id_categoria = id_categoria
        self.nombre = nombre

class Producto:
    def __init__(self, id_producto, nombreProducto, precio, id_categoria, total_compras=0, total_ventas=0, stock=0):
        self.id_producto = id_producto
        self.nombreProducto = nombreProducto
        self.precio = precio
        self.id_categoria = id_categoria
        self.total_compras = total_compras
        self.total_ventas = total_ventas
        self.stock = stock

    def agregarStock(self,cantidad):
        self.stock += cantidad
        self.total_compras += cantidad

    def ventas(self,cantidad):
        if cantidad>self.stock:
            print("stock insuficinete")
        else:
            self.stock -= cantidad
            self.total_compras += cantidad



