#Esta clase se encarga de guardar las querys disponibles para los usuarios

import hashlib
from _database.Database import DataBase

class UserRepository: 
    def __init__(self):
        self.db = DataBase()

    #Método para aplicar hash a la contraseña para seguridad                   
    def hash_contraseña(self, contraseña):
        return hashlib.sha256(contraseña.encode()).hexdigest() 

    #Método que crea a un usuario a partir de una query
    def crear_usuario(self, nombre, email, password, rol):
        hashear_contraseña = self.hash_contraseña(password)
        query = "INSERT INTO libreria.users (nombre, email, password, rol) VALUES (%s, %s, %s, %s)"
        return self.db.execute_query(query, (nombre, email, hashear_contraseña, rol))
    
    #Método para filtrar usuario por me dio de su dirección de correo
    def buscar_usuario_por_email(self, email):
        query = "SELECT * FROM libreria.users WHERE email = %s"
        usuario = self.db.fetch(query, (email,)) #La coma es necesaria para que se reconozca como tupla dado que solo tiene un elemento
                                              #y execute requiere que los parámetros sean pasados como tupla
        if usuario:
            print(f"Usuario obtenido con correo: {email}")
            return usuario
        else:
            (f"No se encuentra usuario con correo: {email}")
            return []
        
    #Método para filtrar usuario por medio de su id    
    def buscar_usuario_por_id(self, usuario_id):
        query = "SELECT * FROM libreria.users WHERE id = %s"
        usuario= self.db.fetch(query, (usuario_id,))
        if usuario:
            print(f"Usuario obtenido con id {usuario_id}: ")
            return usuario
        else:
            print(f"No se encontró usuario con ID: {usuario_id}")
            return[]

    #Método para filtrar producto por medio de su id
    def buscar_producto_por_id(self, producto_id):
        query = "SELECT * FROM libreria.producto WHERE id = %s"
        producto=  self.db.fetch(query, (producto_id,))
        if producto:
            print(f"Producto obtenido con id {producto_id}: ")
            return producto
        else:
            print(f"No se encontró producto con ID: {producto_id}")
            return []

    
    #Método para eliminar usuario por medio de su correo
    def eliminar_usuario_por_correo(self, email):
        query = "DELETE FROM libreria.users WHERE email = %s"
        usuario =  self.db.execute_query(query, (email,))
        if usuario:
            print(f"Eliminando usuario con correo: {email} ")
            return usuario
        else:
            print(f"No se encontró usuario con correo: {email}")
    
    #Método para eliminar usuario por medio de su id
    def eliminar_usuario_por_id(self, id_usuario):
        query = "DELETE FROM libreria.users WHERE id = %s"
        usuario = self.db.execute_query(query, (id_usuario,))
        if usuario:
            print(f"Eliminando usuario con ID: {id_usuario} ")
            return usuario
        else:
            print(f"No se encontró usuario con ID: {id_usuario}")
    
    #Este método realiza una query de consulta completa de los usuario por orden alfabético
    def obtener_lista_usuarios(self):
        query = "SELECT * FROM libreria.users ORDER BY nombre ASC"
        return self.db.fetch(query)
    
    #Este método realiza una query  de consulta completa de los productos por orden alfabético
    def obtener_lista_productos(self):
        query = "SELECT * FROM libreria.producto ORDER BY nombre ASC"
        return self.db.fetch(query)
    
    #Este método agrega un producto mediante una query y a partir de sus datos
    def agregar_producto(self, nombre, descripcion, precio, categoria, modificado_por):
        query = "INSERT INTO libreria.producto (nombre, descripcion, precio, categoria, modificado_por) VALUES (%s, %s, %s, %s, %s)"
        print ("Agregando producto:" , nombre, descripcion, precio, categoria)
        return self.db.execute_query(query, (nombre, descripcion, precio, categoria, modificado_por))

    #Este método recibe un id de un producto que será eliminado
    def eliminar_producto(self, producto_id):
        query = "DELETE FROM libreria.producto WHERE id = %s"
        producto = self.db.execute_query(query, (producto_id,))
        if producto:
            print(f"Eliminando producto con ID: {producto_id} ")
            return producto
        else:
            print(f"No se encontró producto con ID: {producto_id}")
    
    #Este método actualiza los datos de un producto
    def actualizar_producto(self, producto_id, nombre, descripcion, precio, categoria, modificado_por):
        query = "UPDATE libreria.producto SET nombre = %s, descripcion = %s, precio = %s, categoria = %s, modificado_por = %s WHERE id = %s"
        producto = self.db.execute_query(query, (nombre, descripcion, precio, categoria, modificado_por, producto_id))
        
        return producto
       
    #Este método actualiza los datos de un usuario
    def actualizar_usuario(self, usuario_id, nombre, email, password, rol, modificado_por):
        hashear_contraseña = self.hash_contraseña(password)
        query = "UPDATE libreria.users SET nombre = %s, email = %s, password = %s, modificado_por = %s, rol = %s WHERE id = %s"
        print("Actualizando usuario con ID:", usuario_id)
        return self.db.execute_query(query, (nombre, email, hashear_contraseña, modificado_por, rol, usuario_id))
    
    #Este método verifica los datos de un usuario
    def verificar_datos_usuario(self, email, password):
        usuario = self.buscar_usuario_por_email(email)
        if not usuario or len(usuario) == 0:
            return None
        usuario = usuario[0]
        hashear_contraseña = self.hash_contraseña(password)
        if usuario['password'] == hashear_contraseña:
            return usuario
        return None


    #Método temporal comentado. Se utilizó una única vez para crear un usuario admin de prueba.
    """def crear_admin_test(self):
        nombre = "Melody Admin"
        email = "melody@admin.com"
        password = "12345"
        rol = "admin"

        password_hash = self.hash_contraseña(password)

        query =  "INSERT INTO libreria.users (nombre, email, password, rol) VALUES (%s, %s, %s, %s)"
        

        valores = (nombre, email, password_hash, rol)

        try:
            self.db.execute_query(query, valores)
            print("Usuario admin creado correctamente:")
            print(f"   Email: {email}")
            print(f"   Password: {password}")
        except Exception as e:
            print("Error creando admin:", e)"""


            