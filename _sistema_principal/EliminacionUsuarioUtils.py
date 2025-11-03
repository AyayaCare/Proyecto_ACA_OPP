

class EliminacionUsuarioUtils:
   
    def confirmar(self, tipo_busqueda, metodo_eliminacion):
       

        control = True
        while control:
                    if tipo_busqueda.lower() == "id":
                        usuario_identificacion = input(f"Ingrese el {tipo_busqueda} del usuario que desea eliminar: ")
                    
                        if not usuario_identificacion.isdigit():
                             print("El ID debe ser un número.")
                             continue
                        
                        int(usuario_identificacion)
                    else:
                        usuario_identificacion = input(f"Ingrese el {tipo_busqueda} del usuario a eliminar")

                        if not usuario_identificacion:
                            print(f"El {tipo_busqueda} no puede estar vacío")
                            continue
                                  
                    print(f"El {tipo_busqueda} del usuario ingresado es {usuario_identificacion}\n")

                    try:
                        confirmar = int(input("¿Está seguro que desea eliminar?\n Presione '1' para confirmar o '2' para cancelar: "))
                    except ValueError:
                        print("Debe ingresar valores numéricos '1' o '2'")
                        continue

                    if confirmar == 1:
                        if metodo_eliminacion(usuario_identificacion):
                            print("¡Hecho!")
                        else:
                            print("Error al eliminar o usuario no encontrado")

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