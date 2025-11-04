from _database.UserRepository import UserRepository

class Productos:
    def __init__(self, sistema_login):
        self.ue = UserRepository()
        self.sistema_login = sistema_login

    def _preguntar_continuar(self, mensaje):
        """Método privado para preguntar si continuar"""
        while True:
            print(f"\n{mensaje}")
            opcion = input("1. Sí\n2. No\nOpción: ").strip()
                
            if opcion == "1":
                return True
            elif opcion == "2":
                return False
            else:
                print("Opción inválida")
        

    def agregar_producto(self):
        control = True
        while(control):
            print("\n")
            print("-----AGREGAR PRODUCTO-----")
            print("Ingrese los datos del producto: ")
            nombre = input("Nombre del producto: ").strip()
            descripcion = input("Descripcion del producto: ").strip()
            precio = input("Precio del producto").strip()
            categoria = input("Categoría del producto").strip()
            usuario_actual = self.sistema_login.obtener_usuario_actual()
            if self.ue.agregar_producto(nombre, descripcion, precio, categoria, usuario_actual['id']):
                print("¡Hecho!")
            else:
                print("Error al agregar el producto. Compruebe la validez de los datos")

            control = self._preguntar_continuar("¿Agregar otro producto?")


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

    def modificar_producto(self):
        control = True
        while(control):
            print("\n")
            print("-----MODIFICAR PRODUCTO-----")
            usuario_actual = self.sistema_login.obtener_usuario_actual()
            producto_seleccion = input("Ingrese el ID del producto que desea modificar: ")
            if not producto_seleccion.isdigit():
                print("El ID debe ser un número")
                continue
            print(f"El ID ingresado es {producto_seleccion}")
            if self._preguntar_continuar("¿Seguro que desea modificar?"):
                print("Ingrese los nuevos datos: ")
                nombre = input("Nombre: ")

                descripcion = input("Descripcion: ")
                
                precio = input("Ingrese el precio del producto: ")
                if not precio.isdigit():
                    print("El precio debe ser un valor numérico")
                    continue
                else:
                    float(precio)

                categoria = input("Categoría: ")

                if self.ue.actualizar_producto(producto_seleccion, nombre, descripcion, precio, categoria, usuario_actual['id']):
                    print("¡Hecho!")
                else:
                    print("Error al modificar")
                   
                control = self._preguntar_continuar("¿Desea modificar otro producto?")
            else:
                print("Operación cancelada")
                continue

    def obtener_lista_productos(self):
        print("\n")
        print("-----LISTA DE PRODUCTOS-----")
        lista = self.ue.obtener_lista_productos()
        for i in lista:
            print(f"Nombre: {i['nombre']}")
            print(f"Categoría: {i['categoria']}")
            print(f"Precio: {i['precio']}")
            print(f"Descripción: {i['descripcion']}")
            print(f"Modificado por: {i['modificado_por']}")
            print(f"Fecha de Creación en sistema: {i['fecha_creacion']}")
            print(f"Fecha de actualización: {i['fecha_actualizacion']}")
            print("\n")

    def obtener_producto_por_id(self):
        control = True
        while control:
            print("\n")
            print("-----FILTRAR PRODUCTO-----")
            id_producto = input("Ingrese el ID del producto: ")
            if not id_producto.isdigit():
                print("El ID debe ser un número")
                continue
            producto = self.ue.buscar_producto_por_id(id_producto)
            print("\n")
            for i in producto:
                print(f"Nombre: {i['nombre']}")
                print(f"Categoría: {i['categoria']}")
                print(f"Precio: {i['precio']}")
                print(f"Descripción: {i['descripcion']}")
                print(f"Fecha de Creación en sistema: {i['fecha_creacion']}")
                print(f"Fecha de actualización: {i['fecha_actualizacion']}")
                print("\n")
                control = self._preguntar_continuar("¿Filtrar otro producto?")



