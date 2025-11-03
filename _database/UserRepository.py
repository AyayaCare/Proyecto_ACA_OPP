#Esta clase se encarga de guardar las querys disponibles para los usuarios

class UserRepository:
    def __init__(self, db):
        self.db = db

    def crear_usuario(self, nombre, email, password):
        query = "INSERT INTO libreria.users (nombre, email, password) VALUES (%s, %s, %s)"
        return self.db.execute_query(query, (nombre, email, password))
    
    def buscar_usuario_por_email(self, email):
        query = "SELECT * FROM libreria.users WHERE email = %s"
        return self.db.fetch(query, (email,)) #La coma es necesaria para que se reconozca como tupla dado que solo tiene un elemento
                                              #y execute requiere que los parámetros sean pasados como tupla
    
    def buscar_usuario_por_id(self, id):
        query = "SELECT * FROM libreria.users WHERE id = %s"
        print(f"Usuario obtenido con id {id}: ")
        return self.db.fetch(query, (id,))
    
    def buscar_producto_por_id(self, id):
        query = "SELECT * FROM libreria.products WHERE id = %s"
        print(f"Producto obtenido con id {id}: ")
        return self.db.fetch(query, (id,))
    

    def eliminar_usuario_por_correo(self, email):
        query = "DELETE FROM libreria.users WHERE email = %s"
        print("Eliminando usuario con correo:", email)
        return self.db.execute_query(query, (email,))
    
    def eliminar_usuario_por_id(self, email):
        query = "DELETE FROM libreria.users WHERE id = %s"
        print("Eliminando usuario con correo:", id)
        return self.db.execute_query(query, (id,))
    
    def obtener_lista_usuarios(self):
        query = "SELECT * FROM libreria.users ORDER BY ASC"
        return self.db.fetch(query)
    
    def obtener_lista_productos(self):
        query = "SELECT * FROM libreria.products ORDER BY nombre ASC"
        return self.db.fetch(query)
    
    def agregar_producto(self, nombre, descripcion, precio, categoria):
        query = "INSERT INTO libreria.products (nombre, descripcion, precio, categoria) VALUES (%s, %s, %s, %s )"
        print ("Agregando producto:" , nombre, descripcion, precio, categoria)
        return self.db.execute_query(query, (nombre, descripcion, precio, categoria))

    def eliminar_producto(self, id):
        query = "DELETE FROM libreria.products WHERE id = %s"
        print("Eliminando producto con id:", id)
        return self.db.execute_query(query, (id,))
    
    def actualizar_producto(self, id, nombre, descripcion, precio, categoria):
        query = "UPDATE libreria.products SET nombre = %s, descripcion = %s, precio = %s, categoria = %s WHERE id = %s"
        print("Actualizando producto con id:", id)
        return self.db.execute_query(query, (nombre, descripcion, precio, categoria, id))
    
    def actualizar_usuario(self, id, nombre, email, password):
        query = "UPDATE libreria.users SET nombre = %s, email = %s, password = %s WHERE id = %s"
        print("Actualizando usuario con id:", id)
        return self.db.execute_query(query, (nombre, email, password, id))