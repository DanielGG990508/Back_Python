"""Genera un par de llaves RSA en hexadecimal para guardarlas en el .env.

Uso:
    python generar_llaves_rsa.py

Copia la salida en tu archivo .env (nunca la subas al repositorio).
"""
import binascii

from Crypto.PublicKey import RSA


def generar_llaves(bits=2048):
    llave_privada = RSA.generate(bits)
    privada = binascii.hexlify(llave_privada.export_key(format="DER")).decode()
    publica = binascii.hexlify(llave_privada.public_key().export_key(format="DER")).decode()
    return privada, publica


if __name__ == "__main__":
    privada, publica = generar_llaves()
    print(f"privateKey={privada}")
    print(f"publicKey={publica}")
