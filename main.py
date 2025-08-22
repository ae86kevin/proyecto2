from abc import ABC, abstractmethod

class Producto(ABC):
    def __init__(self, idproducto: int, nombre: str, precio: float, idcategoria: str):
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
    def __init__(self, producto: Producto, stockinicia: int):
        self.producto = producto
        self.stock = stockinicia
        self.totalventas = 0

    @abstractmethod
    def disminuirStock(self, cantidad: int):
        pass

    @abstractmethod
    def aumentarStock(self, cantidad: int):
        pass

    def __str__(self):
        return f"{self.producto} stock: {self.stock} ventas: {self.totalventas}"

class RegistroInvetario(Inventario):

    def desminuirStock(self, cantidad: int):
        if cantidad < self.stock:
            self.stock -= cantidad
            self.totalventas -= cantidad
        else:
            print("No se puedo desminuir stock")

    def aumentarStock(self, cantidad: int):
        self.stock += cantidad


class ventas:
    def __init__(self):
        self.historial={}




def MenuPrincipa():
    producto = {}
    inventario = {}
    ventas={}

    seleccion = "0"
    while True:
        print("\nAdministracion de productos")
        print("1. Ingresar nuevo producto")
        print("2. Mostrar inventario")
        print("3. Aumentar stock")
        print("4. Disminuir stock (venta)")
        print("5. Mostrar historial de ventas")
        print("6. Salir")

        seleccion = input("seleccione una opcion ")

        match seleccion:
            case "1":
                idproducto = int(input("ingresa un producto: "))
                nombre = input("ingresa un nombre: ")
                precio = float(input("ingresa un precio: "))
                stock=int(input("ingresa un stock: "))







