#Esta clase se encarga de manejar la interfaz de inicio de sesión

from _database.UserRepository import UserRepository
import datetime
#Esta clase presenta la interfaz de inicio de sesión, haciendo uso de un objeto UserRepository()
class SistemaLogin:
    def __init__(self):
        self.ue = UserRepository()
        self.__usuario_actual = None
        self.__email = ""
        self.__contraseña = ""
        self.__usuario = None
        
    #Este método se encarga recibir los datos y ejecutar métodos del objeto UserRepository
    def login(self):
        control = True
        while control:
            print("\n")
            print("-----INICIAR SESIÓN-----")
            __email = input("EMAIL: ")
            __contraseña = input("CONTRASEÑA: ")

            if not __email or not __contraseña:
                print("Email y Contraseña son obligatorios")
                continue
            __usuario = self.ue.verificar_datos_usuario(__email, __contraseña)
            if __usuario:
                self.__usuario_actual = __usuario
                print("\n")
                print(f"Bienvenido, {__usuario['nombre']}")
                return True

            else:
                print("Usuario o contraseña incorrectos")
                continue

    #Este método cierra la sesión del usuario, cambiando el estado de la variable a contener 'None'            
    def logout(self):
        if self.__usuario_actual:
            print(f"Sesión cerrada. Hasta luego, {self.__usuario_actual['nombre']}")
            print("\n")
            self.__usuario_actual = None
            return True
        return False
    
    #Este método define si un usuario pertenece al rol de 'admin' 
    def es_admin(self):
        return self.__usuario_actual and self.__usuario_actual['rol'] == 'admin'
    
    #Este método retorna los datos del usuario 
    def obtener_usuario_actual(self):
        return self.__usuario_actual
    
    #Este método retorna True o False si existe un usuario actual, por ende, verifica su estado activo
    def esta_verificado(self):
        return self.__usuario_actual is not None

    
    

            