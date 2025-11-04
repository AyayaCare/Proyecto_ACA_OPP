from _database.UserRepository import UserRepository
import datetime
class SistemaLogin:
    def __init__(self):
        self.ue = UserRepository()
        self.usuario_actual = None
        self.intentos_fallidos = {}
        self.max_intentos = 3

    def verificar_bloqueo(self, email):
        if email in self.intentos_fallidos:
            intentos, tiempo_bloqueo = self.intentos_fallidos[email]
            if intentos > self.max_intentos:
                tiempo_transcurrido = (datetime.now() - tiempo_bloqueo).total_seconds()
                if tiempo_transcurrido <300:
                    tiempo_restante = int(300 - tiempo_transcurrido)
                else:
                    del self.intentos_fallidos[email]

    def login(self):
        control = True
        while control:
            print("\n")
            print("-----INICIAR SESIÓN-----")
            email = input("EMAIL: ")
            contraseña = input("CONTRASEÑA: ")

            if not email or not contraseña:
                print("Email y Contraseña son obligatorios")
                continue
            usuario = self.ue.verificar_datos_usuario(email, contraseña)
            if usuario:
                self.usuario_actual = usuario
                print("\n")
                print(f"Bienvenido, {usuario['nombre']}")
                return True

            else:
                print("Usuario o contraseña incorrectos")
                continue

    def logout(self):
        if self.usuario_actual:
            print(f"Sesión cerrada. Hasta luego, {self.usuario_actual['nombre']}")
            self.usuario_actual = None
            return True
        return False
    
    def es_admin(self):
        return self.usuario_actual and self.usuario_actual['rol'] == 'admin'
    
    def obtener_usuario_actual(self):
        return self.usuario_actual
    
    def esta_verificado(self):
        return self.usuario_actual is not None

    
    

            