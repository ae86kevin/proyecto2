from abc import ABC, abstractmethod

class Producto(ABC):
    def __str__(self, idproducto: int, nombre: str, precio: float, idcategoria):
        self.idproducto = idproducto
        self.nombre = nombre
        self.precio = precio
        self.idcategoria = idcategoria



    @abstractmethod
    def obtenerPprecio(self):
        pass
    @abstractmethod

    def obtnerCodiogo(self):
        pass

    def __str__(self):
        return f"Producto{self.idproducto} {self.nombre}  Q{self.precio:.2f} - Cat: {self.idcategoria}"




class Inventario(ABC):
    def __init__(self, producto: Producto, stockinicial):
        self.producto = producto
        self.stock = stockinicial
        self.totalventas = 0

    @abstractmethod
    def disminuirStock(self, cantidad: int):
        pass

    @abstractmethod
    def aumentarStock(self, cantidad: int):
        pass

    def __str__(self):
        return f"{self._producto} Stock: {self._stock} Ventas: {self._total_ventas}"




while True:
    print("\nManejo de productos")
    print("1. Ingresar nuevo producto")
    print("2. Mostrar inventario")
    print("3. Aumentar stock")
    print("4. Disminuir stock (venta)")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":


