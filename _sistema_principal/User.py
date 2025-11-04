from _database.UserRepository import UserRepository
from _sistema_principal.Validaciones import Validaciones
from .EliminacionUsuarioUtils import EliminacionUsuarioUtils
from .Products import Productos

#Esta clase se encarga de crear al usuario mediante la interacción del usuario y la aplicación
#de la clase UserRepository
class User:
    def __init__(self, sistema_login):
        self.ue = UserRepository()
        self.pr = Productos(sistema_login)
        self.validacion = Validaciones()

    def crear_usuario(self):

        print("A continuación, digite los datos del usuario que desea registrar\n")
        nombre = input("Nombre del usuario: \n")
        email = input("Correo electrónico del usuario: \n").strip() #strip() elimina espacios
        contraseña = input("Contraseña del usuario: \n").strip() #strip() elimina espacios

        print("Seleccione el rol del usuario")
        print("1. Usuario (Solo consultas))")
        print("2. Administrador (Acceso Completo sobre Gestión)")
        seleccion_rol = input("Opción: ")
        if seleccion_rol == "2":
            rol = "admin"
        else:
            rol = "usuario"


        
        errores = [] #Esta lista guarda strings que indican errores

        self.validacion.validacion_nombre(errores, nombre)

        self.validacion.validacion_email(errores, email)
 
        self.validacion.validacion_contraseña(errores, contraseña)

        if errores: 
            print("Errores encontrados: \n")
            for error in errores:
                print(error)
            return False
        
        if self.ue.crear_usuario(nombre, email, contraseña, rol):
            print("Usuario creado Exitosamente")
            return True
        else:
            print("Error al crear usuario")
            return False

    def eliminar_usuario(self): #Este método se encarga de la eliminación de usuarios
        utils = EliminacionUsuarioUtils()
        ue = UserRepository()
        control = True
        print("Elija el método de eliminación: \n")
        seleccion = input("1. Eliminación por ID.\n2. Eliminación por dirección de correo.\n")
        
        match seleccion:
            case "1":
                utils.confirmar("id", ue.eliminar_usuario_por_id)

            case "2":
                utils.confirmar("correo", ue.eliminar_usuario_por_correo)
            
    def modificar_usuario(self):
        control = True
        while(control):
            print("\n")
            print("-----MODIFICAR USUARIO-----")
            usuario_actual = self.pr.sistema_login.obtener_usuario_actual()
            usuario_seleccion = input("Ingrese el ID del usuario que desea modificar: ")
            if not usuario_seleccion.isdigit():
                print("El ID debe ser un número")
                continue
            print(f"El ID ingresado es {usuario_seleccion}")
            if self.pr._preguntar_continuar("¿Seguro que desea modificar?"):
                print("Ingrese los nuevos datos: ")
                nombre = input("Nombre: ").strip()

                email = input("Email: ").strip()
                
                contraseña = input("Contraseña: ")
                
                print("Seleccione el rol del usuario")
                print("1. Usuario (Solo consultas))")
                print("1. Administrador (Acceso Completo sobre Gestión)")
                seleccion_rol = input("Opción: ")
                if seleccion_rol == "2":
                    rol = "admin"
                else:
                    rol = "usuario"

                errores = [] #Esta lista guarda strings que indican errores

                self.validacion.validacion_nombre(errores, nombre)

                self.validacion.validacion_email(errores, email)
 
                self.validacion.validacion_contraseña(errores, contraseña)

                if errores: 
                    print("Errores encontrados: \n")
                    for error in errores:
                        print(error)
                    
                    control = False
                    return False

                if self.ue.actualizar_usuario(usuario_seleccion, nombre, email, contraseña, rol):
                    print("¡Hecho!")
                else:
                    print("Error al modificar")
                   
                control = self.pr._preguntar_continuar("¿Desea modificar otro usuario?")
            else:
                print("Operación cancelada")
                continue
    
    def obtener_usuario_por_id(self):
        control = True
        while control:
            print("\n")
            print("-----FILTRAR USUARIO-----")
            id_usuario = input("Ingrese el ID del usuario: ")
            if not id_usuario.isdigit():
                print("El ID debe ser un número")
                continue
            usuario = self.ue.buscar_usuario_por_id(id_usuario)
            for i in usuario:
                print(f"ID: {i['id']}")
                print(f"Nombre: {i['nombre']}")
                print(f"Correo: {i['email']}")
                print(f"Rol: {i['rol']}")
                print(f"Fecha Creación: {i['fecha_creacion']}")
                print(f"Fecha Actualización: {i['fecha_actualizacion']}")
                print(f"Modificado por: {i['modificado_por']}")
                print("\n")

            control = False

    
    def obtener_usuario_por_correo(self):
        control = True
        while control:
            print("-----FILTRAR USUARIO-----")
            correo_usuario = input("Ingrese el correo del usuario: ")
            usuario = self.ue.buscar_usuario_por_email(correo_usuario)
            for i in usuario:
                print(f"Nombre: {i['nombre']}")
                print(f"Correo: {i['email']}")
                print(f"Rol: {i['rol']}")
                print(f"Fecha Creación: {i['fecha_creacion']}")
                print(f"Fecha Actualización: {i['fecha_actualizacion']}")
                print(f"Modificado por: {i['modificado_por']}")
                print("\n")
                control = self.pr._preguntar_continuar("¿Desea buscar otro usuario?")
    

    def obtener_lista_usuarios(self):
        print("-----LISTA DE USUARIOS-----")
        lista = self.ue.obtener_lista_usuarios()
        for i in lista:
                print(f"ID: {i['id']}")
                print(f"Nombre: {i['nombre']}")
                print(f"Correo: {i['email']}")
                print(f"Rol: {i['rol']}")
                print(f"Fecha Creación: {i['fecha_creacion']}")
                print(f"Fecha Actualización: {i['fecha_actualizacion']}")
                print(f"Modificado por: {i['modificado_por']}")
                print("\n")





        


    



                    







