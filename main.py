from entities.user import User, get_user
from getpass import getpass
from persistence.db import get_connection
from entities.user import User, get_user, get_user_by_account, Tarjeta

def registrar_user():
    name = input("Nombre: ")
    account = input("Cuenta: ")
    curp = input("CURP: ")
    password = getpass("Contraseña: ")

    User.insert(name, curp, account, password)
    print("Usuario registrado")


def view_user():
    users = get_user()

    for user in users:
        print(f"ID: {user.id} | Nombre: {user.name} | Cuenta: {user.account}")


def registrar_tarjeta(user):
    numero = input("Número de tarjeta: ")
    vencimiento = input("Vencimiento (MM/AA): ")
    banco = input("Banco: ")

    tarjeta = Tarjeta(
        numero,
        vencimiento,
        banco,
        user.id
    )

    tarjeta.insert()
    print("Tarjeta registrada correctamente")


def login():
    account = input("Cuenta: ")
    password = getpass("Contraseña: ")

    user = get_user_by_account(account)

    if user and user.password == password:
        return user
    else:
        return None


if __name__ == "__main__":
    print("Inicio sesión")

    user = login() 

    if user:
        print("1.- Registrar tarjeta")
        print("2.- Consultar usuarios")

        option = int(input("Seleccione opción: "))

        if option == 1:
            registrar_tarjeta(user)
        elif option == 2:
            view_user()
    else:
        print("Credenciales incorrectas")