from persistence.db import get_connection
from security.crypto import encrypt, decrypt

class User:

    def __init__(self, id: int, name: str, curp:str, account:str, password: str):
        self.id = id
        self.name = name 
        self.curp = curp
        self.account = account 
        self.password = encrypt(password)

    def insert (name, curp, account, password):
        connection = get_connection()
        cursor = connection.cursor()

        curp_encrypt = encrypt(curp)

        sql = "INSERT INTO user(name, curp, account, password) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (name, curp, account, encrypt(password)))
        connection.commit()

        cursor.close()
        connection.close()
        

def check_account_exists(account):
        connection = get_connection()
        cursor = connection.cursor()
        sql = "SELECT account FROM user WHERE account = %s"
        cursor.execute(sql, (account,))
        row = cursor.fetchone()
        
        cursor.close()      
        connection.close()  
        
        if row is not None:
            return True 
        else:
            return False 

        return row is None  

        return cursor.fetchone() is None
class User:

    def __init__(self, id, name, account, curp, password):
        self.id = id
        self.name = name
        self.account = account
        self.curp = curp
        self.password = password

    @staticmethod
    def insert(name, account, curp, password):
        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO user (name, account, curp, password)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            name,
            account,
            curp,
            encrypt(password)
        ))

        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def get_user_by_account(account):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        sql = "SELECT * FROM user WHERE account = %s"
        cursor.execute(sql, (account,))
        row = cursor.fetchone()

        cursor.close()
        connection.close()

        if row:
            return User(
                row["id"],
                row["name"],
                row["account"],
                row["curp"],
                row["password"]
            )
        return None


class Tarjeta:

    def __init__(self, numero_tarjeta, vencimiento, banco, id_usuario):
        self.numero_tarjeta = numero_tarjeta
        self.vencimiento = vencimiento
        self.banco = banco
        self.id_usuario = id_usuario

    def insert(self):
        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO tarjeta
        (numero_tarjeta, vencimiento, banco, id_usuario)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            encrypt(self.numero_tarjeta),
            self.vencimiento,
            self.banco,
            self.id_usuario
        ))

        connection.commit()
        cursor.close()
        connection.close()


def get_tarjetas_by_user(id_usuario):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    sql = "SELECT * FROM tarjeta WHERE id_usuario = %s"
    cursor.execute(sql, (id_usuario,))
    rows = cursor.fetchall()

    tarjetas = []

    for row in rows:
        tarjetas.append({
            "numero": decrypt(row["numero_tarjeta"]),
            "vencimiento": row["vencimiento"],
            "banco": row["banco"]
        })

    cursor.close()
    connection.close()

    return tarjetas
class User:

    def __init__(self, id: int, name: str, curp: str, account: str, password: str):
        self.id = id
        self.name = name
        self.curp = curp
        self.account = account
        self.password = password

    def insert(name, account, curp, password):
        connection = get_connection()
        cursor = connection.cursor()

        sql = "INSERT INTO user(name, curp, account, password) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (name, encrypt(curp), account, encrypt(password)))
        connection.commit()

        cursor.close()
        connection.close()


def get_user():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    sql = "SELECT id, name, curp, account, password FROM user"
    cursor.execute(sql)
    rows = cursor.fetchall()

    users = []

    for row in rows:
        user = User(
            id=row["id"],
            name=row["name"],
            curp=decrypt(row["curp"]),
            account=row["account"],
            password=row["password"]
        )
        users.append(user)

    cursor.close()
    connection.close()

    return[
            User(
                    id=row["id"],
                    name= row["name"],
                    account= row["account"],
                    curp= decrypt(row["curp"]),
                    password= row["password"]
                    )
                for row in rows
            ]

def get_user_by_account(account):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    sql = "SELECT id, name, curp, account, password FROM user WHERE account = %s"

    cursor.execute(sql, (account))
    row = cursor.fetchone()

    if row is None:
        user = User(
            id=row["id"],
            name=row["name"],
            curp=decrypt(row["curp"]),
            account=row["account"],
            password=decrypt(row["password"])
        )
        return user

    cursor.close()
    connection.close()



    

   