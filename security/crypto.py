from cryptography.fernet import Fernet

key= b'E_cWm4h2GYPjz9Kho6kEmxrKBMpsgeW1GKG-wNL51gw='

fernet=Fernet (key)

def encrypt (value):
    return fernet. encrypt(value.encode()) .decode() 

def decrypt(value):
    return fernet.decrypt(value.encode()) . decode()