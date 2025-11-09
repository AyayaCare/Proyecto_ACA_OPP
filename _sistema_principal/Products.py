#Esta clase se encarga de preparar los métodos que implementan los métodos de la clase
#UserRepository, pero agregando una interfaz y condiciones

from _database.UserRepository import UserRepository

class Productos:
    #Constructor inicializa instancias para clases de UserRepository y recibe un parámetro de un
    #objeto SistemaLogin
    def __init__(self, sistema_login):
        self.ue = UserRepository()
        self.sistema_login = sistema_login
        self.__nombre = ""
        self.__descripcion = ""
        self.__categoria = ""
        self.__precio = None
        self.__usuario_actual = None
        self.__producto = None

    #Este método recibe un texto de parámetro, que será la pregunta, y recibirá respuestas a opciones
    #'sí' y 'no', retornando True o False según sea el caso
    def _preguntar_continuar(self, mensaje):
        
        while True:
            print(f"\n{mensaje}")
            opcion = input("1. Sí\n2. No\nOpción: ").strip()
                
            if opcion == "1":
                return True
            elif opcion == "2":
                return False
            else:
                print("Opción inválida")
        
    #Este método recibe los datos que serán argumentos para la query de agregar producto
    def agregar_producto(self):
        control = True
        while(control):
            print("\n")
            print("-----AGREGAR PRODUCTO-----")
            print("Ingrese los datos del producto: ")
            __nombre = input("Nombre del producto: ").strip()
            __descripcion = input("Descripcion del producto: ").strip()
            __precio = input("Precio del producto: ").strip()
            __categoria = input("Categoría del producto: ").strip()
            __usuario_actual = self.sistema_login.obtener_usuario_actual()
            if self.ue.agregar_producto(__nombre, __descripcion, __precio, __categoria, __usuario_actual['id']):
                print("¡Hecho!")
            else:
                print("Error al agregar el producto. Compruebe la validez de los datos")

            control = self._preguntar_continuar("¿Agregar otro producto?")

    #Este método se encarga de eliminar un producto a partir de su ID
    def eliminar_producto(self):
        control = True
        while(control):
            print("\n")
            print("-----ELIMINAR PRODUCTO-----")
            producto_seleccion = input("Ingrese el ID del producto que desea eliminar: ")
            if not producto_seleccion.isdigit():
                print("El ID debe ser un número")
                continue
            print(f"El ID ingresado es {producto_seleccion}")
            if self._preguntar_continuar("¿Seguro que desea eliminar?"):
                if self.ue.eliminar_producto(producto_seleccion):
                    print("¡Hecho!")
                else:
                    print("Error al eliminar")
                   
                control = self._preguntar_continuar("¿Desea eliminar otro producto?")
            else:
                print("Operación cancelada")
                continue
    
    #Este método se encarga de modificar los datos de un producto existentes en la DB 
    def modificar_producto(self):
        control = True
        while(control):
            print("\n")
            print("-----MODIFICAR PRODUCTO-----")
            __usuario_actual = self.sistema_login.obtener_usuario_actual()
            producto_seleccion = input("Ingrese el ID del producto que desea modificar: ")
            if not producto_seleccion.isdigit():
                print("El ID debe ser un número")
                continue
            print(f"El ID ingresado es {producto_seleccion}")
            if self._preguntar_continuar("¿Seguro que desea modificar?"):
                print("Ingrese los nuevos datos: ")
                __nombre = input("Nombre: ")

                __descripcion = input("Descripcion: ")
                
                __precio = input("Ingrese el precio del producto: ")
                if not __precio.isdigit():
                    print("El precio debe ser un valor numérico")
                    continue
                else:
                    float(__precio)

                __categoria = input("Categoría: ")

                if self.ue.actualizar_producto(producto_seleccion, __nombre, __descripcion, __precio, __categoria, __usuario_actual['id']):
                    print("¡Hecho!")
                else:
                    print("Error al modificar")
                   
                control = self._preguntar_continuar("¿Desea modificar otro producto?")
            else:
                print("Operación cancelada")
                continue
    
    #Este método imprime una lista organizada de los productos de la DB
    def obtener_lista_productos(self):
        print("\n")
        print("-----LISTA DE PRODUCTOS-----")
        lista = self.ue.obtener_lista_productos()
        for i in lista:
            print(f"ID: {i['id']}")
            print(f"Nombre: {i['nombre']}")
            print(f"Categoría: {i['categoria']}")
            print(f"Precio: {i['precio']}")
            print(f"Descripción: {i['descripcion']}")
            print(f"Modificado por: {i['modificado_por']}")
            print(f"Fecha de Creación en sistema: {i['fecha_creacion']}")
            print(f"Fecha de actualización: {i['fecha_actualizacion']}")
            print("\n")

    #Este método filtra un producto a partir de su ID
    def obtener_producto_por_id(self):
        control = True
        while control:
            print("\n")
            print("-----FILTRAR PRODUCTO-----")
            id_producto = input("Ingrese el ID del producto: ")
            if not id_producto.isdigit():
                print("El ID debe ser un número")
                continue
            __producto = self.ue.buscar_producto_por_id(id_producto)
            print("\n")
            for i in __producto:
                print(f"Nombre: {i['nombre']}")
                print(f"Categoría: {i['categoria']}")
                print(f"Precio: {i['precio']}")
                print(f"Descripción: {i['descripcion']}")
                print(f"Fecha de Creación en sistema: {i['fecha_creacion']}")
                print(f"Fecha de actualización: {i['fecha_actualizacion']}")
                print("\n")
                control = self._preguntar_continuar("¿Filtrar otro producto?")



