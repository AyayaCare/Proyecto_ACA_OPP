class SystemExitBack(Exception):
    pass

def input_con_salida(mensaje):
    dato = input(mensaje).strip()
    if dato in ["0", "back", "volver"]:
        # Señalamos que quiere salir
        raise SystemExitBack  
    return dato