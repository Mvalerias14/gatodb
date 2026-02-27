from entities.user import User, get_user
from getpass import getpass
from persistence.db import get_connection
from entities.user import User, get_user, get_user_by_account, Tarjeta

def registrar_user():
    name = input("Nombre: ")
    account = input("Cuenta: ")
    curp = input("CURP: ")
    password = getpass("Contraseña: ")

    User.insert(name, account, curp, password)
    print("Usuario registrado correctamente")


def login():
    account = input("Cuenta: ")
    password = getpass("Contraseña: ")

    user = User.get_user_by_account(account)

    if user and decrypt(user.password) == password:
        print("Login exitoso")
        return user
    else:
        print("Credenciales incorrectas")
        return None


def registrar_tarjeta(user):
    numero = input("Número de tarjeta: ")
    vencimiento = input("Fecha vencimiento (MM/AA): ")
    banco = input("Banco: ")

    tarjeta = Tarjeta(numero, vencimiento, banco, user.id)
    tarjeta.insert()

    print("Tarjeta registrada correctamente")


def consultar_tarjetas(user):
    tarjetas = get_tarjetas_by_user(user.id)

    if not tarjetas:
        print("No tienes tarjetas registradas")
    else:
        for t in tarjetas:
            print("---------------")
            print("Banco:", t["banco"])
            print("Número:", t["numero"])
            print("Vencimiento:", t["vencimiento"])


if __name__ == "__main__":

    print("1.- Registrar usuario")
    print("2.- Iniciar sesión")

    opcion = int(input("Seleccione opción: "))

    if opcion == 1:
        registrar_user()

    elif opcion == 2:
        user = login()

        if user:
            print("1.- Registrar tarjeta")
            print("2.- Consultar tarjetas")

            opcion2 = int(input("Seleccione opción: "))

            if opcion2 == 1:
                registrar_tarjeta(user)

            elif opcion2 == 2:
                consultar_tarjetas(user)