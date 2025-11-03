from _database import UserRepository
import Validaciones

#Esta clase se encarga de crear al usuario mediante la interacción del usuario y la aplicación
#de la clase UserRepository
class User:
    def crear_usuario(self):
        ue = UserRepository() #Instancia de la clase UserRepository
        validacion = Validaciones()
        print("A continuación, digite los datos del usuario que desea registrar")
        nombre = input("Nombre del usuario: ")
        email = input("Correo electrónico del usuario: ").strip() #strip() elimina espacios
        contraseña = input("Contraseña del usuario: ").strip() #strip() elimina espacios

        
        errores = [] #Esta lista guarda strings que indican errores
        if not nombre: #Condición: Si no se digita el nombre
            errores.append("El nombre es obligatorio") 
        elif len(nombre) < 2:
            errores.append("El nombre debe contener más de dos (2) caracteres")
        elif len(nombre) > 100:
            errores.append("El nombre es muy largo: Máximo de 100 caracteres")

        if not email: #Condición: Si no se digita email
            errores.append("El email es obligatorio")
        elif '@' not in email or '.' not in email:
            errores.append("El email debe contener '@' y '.'") 
        elif len(email) < 7:
            errores.append("El email digitado es muy corto")

        if not contraseña:
            errores.append("La contraseña es obligatoria")
        elif len(contraseña) < 5:
            errores.append("La contraseña digitada es muy corta")
        elif len(contraseña) > 50:
            errores.append("La contraseña digitada es muy extensa: Máximo de 50 caracteres")

        
        if errores: 
            print("Errores encontrados: ")
            for error in errores:
                print(error)
            return False
        ue.crear_usuario(nombre, email, contraseña)

