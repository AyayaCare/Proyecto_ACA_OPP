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
        control = True
        print("Elija el método de eliminación: \n")
        seleccion = input("1. Eliminación por ID.\n2. Eliminación por dirección de correo.\n")
        
        match seleccion:
            case "1":
                while control:
                    usuario_id = input("Ingrese el ID del usuario que desea eliminar: \n")
                    if not usuario_id.isdigit():
                         print("El ID debe ser un número")
                         continue
                    
                    int(usuario_id)
                    print(f"El id ingresado es: {usuario_id}\n")
                    try:
                        confirmar = int(input("¿Está seguro que desea eliminar?\n Presione '1' para confirmar o '2' para cancelar: "))
                    except ValueError:
                        print("Debe ingresar valores numéricos '1' o '2'")
                        continue

                    if confirmar == 1:
                        ue = UserRepository()
                        ue.eliminar_usuario_por_id(usuario_id)
                       
                        try:
                            otro_usuario = int(input("¿Desea eliminar otro usuario?\nPresione '1' para confirmar o '2' para cancelar"))
                        except ValueError:
                            print("Debe ingresar valores numéricos '1' o '2'")
                            control = False
                            continue
                            
                        if otro_usuario == 2:
                            control = False
                               
                        elif otro_usuario != 1:
                            print("Opción inválida")
                                
                    elif confirmar == 2:
                        print("En un momento, se le pedirá digitar nuevamente el ID del usuario")
                    else:
                        print("Opción no disponible")

            case "2":
                while control:
                    try:
                        correo_usuario = input("Ingrese el correo del usuario que desea eliminar: ")
                    except ValueError:
                        print("Valores inválidos para la dirección de correo")
                        continue

                    print(f"El correo ingresado es: {correo_usuario}\n")
                    try:
                        confirmar = int(input("¿Está seguro que desea eliminar?\n Presione '1' para confirmar o '2' para cancelar: "))
                    except ValueError:
                        print("Debe ingresar valores numéricos '1' o '2'")
                        continue

                    if confirmar == 1:
                        ue = UserRepository()
                        ue.eliminar_usuario_por_correo(correo_usuario)
                        try:
                            otro_usuario = int(input("¿Desea eliminar otro usuario?\nPresione '1' para confirmar o '2' para cancelar"))
                        except ValueError:
                            print("Debe ingresar valores numéricos '1' o '2'")
                            control = False
                            continue
                            
                        if otro_usuario == 2:
                            control = False
                               
                        elif otro_usuario != 1:
                            print("Opción inválida")
                                
                    elif confirmar == 2:
                        print("En un momento, se le pedirá digitar nuevamente el ID del usuario")
                    else:
                        print("Opción no disponible")




                    







