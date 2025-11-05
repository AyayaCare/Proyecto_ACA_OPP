#Esta clase maneja los menús del sistema. Además, los métodos de requisitos funcionales de 
#la clase User y Products, se aplican aquí, así como la de la clase SistemaLogin

import hashlib
from _database.Database import DataBase
from _sistema_principal.SistemaLogin import SistemaLogin
from _sistema_principal.Products import Productos
from _sistema_principal.User import User

class MenuPrincipal:
    #Este constructor inicializa las instancias de clases
    def __init__(self):
        self.db = DataBase()
        self.sistema_login = SistemaLogin()
        self.control_producto = Productos(self.sistema_login)
        self.control_usuario = User(self.sistema_login)
    
    #Este método se encarga de mostrar un menú inicial
    def mostrar_menu_principal(self):
        while True:
            print("="*45)
            print("=== BIENVENIDO AL SISTEMA DE GESTIÓN ===")
            print("        === LIBRERÍA (CUN) ===")
            print("="*45)
            print("\n")
            print("1. Iniciar Sesión")
            print("2. Salir ")
            seleccion = input("Seleccione una opción: ")
            if seleccion == "1":
                if self.sistema_login.login():
                    if self.sistema_login.es_admin():
                        self.mostrar_menu_administrador()
                    else:
                        self.mostrar_menu_usuario()

            elif seleccion == "2":
                print("Hasta luego.")
                break
            else:
                print("Opción inválida")

    #Este método se encarga de mostrar un menú para administradores    
    def mostrar_menu_administrador(self):
        #Esta variable guarda la información del usuario actual
        usuario = self.sistema_login.obtener_usuario_actual()

        #Este bucle while funciona mientras la sesión del usuario se encuentre verificada
        while self.sistema_login.esta_verificado():
            print("\n")
            print("="*30)
            print("----GESTION INVENTARIO----")
            print("="*30)
            print("1. Agregar Producto")
            print("2. Modificar Producto")
            print("3. Ver Lista de Productos")
            print("4. Eliminar Producto")
            print("5. Buscar Producto por ID")
            print("\n")
            print("="*30)
            print("----GESTION DE USUARIOS----")
            print("="*30)
            print("6. Agregar Usuario")
            print("7. Modificar Usuario")
            print("8. Ver Lista de Usuarios")
            print("9. Eliminar Usuario")
            print("10. Buscar Usuario por ID")
            print("11. Buscar Usuario por correo")
            print("\n")
            print("="*30)
            print("----CUENTA----")
            print("12. Cerrar Sesión")
            print("="*30)
            opcion = input("Seleccione una opción: ")

            #Se implementa una serie de condicionales que utilizan los métodos de clases User y Products
            if opcion == "1":
                self.control_producto.agregar_producto()
            elif opcion == "2":
                self.control_producto.modificar_producto()
            elif opcion == "3":
                self.control_producto.obtener_lista_productos()
            elif opcion == "4":
                self.control_producto.eliminar_producto()
            elif opcion == "5":
                self.control_producto.obtener_producto_por_id()
            elif opcion == "6":
                self.control_usuario.crear_usuario()
            elif opcion == "7":
                self.control_usuario.modificar_usuario()
            elif opcion == "8":
                self.control_usuario.obtener_lista_usuarios()
            elif opcion == "9":
                self.control_usuario.eliminar_usuario()
            elif opcion == "10":
                self.control_usuario.obtener_usuario_por_id()
            elif opcion == "11":
                self.control_usuario.obtener_usuario_por_correo()
            elif opcion == "12":
                self.sistema_login.logout()
                break
            else:
                print("Opción inválida")

            input("Presione ENTER para continuar")

    #Este método se encarga de mostrar un menú específico para usuarios comunes
    def mostrar_menu_usuario(self):
        usuario = self.sistema_login.obtener_usuario_actual()
        while self.sistema_login.esta_verificado():
            print("\n")
            print("----GESTION INVENTARIO----")
            print("1. Ver Lista de Productos")
            print("2. Buscar Producto por ID")
            print("3. Cerrar Sesión")
            opcion = input("Seleccione una opción: ")
            if opcion == "1":
                self.control_producto.obtener_lista_productos()
                
            elif opcion=="2":
                self.control_producto.obtener_producto_por_id()

            elif opcion == "3":
                self.sistema_login.logout()
                break
            else:
                print("opción inválida")

            input("Presione Enter para continuar")





