class Validaciones:
    def validacion_nombre(self, errores, nombre):
        
        if not nombre: #Condición: Si no se digita el nombre
            errores.append("El nombre es obligatorio") 
        elif len(nombre) < 2:
            errores.append("El nombre debe contener más de dos (2) caracteres")
        elif len(nombre) > 100:
            errores.append("El nombre es muy largo: Máximo de 100 caracteres")
        
    
    
    def validacion_email(self, errores, email):
    
        if not email: #Condición: Si no se digita email
            errores.append("El email es obligatorio")
        elif '@' not in email or '.' not in email:
            errores.append("El email debe contener '@' y '.'") 
        elif len(email) < 7:
            errores.append("El email digitado es muy corto")
        
    
        
        def validacion_contraseña(self, errores, contraseña):
            if not contraseña:
                errores.append("La contraseña es obligatoria")
            elif len(contraseña) < 5:
                errores.append("La contraseña digitada es muy corta")
            elif len(contraseña) > 50:
                errores.append("La contraseña digitada es muy extensa: Máximo de 50 caracteres")