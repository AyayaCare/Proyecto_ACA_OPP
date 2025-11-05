#Esta clase se encarga de manejar validaciones personalizadas

class Validaciones:
    def validacion_nombre(self, errores, nombre):
        #Condición: Si no se digita el nombre
        if not nombre: 
            errores.append("El nombre es obligatorio") 
        elif len(nombre) < 2:
            errores.append("El nombre debe contener más de dos (2) caracteres")
        elif len(nombre) > 100:
            errores.append("El nombre es muy largo: Máximo de 100 caracteres")
        elif nombre.isspace():
            errores.append("El nombre no puede contener solo espacios")
        
    
    
    def validacion_email(self, errores, email):
        #Condición: Si no se digita email
        if not email: 
            errores.append("El email es obligatorio")
        elif '@' not in email or '.' not in email: #Requiere @ y .
            errores.append("El email debe contener '@' y '.'")
        elif len(email) < 7: #Email debe contener al menos, 7 caracteres
            errores.append("El email digitado es muy corto")
        elif ' ' in email:
            errores.append("El email no puede contener espacios")
        
    
        
    def validacion_contraseña(self, errores, contraseña):
        #Requiere que contraseña contenga valores
        if not contraseña: 
            errores.append("La contraseña es obligatoria")
        elif len(contraseña) < 5: #Debe ser mayor a 5
            errores.append("La contraseña digitada es muy corta")
        elif len(contraseña) > 50: #Máximo 50 caracteres
            errores.append("La contraseña digitada es muy extensa: Máximo de 50 caracteres")