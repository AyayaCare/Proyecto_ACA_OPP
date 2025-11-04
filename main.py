from _sistema_principal.MenuPrincipal import MenuPrincipal
from _database.UserRepository import UserRepository

if __name__ == "__main__":
    user = UserRepository()
    #user.crear_admin_test()
    app = MenuPrincipal()
    app.mostrar_menu_principal()



