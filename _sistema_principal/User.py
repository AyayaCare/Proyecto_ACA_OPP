from _database import UserRepository
from Validaciones import Validaciones
from _sistema_principal.EliminacionUsuarioUtils import EliminacionUsuarioUtils

#Esta clase se encarga de crear al usuario mediante la interacción del usuario y la aplicación
#de la clase UserRepository
class User:
    def crear_usuario(self):
        ue = UserRepository() #Instancia de la clase UserRepository
        validacion = Validaciones()
        print("A continuación, digite los datos del usuario que desea registrar\n")
        nombre = input("Nombre del usuario: \n")
        email = input("Correo electrónico del usuario: \n").strip() #strip() elimina espacios
        contraseña = input("Contraseña del usuario: \n").strip() #strip() elimina espacios

        
        errores = [] #Esta lista guarda strings que indican errores

        validacion.validacion_nombre(errores, nombre)

        validacion.validacion_email(errores, email)
 
        validacion.validacion_contraseña(errores, contraseña)

        if errores: 
            print("Errores encontrados: \n")
            for error in errores:
                print(error)
            return False
        
        ue.crear_usuario(nombre, email, contraseña)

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
        ue = UserRepository()
        control = True
        while(control):
            usuario_modificar = input("Escriba el ID del usuario que desea actualizar")
            if not usuario_modificar.isdigit():
                print("El ID debe ser un numero")
                continue
            int(usuario_modificar)
            ue.actualizar_usuario()


        


    



                    







