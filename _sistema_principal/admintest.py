def crear_admin_test(self):
    import hashlib

    nombre = "Melody"
    correo = "melody@admin.com"
    password = "12345"
    rol = "admin"

    # Hashear igual que el login
    password_hash = hashlib.sha256(password.encode()).hexdigest()

    query = "INSERT INTO usuarios (nombre, correo, password, rol) VALUES (%s, %s, %s, %s)"
    valores = (nombre, correo, password_hash, rol)
    
    try:
        cursor = self.conexion.cursor()
        cursor.execute(query, valores)
        self.conexion.commit()
        print("✅ Usuario admin insertado para pruebas")
    except Exception as e:
        print("❌ Error creando admin:", e)
